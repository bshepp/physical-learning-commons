"""Offline baselines — the "CPU computes the update" control.

The honesty counterweight to coupled learning. Provides:

  * adjoint_gradient — exact ∂L/∂w through the linear Kirchhoff solve via the
    adjoint method (resistor networks are reciprocal, so the adjoint reuses the
    forward factorization). The "true gradient" reference.
  * finite_difference_gradient — a slow cross-check that the adjoint is correct.
    Promoted from 01's test-side helper to a first-class commons asset (the keystone
    cross-check belongs in the module, not just in tests).
  * offline_train — gradient descent on the adjoint gradient to convergence: the
    best achievable task error (the representability + learnability ceiling).
    Tagged `offline-gradient` by the audit hook — allowed ONLY as the baseline.
  * gradient_alignment — sign-match fraction and Pearson ρ / cosine between the
    local coupled-learning update and −∂L/∂w (expect -> 1.0 as β -> 0).

Elastic (Experiment B) adjoints:
  * mech_adjoint_gradient — IFT adjoint through the nonlinear spring equilibrium.
  * gd_baseline_mech — GD on the mechanical adjoint gradient → baseline separation.
    (spring_network / mechanical_solver imports deferred inside function bodies so
    this module loads cleanly before Tasks 8-9 are promoted.)

Port source: 01-coupled-learning-networks/baselines.py (full).
Key transformations (Tier 2):
  - 01's adjoint_gradient(net, g, task) → adjoint_gradient(network, task)
    (weights read from network.weights; no separate g argument).
  - 01's gd_baseline(...) → offline_train(network, task, *, epochs, lr, p_min,
    p_max, audit=None) mutates network.weights directly.
  - finite_difference_gradient promoted from 01's test helper into this module.
  - mech_adjoint_gradient / gd_baseline_mech kept with 01's signatures (consumed
    by Task 10).

# RECONCILE(00-agent): merge 02's two-ceiling (representability vs learnability) ceilings.py.

Promoted: 2026-06-20.
"""
from __future__ import annotations

import numpy as np


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _full_laplacian_from_weights(edges, weights, n_nodes):
    """Assemble the (n, n) conductance Laplacian from edges and weights.

    For a linear resistor law g = w, so the Laplacian is purely weight-based.
    """
    n = n_nodes
    L = np.zeros((n, n))
    for (a, b), w in zip(edges, weights):
        a, b = int(a), int(b)
        L[a, a] += w;  L[b, b] += w
        L[a, b] -= w;  L[b, a] -= w
    return L


def _free_phase_batched(network, inputs):
    """Solve for node voltages (P, n_nodes) under the input patterns.

    Reads topology and weights from `network`; clamps input nodes to the
    pattern values (one column per input node) and solves via the Laplacian.
    This is a standalone linear solve (valid for resistor / linear law) that
    avoids importing coupled_learning so baselines stays self-contained.

    Args:
        network : commons.network.Network with .weights, .inputs, .outputs,
                  .n_nodes, .edges.
        inputs  : (P, n_in) float array of input patterns.

    Returns:
        V : (P, n_nodes) float array of node voltages.
    """
    P, n_in = inputs.shape
    n = network.n_nodes
    weights = np.asarray(network.weights, float)

    # Build the Kirchhoff Laplacian (linear law: g = w)
    L = _full_laplacian_from_weights(network.edges, weights, n)

    # Identify clamped vs floating nodes
    clamped = list(network.inputs)
    floating = [i for i in range(n) if i not in set(clamped)]
    fpos = {node: k for k, node in enumerate(floating)}

    Lff = L[np.ix_(floating, floating)]
    Lfb = L[np.ix_(floating, clamped)]

    V = np.zeros((P, n))
    # Clamp input nodes
    for col, node in enumerate(network.inputs):
        V[:, node] = inputs[:, col]

    # Solve for floating nodes: L_ff V_f = -L_fb V_b
    rhs = -Lfb @ V[:, clamped].T         # (nf, P)
    Vf = np.linalg.solve(Lff, rhs).T     # (P, nf)
    for k, node in enumerate(floating):
        V[:, node] = Vf[:, k]

    return V


# ---------------------------------------------------------------------------
# adjoint_gradient
# ---------------------------------------------------------------------------

