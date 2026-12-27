# mechanical_solver.py
"""Quasi-static equilibrium of a spring network by damped Newton (energy minimization) with a
backtracking line search. clamp fixes input/pinned/output DOFs (Dirichlet); the rest are free.
warm-start (x_init) keeps the nudged phase in the free phase's basin; basin_jump flags when a
relaxation lands in a different basin than expected.

Ported near-verbatim from 01-coupled-learning-networks/mechanical_solver.py.
Key regressions to preserve (do not revert):
  - Line-search for-else RuntimeError exhaustion guard (01 commit abdf542): if backtracking
    exhausts all steps without a descent step, raise RuntimeError (do NOT silently proceed).
  - tol=1e-8 (NOT 1e-9): the 1e-9 floor caused warm-started solves to trip the line-search guard.
  - relax_mech stays the RAISING Newton solver: RuntimeError on singular/indefinite stiffness or a
    failed line search — do not catch/mask here.

Solver-seam correction (01 @ 5b59004 / e206ef0, 2026-11-06; promoted 2026-12-24):
  - A RuntimeError from relax_mech means "Newton failed FROM THIS START POINT". It is NOT, by
    itself, a physical event. 01 found that a cold start from the reference geometry on a
    pre-stressed lattice fails the line search even when the equilibrium is unique and stable,
    and that those failures had been counted as buckling/multistability (the earlier note here
    said the same). Only "no stable equilibrium exists" is physics: callers should warm-start,
    fall back to settle(), and count a failure of settle() too as the instability event
    (see mechanical_learning.free_phase_mech).
  - Stability is MEASURED, not inferred from crashes: relax_mech reports info["min_eig"], the
    smallest eigenvalue of the free-DOF tangent stiffness at convergence. Newton converges to
    saddles as readily as to minima, so min_eig < 0 means "stationary, not a minimum".
  - settle() is the Levenberg-Marquardt-damped minimizer that finds a local minimum through
    indefinite regions and never returns a saddle.

Floating-point-floor exit (ported from 01-coupled-learning-networks @ 0d4bc77, Experiment C, 2026-12-25;
staged 2026-12-26): settle(..., floor_tol=None) is opt-in. None leaves settle() as before. With a value, a
solve that stalls with max|force| < floor_tol is returned (info["floor_exit"] = True) if it is a minimum.
"""
import numpy as np
from spring_network import energy, forces, tangent_stiffness


def relax_mech(net, k, l, clamp, x_init=None, max_iter=100, tol=1e-8):
    """Relax the spring network to mechanical equilibrium via damped Newton with backtracking.

    Parameters
    ----------
    net : SpringNetwork
    k   : array of spring stiffnesses (shape: n_edges)
    l   : array of rest lengths (shape: n_edges)
    clamp : dict mapping flat DOF index -> prescribed displacement value (Dirichlet BCs)
    x_init : optional (n_nodes, 2) initial displacement array; defaults to net.x0
    max_iter : maximum Newton iterations
    tol : convergence tolerance on max absolute free-DOF force

    Returns
    -------
    x    : (n_nodes, 2) equilibrium positions
    info : dict with keys 'converged', 'iters', 'energy', 'min_eig' (smallest eigenvalue of the
           free-DOF tangent stiffness at the returned point; < 0 means a saddle, not a minimum)

    Raises
    ------
    RuntimeError : singular tangent stiffness, failed line search, or non-convergence.
    """
    n = net.x0.shape[0]
    x = (net.x0.copy() if x_init is None else np.asarray(x_init, float).copy())
    for d, v in clamp.items():
        node, dim = divmod(d, 2)
        x[node, dim] = v
    free = np.array([d for d in range(2 * n) if d not in clamp], int)
    if free.size == 0:
        return x, {"converged": True, "iters": 0, "energy": energy(net, x, k, l),
                   "min_eig": float("inf")}
    for it in range(max_iter):
        R = forces(net, x, k, l).reshape(-1)[free]          # net force on free DOFs (want 0)
        if np.max(np.abs(R)) < tol:
            Hff = tangent_stiffness(net, x, k, l)[np.ix_(free, free)]
            # stability is MEASURED at convergence: Newton converges to saddles as readily as to minima
            return x, {"converged": True, "iters": it, "energy": energy(net, x, k, l),
                       "min_eig": float(np.linalg.eigvalsh(Hff)[0])}
        H = tangent_stiffness(net, x, k, l)
        Hff = H[np.ix_(free, free)]
        try:
            step = np.linalg.solve(Hff, R)                  # Newton: minimize E (grad = -R, Hess = Hff)
        except np.linalg.LinAlgError:
            raise RuntimeError("singular tangent stiffness (floppy mode?) in relax_mech")
        E0 = energy(net, x, k, l)
        xf = x.reshape(-1).copy()
        s = 1.0
        for _ in range(40):
            xt = xf.copy()
            xt[free] += s * step
            if energy(net, xt.reshape(n, 2), k, l) < E0:
                break
            s *= 0.5
        else:
            raise RuntimeError("relax_mech line search failed to find a descent step "
                               "(indefinite tangent stiffness / saddle?)")
        xf[free] += s * step
        x = xf.reshape(n, 2)
    raise RuntimeError(f"relax_mech did not converge in {max_iter} iters "
                       f"(max|force|={float(np.max(np.abs(R))):.2e})")


