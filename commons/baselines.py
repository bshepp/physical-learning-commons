"""Offline baselines — the "CPU computes the update" control.

The honesty counterweight to coupled learning. Provides:

  * adjoint_gradient — exact ∂L/∂w through the linear Kirchhoff solve via the
    adjoint method (resistor networks are reciprocal, so the adjoint reuses the
    forward factorization). The "true gradient" reference.
  * finite_difference_gradient — a slow cross-check that the adjoint is correct.
    Promoted from 01's test-side helper to a first-class commons asset (the keystone
    cross-check belongs in the module, not just in tests).
  * offline_train — gradient descent on the adjoint gradient to convergence: the
    **representability** baseline via plain GD (NOT a learnability ceiling — that
    conflation is resolved by the two-ceiling menu below). Tagged `offline-gradient`
    by the audit hook — allowed ONLY as the baseline.
  * gradient_alignment — sign-match fraction and Pearson ρ / cosine between the
    local coupled-learning update and −∂L/∂w (expect -> 1.0 as β -> 0).

The two-ceiling menu (from 02; resolves the representability-vs-learnability conflation):
  * learnability_ceiling — substrate-INDEPENDENT tanh-MLP backprop: "is the task
    learnable at all?" (takes raw arrays, not a Network/Task).
  * representability_ceiling — offline-optimize the substrate's OWN weights (L-BFGS on
    the adjoint, or gradient-free DE; score by MSE or two-sided separation): "can THIS
    substrate express/separate it?" Better-converged than offline_train's plain GD.

Elastic (Experiment B) adjoints:
  * mech_adjoint_gradient — IFT adjoint through the nonlinear spring equilibrium.
  * gd_baseline_mech — GD on the mechanical adjoint gradient → baseline separation.
    (spring_network / mechanical_solver imports deferred inside function bodies so
    this module loads cleanly before Tasks 8-9 are promoted.)

Port source: 01-coupled-learning-networks/baselines.py (full) + 02-memristive-crossbar/
ceilings.py (the two-ceiling menu).
Key transformations:
  - 01's adjoint_gradient(net, g, task) → adjoint_gradient(network, task)
    (weights read from network.weights; no separate g argument).
  - 01's gd_baseline(...) → offline_train(network, task, *, epochs, lr, p_min,
    p_max, audit=None) mutates network.weights directly.
  - finite_difference_gradient promoted from 01's test helper into this module.
  - mech_adjoint_gradient / gd_baseline_mech kept with 01's signatures (consumed
    by Task 10).
  - 02's sgd_ceiling → learnability_ceiling (substrate-independent, +n_restarts/seed);
    02's jacobian_ceiling + de_ceiling → representability_ceiling(method=, score=)
    onto the commons Network/Task + linear adjoint.

Promoted: 2026-06-20 (01 core); 2026-06-22 (02 two-ceiling menu).
"""
# RECONCILED(00-agent, 2026-06-22): 02's two-ceiling ceilings.py is merged below as
# learnability_ceiling + representability_ceiling (from 02 @95868e7, generalized to the
# commons Network/Task + linear adjoint). The representability-vs-learnability conflation in
# offline_train's old docstring is fixed. Remaining provisional surface: none for the ceilings.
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
# The two-ceiling menu (port/generalization of 02's ceilings.py)
#
# The siblings need to separate two distinct questions a single offline optimizer
# blurs (cf. offline_train, which conflated them):
#   * LEARNABILITY  — can an *ideal gradient learner* solve this task at all?
#     Substrate-INDEPENDENT: a tanh-MLP under backprop on the raw data.
#   * REPRESENTABILITY — can *this substrate* (its topology + law) express/separate
#     the task? Optimize the substrate's OWN weights through its forward map.
# Ported from 02-memristive-crossbar/ceilings.py (sgd_ceiling / jacobian_ceiling /
# de_ceiling), generalized to the commons Network/Task + linear adjoint.
# ---------------------------------------------------------------------------