def adjoint_gradient(network, task):
    """Exact ∂L/∂w via the adjoint method, averaged over patterns.

    L = 0.5 * mean_p( sum_o (V_o - t_o)^2 )

    For each pattern: solve the forward linear system, assemble the adjoint
    RHS (residual at output nodes), solve the same symmetric L_ff system
    (reciprocal), then dL/dw_e = (λ_i - λ_j)(V_i - V_j).  λ=0 at all
    clamped nodes.

    Args:
        network : commons.network.Network — topology, .weights, .inputs, .outputs.
        task    : tasks.Task — .inputs (P, n_in) and .targets (P, n_out).

    Returns:
        grad : (E,) float array of ∂L/∂w per edge.
    """
    weights = np.asarray(network.weights, float)
    n = network.n_nodes
    clamped_set = set(network.inputs)
    floating = [i for i in range(n) if i not in clamped_set]
    fpos = {node: k for k, node in enumerate(floating)}

    L = _full_laplacian_from_weights(network.edges, weights, n)
    Lff = L[np.ix_(floating, floating)]

    P = task.inputs.shape[0]
    grad = np.zeros(len(network.edges))

    # Forward solve — node voltages for all patterns
    V = _free_phase_batched(network, task.inputs)    # (P, n)

    out_idx = list(network.outputs)

    for p in range(P):
        # dL/dV at free output nodes
        r = np.zeros(len(floating))
        for j, onode in enumerate(out_idx):
            if onode in fpos:
                r[fpos[onode]] = V[p, onode] - task.targets[p, j]

        # Adjoint solve: L_ff^T λ_f = -r  (L_ff is symmetric, so same solve)
        lam_f = np.linalg.solve(Lff, -r)
        lam = np.zeros(n)
        for node, k in fpos.items():
            lam[node] = lam_f[k]

        # Accumulate edge gradient: ∂L/∂w_e = (λ_i - λ_j)(V_i - V_j)
        for e, (a, b) in enumerate(network.edges):
            grad[e] += (lam[int(a)] - lam[int(b)]) * (V[p, int(a)] - V[p, int(b)])

    return grad / P


# ---------------------------------------------------------------------------
# finite_difference_gradient (promoted from 01's test helper)
# ---------------------------------------------------------------------------

def finite_difference_gradient(network, task, *, eps=1e-6):
    """Central-difference ∂L/∂w — the first-class keystone cross-check.

    Promoted from 01-coupled-learning-networks/tests/test_baselines.py into
    the module so the scalar adjoint↔FD agreement test is a commons asset.

    Args:
        network : commons.network.Network (weights mutated temporarily then restored).
        task    : tasks.Task — .inputs (P, n_in) and .targets (P, n_out).
        eps     : finite-difference step (default 1e-6).

    Returns:
        grad : (E,) float array of central-difference ∂L/∂w per edge.
    """
    import copy
    weights_orig = np.asarray(network.weights, float).copy()
    E = len(network.edges)
    grad = np.zeros(E)

    def _loss(w_arr):
        network.weights = w_arr
        V = _free_phase_batched(network, task.inputs)   # (P, n)
        out = V[:, list(network.outputs)]               # (P, n_out)
        return 0.5 * float(np.mean(np.sum((out - task.targets) ** 2, axis=1)))

    for e in range(E):
        wp = weights_orig.copy(); wp[e] += eps
        wm = weights_orig.copy(); wm[e] -= eps
        grad[e] = (_loss(wp) - _loss(wm)) / (2 * eps)

    # Restore original weights
    network.weights = weights_orig
    return grad


# ---------------------------------------------------------------------------
# offline_train (renamed from 01's gd_baseline; weights on network)
# ---------------------------------------------------------------------------

def offline_train(network, task, *, epochs, lr, p_min=1e-3, p_max=10.0, audit=None):
    """Gradient descent on the adjoint gradient → baseline task error.

    The only place OFFLINE_GRADIENT is recorded. Mutates network.weights
    in-place over training; restores nothing (caller owns the network).

    Args:
        network : commons.network.Network — weights mutated in-place.
        task    : tasks.Task — .inputs, .targets.
        epochs  : number of GD steps.
        lr      : learning rate.
        p_min   : weight lower clip (default 1e-3 to keep conductances positive).
        p_max   : weight upper clip (default 10.0).
        audit   : optional commons.audit.Auditor; tags OFFLINE_GRADIENT when given.

    Returns:
        dict with keys:
          "history"     : list of per-epoch task_error values (length == epochs).
          "final_error" : task_error after training.
    """
    from audit import OFFLINE_GRADIENT
    from tasks import task_error

    history = []
    for _ in range(epochs):
        # Score current weights
        V = _free_phase_batched(network, task.inputs)
        out = V[:, list(network.outputs)]
        history.append(task_error(out, task.targets))

        # Adjoint gradient and GD step
        grad_w = adjoint_gradient(network, task)
        network.weights = np.clip(
            np.asarray(network.weights, float) - lr * grad_w,
            p_min, p_max
        )

        if audit is not None:
            audit.record(OFFLINE_GRADIENT, len(network.weights))

    # Final score
    V = _free_phase_batched(network, task.inputs)
    out = V[:, list(network.outputs)]
    final_error = task_error(out, task.targets)

    return {"history": history, "final_error": final_error}


# ---------------------------------------------------------------------------
# gradient_alignment
# ---------------------------------------------------------------------------

def gradient_alignment(delta_local, neg_grad) -> dict:
    """Sign-match fraction + Pearson ρ / cosine between Δw_local and −∂L/∂w.

    Args:
        delta_local : (E,) local weight update from the physics rule.
        neg_grad    : (E,) negated true gradient (should align with delta_local).

    Returns:
        dict with keys "sign_match" (float in [0,1]), "rho" (Pearson), "cosine".
    """
    a = np.asarray(delta_local, float)
    b = np.asarray(neg_grad, float)
    sign_match = float(np.mean(np.sign(a) == np.sign(b)))
    rho = float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else 0.0
    cosine = float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))
    return {"sign_match": sign_match, "rho": rho, "cosine": cosine}


