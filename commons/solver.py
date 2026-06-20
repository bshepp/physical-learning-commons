"""Equilibrium solver — the single `relax` seam.

`relax(network, clamp) -> node_state` drives the substrate to its steady state.
For a linear law (resistor / Poiseuille / linear spring) the Newton iteration
degenerates to one weighted-Laplacian solve; nonlinear laws iterate. The solve
is **batched** over task patterns so a whole dataset relaxes in one factorization.

This is the one seam where a substrate's solver plugs in. A future vector
nonlinear-spring solver (geometric stiffness Jacobian) replaces the body here
without changing the signature.

Origin: PORT of 01-coupled-learning-networks/solver.py (batched Newton/Laplacian
solve). Generalised from explicit (n_nodes, edges, phi, dphi) arguments to
reading topology, weights, and law off a `commons.network.Network` object.
Key transformation:
  - 01's ``phi(dv)`` / ``dphi(dv)`` callables become ``law.conductance(dv, w)``
    / ``law.dconductance(dv, w)`` where ``w`` is the per-edge weight from
    ``network.weights``.
  - ``assemble_laplacian`` still accepts a plain ``conductance_fn(u, w)``; the
    seam builds the closure from (law, weights) in ``solve_batched``.
  - Linear laws (dconductance == 0) converge in a single factorisation — the
    warm-start IS the exact answer.

Port source: 01-coupled-learning-networks/solver.py.
Promoted: 2026-06-20.
"""
from __future__ import annotations

import numpy as np


# ---------------------------------------------------------------------------
# Laplacian assembly
# ---------------------------------------------------------------------------

def assemble_laplacian(edges, node_state, conductance_fn):
    """Weighted graph Laplacian L(g) for the current node state.  Batched.

    Args:
        edges          : (E, 2) int array of node pairs.
        node_state     : (P, n) float array of current node voltages/states.
        conductance_fn : callable(u, w) -> (P,) array; ``u = V_a - V_b`` is the
                         voltage drop across the edge; ``w`` is its scalar weight.

    Returns:
        L : (P, n, n) conductance Laplacian (symmetric, PSD).
    """
    P, n = node_state.shape
    L = np.zeros((P, n, n))
    for edge in edges:
        a, b = int(edge[0]), int(edge[1])
        # Weight: stored as third element if edges is (E,3), else retrieved
        # via conductance_fn which already has the weight bound in its closure.
        # We pass a dummy w=1.0 here; the caller's closure captures real weights.
        u = node_state[:, a] - node_state[:, b]   # (P,)
        g = np.asarray(conductance_fn(u, 1.0), float)  # (P,) — w baked in closure
        L[:, a, a] += g
        L[:, b, b] += g
        L[:, a, b] -= g
        L[:, b, a] -= g
    return L


# ---------------------------------------------------------------------------
# Internal helpers: weight-aware conductance assembly
# ---------------------------------------------------------------------------

def _assemble_laplacian_weighted(edges, weights, node_state, conductance_fn):
    """Like assemble_laplacian but passes per-edge weight to conductance_fn.

    conductance_fn(u, w) -> (P,) where w is the scalar edge weight.
    """
    P, n = node_state.shape
    L = np.zeros((P, n, n))
    for i, (a, b) in enumerate(edges):
        a, b = int(a), int(b)
        w = float(weights[i])
        u = node_state[:, a] - node_state[:, b]   # (P,)
        g = np.asarray(conductance_fn(u, w), float)  # (P,)
        L[:, a, a] += g
        L[:, b, b] += g
        L[:, a, b] -= g
        L[:, b, a] -= g
    return L


# ---------------------------------------------------------------------------
# Batched Newton solve
# ---------------------------------------------------------------------------