def learnability_ceiling(inputs, labels, *, n_hid=8, n_restarts=20, epochs=4000,
                         lr=0.5, seed=0) -> dict:
    """LEARNABILITY ceiling — fraction of random-init tanh-MLPs that solve the task exactly
    under backprop. **Substrate-independent**: it answers "is this *dataset* learnable by an
    ideal gradient learner at all?", independent of any physical substrate (so it takes raw
    arrays, not a Network/Task). Labels in {-1,+1} are mapped to sigmoid targets {0,1}.

    Port of 02-memristive-crossbar/ceilings.py::sgd_ceiling (with n_restarts/seed params).

    Args:
        inputs    : (P, n_in) float array.
        labels    : (P,) array in {-1,+1} (sign is what matters).
        n_hid     : hidden units in the MLP.
        n_restarts: number of random-seed restarts (the ceiling is the fraction that solve).
        epochs    : SGD steps per restart.
        lr        : learning rate.
        seed      : base seed; restart s uses seed+s (deterministic).

    Returns:
        dict {"frac_solved": float, "n_seeds": int}.
    """
    X = np.asarray(inputs, float)
    t = (np.asarray(labels, float) > 0).astype(float)        # {-1,+1} -> {0,1}
    n_in = X.shape[1]
    sig = lambda z: 1.0 / (1.0 + np.exp(-z))
    solved = []
    for s in range(seed, seed + n_restarts):
        rng = np.random.default_rng(s)
        W1 = rng.normal(0, 0.5, (n_hid, n_in)); b1 = np.zeros(n_hid)
        W2 = rng.normal(0, 0.5, n_hid); b2 = 0.0
        for _ in range(epochs):
            i = rng.integers(len(X))
            x, tt = X[i], t[i]
            a1 = np.tanh(W1 @ x + b1)
            o = sig(W2 @ a1 + b2)
            d2 = (o - tt) * o * (1 - o)
            d1 = (W2 * d2) * (1 - a1 ** 2)
            W2 -= lr * d2 * a1; b2 -= lr * d2
            W1 -= lr * np.outer(d1, x); b1 -= lr * d1
        preds = np.array([sig(W2 @ np.tanh(W1 @ x + b1) + b2) for x in X])
        solved.append(float(np.mean((preds > 0.5) == (t > 0.5)) == 1.0))
    return {"frac_solved": float(np.mean(solved)), "n_seeds": len(solved)}