# ---------------------------------------------------------------------------
# Experiment B: implicit-adjoint gradient through the nonlinear equilibrium
# (spring_network / mechanical_solver imports deferred; loads cleanly pre-Task 9)
# ---------------------------------------------------------------------------

def mech_adjoint_gradient(net, k, l, patterns, d, targets):
    """dL/dk, dL/dl for L = 0.5*mean_p (r_p - t_p)^2 via the implicit function theorem.

    At equilibrium grad_x E = 0, so dx/dtheta = -Hff^{-1} d(grad_free E)/dtheta.
    Adjoint: Hff λ = dL/dx_free; dL/dtheta = -λ . d(grad_free E)/dtheta.
    λ = 0 on clamped DOFs.

    Imports deferred: spring_network, mechanical_learning, mechanical_solver.
    Raises ImportError until Tasks 8-9 are promoted.

    Port of 01-coupled-learning-networks/baselines.py::mech_adjoint_gradient verbatim.
    """
    from spring_network import tangent_stiffness, m as _mB, dm as _dmB, d2m as _d2mB
    from mechanical_learning import free_phase_mech, readout, _input_clamp

    n = net.x0.shape[0]
    gk = np.zeros(len(net.edges)); gl = np.zeros(len(net.edges))
    P = len(patterns)
    for p in range(P):
        x, _ = free_phase_mech(net, k, l, patterns[p], d)
        clamp = _input_clamp(net, patterns[p], d)
        free = np.array([dd for dd in range(2 * n) if dd not in clamp], int)
        fpos = {dd: idx for idx, dd in enumerate(free)}
        H = tangent_stiffness(net, x, k, l)
        Hff = H[np.ix_(free, free)]
        rhs = np.zeros(free.size)
        r = readout(net, x)
        rhs[fpos[net.output_dof]] = (r - targets[p]) / P   # dL/dx at the output free DOF
        lam = np.zeros(2 * n)
        lam[free] = np.linalg.solve(Hff, rhs)
        # d(grad E)/dtheta per bond: dgrad/dk_b at node i = (T_b/k_b) dh ; dgrad/dl_b = -kt_b dh
        for b, (i, j) in enumerate(net.edges):
            dvec = x[i] - x[j]; L = np.linalg.norm(dvec); dh = dvec / L; e = L - l[b]
            me = float(_mB(e, net.alpha, net.w)); m1 = float(_dmB(e, net.alpha, net.w))
            Tk = 0.5 * m1 * e * e + me * e               # T/k = d(E/k)/dL coefficient
            dlam_i = lam[2 * i:2 * i + 2]; dlam_j = lam[2 * j:2 * j + 2]
            dgk = Tk * dh                                 # dgrad_i/dk ; node j = -dgk
            gk[b] += -(dlam_i @ dgk - dlam_j @ dgk)
            # kt for dl term
            m2 = float(_d2mB(e, net.alpha, net.w))
            kt = 0.5 * k[b] * (m2 * e * e + 4.0 * m1 * e + 2.0 * me)
            dgl = -kt * dh                                # dgrad_i/dl ; node j = -dgl
            gl[b] += -(dlam_i @ dgl - dlam_j @ dgl)
    return gk, gl


def gd_baseline_mech(task, k0, l0, epochs, lr, k_min=1e-2, k_max=1e2,
                     l_min=0.1, l_max=5.0, audit=None):
    """GD on the mechanical adjoint gradient → baseline separation score.

    Imports deferred: mechanical_learning (Tasks 8-9). Raises ImportError until
    those modules are promoted.

    Port of 01-coupled-learning-networks/baselines.py::gd_baseline_mech verbatim.
    (Keeps 01's signature; consumed by Task 10 mechanical learning keystone.)
    """
    from mechanical_learning import free_phase_mech, readout
    from audit import OFFLINE_GRADIENT
    from tasks import two_sided_separation

    net, patterns, labels, d = task["net"], task["patterns"], task["labels"], task["d"]
    targets = np.where(labels > 0, task["target_pos"], task["target_neg"])
    k = np.array(k0, float); l = np.array(l0, float)
    readouts = None
    for _ in range(epochs):
        try:
            gk, gl = mech_adjoint_gradient(net, k, l, patterns, d, targets)
            k = np.clip(k - lr * gk, k_min, k_max)
            l = np.clip(l - lr * gl, l_min, l_max)
            if audit is not None:
                audit.record(OFFLINE_GRADIENT, 2 * len(net.edges))
        except RuntimeError:
            # Solver failure during gradient computation; skip this epoch's step
            continue
    try:
        readouts = np.array([readout(net, free_phase_mech(net, k, l, patterns[p], d)[0])
                             for p in range(len(patterns))])
        sep = two_sided_separation(readouts, labels)
    except RuntimeError:
        # Any pattern's final solve fails → baseline could not be evaluated (instability)
        readouts = np.zeros(len(patterns))
        sep = float("-inf")
    return {"k": k, "l": l, "sep": sep, "readouts": readouts}
