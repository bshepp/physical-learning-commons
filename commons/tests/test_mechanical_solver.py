# tests/test_mechanical_solver.py
"""Port of 01-coupled-learning-networks/tests/test_mechanical_solver.py.

Tests:
  - relax_mech finds the known equilibrium on a small pinned 2-node bridge lattice.
  - warm-start from equilibrium reproduces equilibrium (tol=1e-8).
  - basin_jump detector flags a snap-through and returns False for a normal small move.
"""
import numpy as np
import pytest
from spring_network import SpringNetwork, default_rest_lengths, dof
from mechanical_solver import relax_mech, basin_jump


def _bridge():
    # anchors (0,0) and (2,0) pinned; free node near (1,1); rest length sqrt(2) -> equilibrium (1,1)
    x0 = np.array([[0.0, 0.0], [1.0, 1.0], [2.0, 0.0]])
    edges = [(0, 1), (1, 2)]
    net = SpringNetwork(x0, edges, pinned_dofs=[dof(0, 0), dof(0, 1), dof(2, 0), dof(2, 1)],
                        input_dofs=[], output_dof=dof(1, 1))
    l = default_rest_lengths(net)   # both sqrt(2)
    return net, l


def test_relax_finds_known_equilibrium():
    net, l = _bridge()
    k = np.array([1.0, 1.0])
    clamp = {d: net.x0.reshape(-1)[d] for d in net.pinned_dofs}  # anchors at reference
    x_init = net.x0.copy()
    x_init[1] = [1.0, 0.6]   # perturb free node off the (1,1) equilibrium
    x, info = relax_mech(net, k, l, clamp, x_init=x_init)
    assert info["converged"]
    # position precision ~ force-tol/k ~ 1e-8; assert comfortably inside that
    assert x[1] == pytest.approx([1.0, 1.0], abs=1e-7)


def test_warm_start_reproduces_equilibrium():
    net, l = _bridge()
    k = np.array([1.0, 1.0])
    clamp = {d: net.x0.reshape(-1)[d] for d in net.pinned_dofs}
    x1, _ = relax_mech(net, k, l, clamp, x_init=net.x0.copy())
    x2, _ = relax_mech(net, k, l, clamp, x_init=x1.copy())       # warm start from equilibrium
    assert x2 == pytest.approx(x1, abs=1e-8)


def test_basin_jump_detector():
    a = np.array([[0.0, 0.0], [1.0, 1.0]])
    near = a + np.array([[0.0, 0.0], [0.0, 0.02]])
    far = np.array([[0.0, 0.0], [1.0, -1.0]])
    assert basin_jump(a, near, expected=0.05)[0] is False
    assert basin_jump(a, far, expected=0.05)[0] is True


# --- Solver-seam fix, promoted from 01 @ 5b59004 / e206ef0 (2026-11-06; harvested 2026-12-24) ---------

def _snap_cell():
    # pre-compressed two-bar von-Mises cell: apex wells at y = +/- sqrt(1.1^2 - 1), saddle at y = 0
    x0 = np.array([[0.0, 0.0], [1.0, 0.0], [2.0, 0.0]])
    net = SpringNetwork(x0, [(0, 1), (1, 2)], pinned_dofs=[dof(0, 0), dof(0, 1), dof(2, 0), dof(2, 1)],
                        input_dofs=[], output_dof=dof(1, 1))
    k = np.array([1.0, 1.0])
    l = np.array([1.1, 1.1])
    clamp = {d: x0.reshape(-1)[d] for d in net.pinned_dofs}
    return net, k, l, clamp


def test_settle_finds_a_well_where_relax_mech_raises_and_never_returns_the_saddle():
    from mechanical_solver import settle
    net, k, l, clamp = _snap_cell()
    well = np.sqrt(1.1 ** 2 - 1.0)
    near_saddle = net.x0.copy()
    near_saddle[1, 1] = 0.02
    with pytest.raises(RuntimeError):
        relax_mech(net, k, l, clamp, x_init=near_saddle)              # Newton refuses indefinite regions
    x, info = settle(net, k, l, clamp, x_init=near_saddle)
    assert info["converged"] and abs(abs(x[1, 1]) - well) < 1e-6      # lands in a well
    x_s, info_s = settle(net, k, l, clamp, x_init=net.x0.copy())      # exactly AT the saddle (zero force)
    assert info_s["escaped_saddle"] >= 1 and abs(abs(x_s[1, 1]) - well) < 1e-6
    start = np.array([[0.0, 0.0], [1.0, 0.3], [2.0, 0.0]])
    x_in, _ = settle(net, k, l, clamp, x_init=start)
    x_ref, _ = relax_mech(net, k, l, clamp, x_init=start)
    assert x_in == pytest.approx(x_ref, abs=1e-7)                     # in-basin it agrees with Newton