def solve_batched(edges, node_volts, floating, law, weights, *, max_iter=60, tol=1e-11):
    """Node voltages by Newton on the Kirchhoff residual, batched over patterns.

    Args:
        edges      : (E, 2) int array of node pairs.
        node_volts : (P, n) float array; clamped nodes hold their fixed values,
                     floating nodes may be np.nan — they are overwritten with a
                     warm-start guess.
        floating   : sequence of floating (free) node indices.
        law        : constitutive.ConstitutiveLaw with .conductance / .dconductance.
        weights    : (E,) float array of per-edge weights.
        max_iter   : maximum Newton iterations.
        tol        : convergence threshold on max|residual|.

    Returns:
        V : (P, n) float array of converged node voltages.

    Notes:
        - For a **linear** law (dconductance == 0) the warm-start is the exact
          solution and Newton converges in zero additional iterations.
        - Raises RuntimeError on non-convergence (preserves crash-tolerance
          convention from 01-coupled-learning-networks).
    """
    V = np.array(node_volts, float)
    P, n = V.shape
    fset = set(int(i) for i in floating)
    fidx = np.array(sorted(fset), int)
    fixed = np.array([i for i in range(n) if i not in fset], int)

    # Nothing floats — clamps are already the answer
    if fidx.size == 0:
        return V

    # ---- Warm-start: exact linear (weight-only) solve ----------------------
    # Use raw conductance g = w (phi=1) for the initial factorisation; this is
    # exact for linear laws and a good initial guess for nonlinear ones.
    V[:, fidx] = 0.0
    L0 = _assemble_laplacian_weighted(
        edges, weights, V,
        lambda u, w: np.full(u.shape, w)   # g = w, phi=1
    )
    Lff0 = L0[:, fidx[:, None], fidx[None, :]]
    if fixed.size > 0:
        Lfb0 = L0[:, fidx[:, None], fixed[None, :]]
        rhs0 = -np.einsum('pij,pj->pi', Lfb0, V[:, fixed])
    else:
        rhs0 = np.zeros((P, fidx.size))
    V[:, fidx] = np.linalg.solve(Lff0, rhs0[..., None])[..., 0]

    # ---- Newton iterations (zero for linear law) ---------------------------
    last = np.inf
    for _ in range(max_iter):
        # Conductance Laplacian with true law: g = law.conductance(dv, w)
        Lg = _assemble_laplacian_weighted(edges, weights, V, law.conductance)
        R = np.einsum('pij,pj->pi', Lg, V)[:, fidx]   # Kirchhoff residual at free nodes
        last = float(np.max(np.abs(R)))
        if last < tol:
            return V
        # Dynamic Jacobian: J_dyn = L(g + dv * dg/d(dv))
        def gdyn_fn(u, w):
            g = law.conductance(u, w)
            dg = law.dconductance(u, w)
            return g + u * dg
        Jd = _assemble_laplacian_weighted(edges, weights, V, gdyn_fn)
        Jff = Jd[:, fidx[:, None], fidx[None, :]]
        dVf = np.linalg.solve(Jff, (-R)[..., None])[..., 0]
        V[:, fidx] += dVf

    raise RuntimeError(
        f"solve_batched did not converge in {max_iter} iters "
        f"(max|residual|={last:.2e})"
    )


# ---------------------------------------------------------------------------
# Public seam
# ---------------------------------------------------------------------------

def relax(network, clamp, **kw):
    """Relax `network` under `clamp` to equilibrium → node_state (P, n_nodes).

    THE SEAM: every upstream caller (coupled_learning, mechanical_learning, …)
    goes through here. The substrate's constitutive law and topology are read
    from `network`; `clamp` is the Dirichlet boundary spec from `make_clamp`.

    Args:
        network : commons.network.Network — topology + weights + law.
        clamp   : dict {node_index: scalar_or_(P,)_array} of pinned values.
                  Nodes absent from clamp are free (floating).
        **kw    : forwarded to solve_batched (max_iter, tol).

    Returns:
        V : (P, n_nodes) float array of converged node voltages/pressures.
    """
    n_nodes = network.n_nodes
    weights = np.asarray(network.weights, float)
    law = network.law

    # Determine batch size P from any array-valued clamp entry
    P = 1
    for v in clamp.values():
        arr = np.atleast_1d(v)
        if arr.ndim >= 1:
            P = max(P, arr.shape[0])

    # Build the (P, n_nodes) node-state matrix; clamp fixed nodes
    node_volts = np.full((P, n_nodes), np.nan)
    for node, val in clamp.items():
        node_volts[:, int(node)] = val

    floating = [i for i in range(n_nodes) if i not in clamp]

    # Public assemble_laplacian takes a conductance_fn(u, w) where the caller
    # passes w=1.0 (weight baked in the closure).  solve_batched uses the
    # internal _assemble_laplacian_weighted which passes real w.
    return solve_batched(
        network.edges, node_volts, floating, law, weights, **kw
    )