def basin_jump(x_free, x_nudged, expected, factor=10.0):
    """Flag a basin change: if the largest node displacement between the two equilibria exceeds
    `factor` times the expected nudge magnitude, the nudged solve fell into a different basin.

    Parameters
    ----------
    x_free   : (n_nodes, 2) free-phase equilibrium positions
    x_nudged : (n_nodes, 2) nudged-phase equilibrium positions
    expected : scalar, expected nudge magnitude (e.g. beta * output_scale)
    factor   : multiplier threshold (default 10.0)

    Returns
    -------
    jumped : bool — True if basin change detected
    disp   : float — max node displacement between the two equilibria
    """
    disp = float(np.max(np.linalg.norm(np.asarray(x_nudged) - np.asarray(x_free), axis=1)))
    return (disp > factor * expected), disp


def settle(net, k, l, clamp, x_init=None, max_iter=200, tol=1e-8, mu0=1e-3, mu_max=1e8,
           floor_tol=None):
    """Find a local energy MINIMUM through indefinite regions (relax_mech is deliberately left as
    the raising Newton solver). Levenberg-Marquardt damped Newton: the tangent stiffness is shifted
    by mu*I until it is positive definite, the step is accepted only if the energy decreases (else
    mu grows), and a converged point with a negative-curvature direction is nudged along it so a
    saddle is never returned.

    Ported from 01-coupled-learning-networks/mechanical_solver.py @ 5b59004.

    floor_tol (opt-in; None keeps the behaviour above exactly; ported from 01 @ 0d4bc77): on a network
    with a large stiffness contrast the energy-decrease test can fail at the floating-point floor while the
    force residual is still a little above tol -- a solver stall, not an instability (seen on 01's snap
    device). With floor_tol set, a point where no energy-decreasing step exists (or max_iter is reached)
    and max|force| < floor_tol is returned as converged with info["floor_exit"] = True if it is a minimum;
    a saddle met where no step exists is escaped as usual. Normal returns then carry
    info["floor_exit"] = False.

    Returns
    -------
    x    : (n_nodes, 2) positions at a local minimum
    info : dict with 'converged', 'iters', 'energy', 'escaped_saddle' (count of saddle nudges) and
           'min_eig' (smallest free-DOF tangent-stiffness eigenvalue; absent only if no DOF is free)

    Raises
    ------
    RuntimeError : only if no energy-decreasing step exists or the iteration budget runs out. A
    failure here (not a failure of relax_mech) is what a caller may count as genuine instability.
    """
    n = net.x0.shape[0]
    x = (net.x0.copy() if x_init is None else np.asarray(x_init, float).copy())
    for d, v in clamp.items():
        node, dim = divmod(d, 2)
        x[node, dim] = v
    free = np.array([d for d in range(2 * n) if d not in clamp], int)
    if free.size == 0:
        return x, {"converged": True, "iters": 0, "energy": energy(net, x, k, l), "escaped_saddle": 0}
    mu = mu0
    escaped = 0
    for it in range(max_iter):
        R = forces(net, x, k, l).reshape(-1)[free]
        H = tangent_stiffness(net, x, k, l)[np.ix_(free, free)]
        if np.max(np.abs(R)) < tol:
            w, V = np.linalg.eigh(H)
            if w[0] > -1e-10:
                info = {"converged": True, "iters": it, "energy": energy(net, x, k, l),
                        "escaped_saddle": escaped, "min_eig": float(w[0])}
                if floor_tol is not None:
                    info["floor_exit"] = False
                return x, info
            # stationary but indefinite: a saddle -- step along the negative-curvature direction
            escaped += 1
            xf = x.reshape(-1).copy()
            xf[free] += 1e-2 * V[:, 0]
            x = xf.reshape(n, 2)
            continue
        E0 = energy(net, x, k, l)
        accepted = False
        for _ in range(40):
            try:
                step = np.linalg.solve(H + mu * np.eye(free.size), R)
            except np.linalg.LinAlgError:
                mu *= 10
                continue
            xt = x.reshape(-1).copy()
            xt[free] += step
            if energy(net, xt.reshape(n, 2), k, l) < E0:
                x = xt.reshape(n, 2)
                mu = max(mu / 3, 1e-12)
                accepted = True
                break
            mu *= 4
            if mu > mu_max:
                break
        if not accepted:
            if floor_tol is not None and np.max(np.abs(R)) < floor_tol:
                w, V = np.linalg.eigh(H)
                if w[0] > -1e-10:      # stalled at the floating-point floor, at a minimum
                    return x, {"converged": True, "iters": it, "energy": E0, "escaped_saddle": escaped,
                               "min_eig": float(w[0]), "floor_exit": True}
                escaped += 1           # stalled at a saddle: escape it and keep going
                xf = x.reshape(-1).copy()
                xf[free] += 1e-2 * V[:, 0]
                x = xf.reshape(n, 2)
                mu = mu0
                continue
            raise RuntimeError("settle: no energy-decreasing step found (mu exhausted)")
    R = forces(net, x, k, l).reshape(-1)[free]
    if floor_tol is not None and np.max(np.abs(R)) < floor_tol:
        w = np.linalg.eigvalsh(tangent_stiffness(net, x, k, l)[np.ix_(free, free)])
        if w[0] > -1e-10:
            return x, {"converged": True, "iters": max_iter, "energy": energy(net, x, k, l),
                       "escaped_saddle": escaped, "min_eig": float(w[0]), "floor_exit": True}
    raise RuntimeError(f"settle did not converge in {max_iter} iters "
                       f"(max|force|={float(np.max(np.abs(R))):.2e})")