def test_relax_reports_the_measured_stability_margin():
    net, l = _bridge()
    k = np.array([1.0, 1.0])
    clamp = {d: net.x0.reshape(-1)[d] for d in net.pinned_dofs}
    _, info = relax_mech(net, k, l, clamp, x_init=net.x0.copy())
    assert info["min_eig"] > 0                                        # a genuine minimum
    net_s, k_s, l_s, clamp_s = _snap_cell()
    _, info_s = relax_mech(net_s, k_s, l_s, clamp_s, x_init=net_s.x0.copy())   # started exactly at the saddle
    assert info_s["converged"] and info_s["min_eig"] < 0              # Newton "converges" to the saddle: measured


# --- settle(floor_tol=...), ported from 01 @ 0d4bc77 (Experiment C; staged 2026-12-26) --------------------

def test_settle_default_has_no_floor_exit_key_and_opt_in_reports_it():
    # floor_tol is opt-in: without it settle()'s info is what it was; with it the key is present
    from mechanical_solver import settle
    net, k, l, clamp = _snap_cell()
    start = np.array([[0.0, 0.0], [1.0, 0.3], [2.0, 0.0]])
    x_a, info_a = settle(net, k, l, clamp, x_init=start)
    assert "floor_exit" not in info_a
    x_b, info_b = settle(net, k, l, clamp, x_init=start, floor_tol=1e-6)
    assert info_b["floor_exit"] is False                       # an ordinary convergence, flagged as such
    assert x_b == pytest.approx(x_a, abs=1e-12)                # and the same point


def test_settle_floor_exit_returns_a_minimum_and_never_a_saddle():
    # Written for the commons: 01's own test of the stall walks its snap device, which is not ported.
    # tol=0.0 cannot be met, so every solve ends at the floating-point floor.
    from mechanical_solver import settle
    net, k, l, clamp = _snap_cell()
    well = np.sqrt(1.1 ** 2 - 1.0)
    start = np.array([[0.0, 0.0], [1.0, 0.3], [2.0, 0.0]])
    with pytest.raises(RuntimeError):
        settle(net, k, l, clamp, x_init=start, tol=0.0)
    x, info = settle(net, k, l, clamp, x_init=start, tol=0.0, floor_tol=1e-6)
    assert info["floor_exit"] is True and info["min_eig"] > 0
    assert abs(abs(x[1, 1]) - well) < 1e-5
    x_s, info_s = settle(net, k, l, clamp, x_init=net.x0.copy(), tol=0.0, floor_tol=1e-6)   # AT the saddle
    assert info_s["escaped_saddle"] >= 1 and info_s["min_eig"] > 0
    assert abs(abs(x_s[1, 1]) - well) < 1e-5


# --- default path of settle() vs the pre-floor_tol function (review of promote/01-experiment-c, 2026-12-30) ---

def _frozen(name):
    """Load a frozen copy of an old commons module from tests/data (see its README)."""
    import importlib.util
    import pathlib
    path = pathlib.Path(__file__).parent / "data" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_settle_default_path_is_bit_identical_to_the_pre_floor_tol_function():
    # "The default path is unchanged" is a claim about the old code: run both in one process.
    from spring_network import triangulated_lattice
    from mechanical_solver import settle
    old_settle = _frozen("mechanical_solver_at_143ee73").settle

    def run(fn, *a, **kw):
        try:
            x, info = fn(*a, **kw)
            return ("ok", x.tobytes(), sorted((k, repr(v)) for k, v in info.items()))
        except RuntimeError as e:
            return ("raise", str(e)[:28])

    cases = []
    net, k, l, clamp = _snap_cell()
    for y in (-0.5, -0.02, 0.0, 1e-9, 0.02, 0.3, 0.5):       # through, at and beside the saddle
        s = net.x0.copy()
        s[1, 1] = y
        cases.append((net, k, l, clamp, s))
    for trial in range(12):                                   # pre-stressed lattices, stiffness contrast 1e4
        X, E = triangulated_lattice(3, 3)
        lat = SpringNetwork(X, E, pinned_dofs=[dof(1, 0), dof(1, 1), dof(0, 0)],
                            input_dofs=[dof(0, 1), dof(2, 1)], output_dof=dof(8, 1))
        g = np.random.default_rng(100 + trial)
        kk = 10 ** g.uniform(-2, 2, len(E))
        ll = default_rest_lengths(lat) * g.uniform(0.6, 1.5, len(E))
        cl = {d: X.reshape(-1)[d] for d in lat.pinned_dofs}
        for d in lat.input_dofs:
            cl[d] = X.reshape(-1)[d] + g.uniform(-0.5, 0.5)
        cases.append((lat, kk, ll, cl, X + g.normal(0, 0.15, X.shape)))

    n_returned = 0
    for (nt, kk, ll, cl, s) in cases:
        for kw in ({}, {"max_iter": 12}, {"tol": 1e-12}):
            a = run(old_settle, nt, kk, ll, cl, x_init=s, **kw)
            b = run(settle, nt, kk, ll, cl, x_init=s, **kw)
            assert a == b
            n_returned += (a[0] == "ok")
    assert n_returned >= 20          # the comparison is not vacuous: most cases return a point