def representability_ceiling(network, task, *, method="gradient", score="error",
                             labels=None, n_restarts=4, maxiter=300,
                             p_min=1e-3, p_max=10.0, seed=0,
                             scale_free=False, confirm_tol=None, max_confirm=8) -> dict:
    """REPRESENTABILITY ceiling — the best score reachable by offline-optimizing the network's
    OWN weights through its forward map. Answers "can *this* substrate express/separate the
    task?" Multi-restart to escape local optima (a guard against a budget-artifact false
    foreclosure). Mutates `network.weights`, leaving the best found (caller owns the network).

    Generalizes 02-memristive-crossbar/ceilings.py (jacobian_ceiling + de_ceiling) onto the
    commons Network/Task + linear adjoint:

      method="gradient" : L-BFGS-B minimizing the MSE the adjoint differentiates, jac via
                          `adjoint_gradient` — better-converged than offline_train's plain GD.
      method="de"       : differential_evolution on the score directly — gradient-free fallback
                          (works for any forward; the natural optimizer for `score="separation"`).

      score="error"      : normalized MSE (`task_error`) vs `task.targets` — LOWER is better (default).
      score="separation" : two-sided `separation` vs `labels` (required; single-output) — HIGHER is better.

    Two opt-in arguments for method="gradient" (defaults leave the function exactly as it was;
    tests/test_baselines.py compares it bit for bit with a frozen copy of the old one). They
    generalize 01's mech_ceiling(scale_free=, confirm_tol=) (01 @ 0d4bc77, Experiment C) onto this
    ceiling, and resolve the RECONCILE in PROMOTION-01-experiment-c:

      scale_free=True  : hand L-BFGS-B the loss divided by 0.5 * mean(|target|^2), which is O(1) at
                         the trivial output. L-BFGS-B's stopping tolerances are ABSOLUTE below a
                         loss of 1, so on a small-scale task the raw-MSE path stops early or does
                         not move at all, and reports a ceiling that is too pessimistic — a false
                         negative on representability. Measured here 2026-12-30: the same linear
                         task at scale 1e-3 gave error 0.233 on the raw path against 0.173 at
                         scale 1 (regression_task seed 1). **If your raw loss is well below 1, pass
                         scale_free=True, or normalize the task to O(1), or use method="de".**
      confirm_tol=x    : an optimizer's "converged" is not evidence of saturation (01 saw L-BFGS-B
                         report CONVERGENCE at a non-stationary point). After each start's first
                         stop, restart from its end point with fresh quasi-Newton memory until a
                         restart improves the loss by no more than x (relative), at most
                         max_confirm times. The result then also carries "confirmed" (True if the
                         best start's chain ended that way) and "confirmations" (restarts it used).
                         A restart that changes nothing still does not prove a global optimum.

    method="de" already optimizes the normalized score and ignores both.

    Returns dict {<score>: float, "weights": (E,) array, "method": str, "score": str}
    (+ "confirmed", "confirmations" when confirm_tol is given with method="gradient").
    """
    from scipy.optimize import minimize, differential_evolution
    from tasks import two_sided_separation, task_error

    if score not in ("error", "separation"):
        raise ValueError(f"score must be 'error' or 'separation', got {score!r}")
    if score == "separation" and labels is None:
        raise ValueError("score='separation' requires labels")
    if method not in ("gradient", "de"):
        raise ValueError(f"method must be 'gradient' or 'de', got {method!r}")

    E = len(network.edges)
    bounds = [(p_min, p_max)] * E
    out_idx = list(network.outputs)
    higher_better = (score == "separation")
    better = (lambda a, b: a > b) if higher_better else (lambda a, b: a < b)

    def score_at(w):
        network.weights = np.asarray(w, float)
        out = _free_phase_batched(network, task.inputs)[:, out_idx]
        if score == "separation":
            return two_sided_separation(out.ravel(), labels)
        return task_error(out, task.targets)

    best = None
    best_confirm = None          # (confirmed, confirmations) of the best start, when confirm_tol is set
    if method == "gradient":
        scale = 1.0
        if scale_free:
            tgt = np.asarray(task.targets, float)
            scale = 1.0 / (0.5 * float(np.mean(np.sum(tgt ** 2, axis=1))) + 1e-300)

        def fun_and_grad(w):
            network.weights = np.asarray(w, float)
            out = _free_phase_batched(network, task.inputs)[:, out_idx]
            L = 0.5 * float(np.mean(np.sum((out - task.targets) ** 2, axis=1)))
            if scale_free:
                return scale * L, scale * adjoint_gradient(network, task)
            return L, adjoint_gradient(network, task)
        for s in range(seed, seed + n_restarts):
            rng = np.random.default_rng(s)
            w0 = rng.uniform(p_min, p_max, E)
            r = minimize(fun_and_grad, w0, jac=True, method="L-BFGS-B",
                         bounds=bounds, options={"maxiter": maxiter})
            confirmed, confirmations = False, 0
            if confirm_tol is not None:
                # never read saturation off the optimizer's message: restart from the end point
                # (fresh quasi-Newton memory) until a restart stops improving the loss
                while confirmations < max_confirm:
                    r2 = minimize(fun_and_grad, r.x, jac=True, method="L-BFGS-B",
                                  bounds=bounds, options={"maxiter": maxiter})
                    confirmations += 1
                    gain = float(r.fun) - float(r2.fun)
                    if r2.fun < r.fun:
                        r = r2
                    if gain <= confirm_tol * max(abs(float(r.fun)) + gain, 1e-300):
                        confirmed = True
                        break
            sc = score_at(r.x)
            if best is None or better(sc, best[0]):
                best = (sc, np.asarray(r.x))
                best_confirm = (confirmed, confirmations)
    else:   # differential_evolution
        sign = -1.0 if higher_better else 1.0      # DE minimizes; flip when higher-is-better
        for s in range(seed, seed + n_restarts):
            rng = np.random.default_rng(s)
            pop = rng.uniform(p_min, p_max, size=(max(E + 2, 15), E))
            r = differential_evolution(lambda w: sign * score_at(w), bounds, seed=int(s),
                                       maxiter=maxiter, polish=False, init=pop, tol=0.01)
            sc = sign * r.fun
            if best is None or better(sc, best[0]):
                best = (sc, np.asarray(r.x))

    network.weights = best[1]
    result = {score: float(best[0]), "weights": best[1], "method": method, "score": score}
    if method == "gradient" and confirm_tol is not None:
        result["confirmed"], result["confirmations"] = bool(best_confirm[0]), int(best_confirm[1])
    return result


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
