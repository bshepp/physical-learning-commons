# tests/test_mechanical_learning.py
"""TDD for mechanical_learning — ported from 01.

Keystone checks:
  - nudge moves readout toward target (warm-started nudged phase).
  - training moves readout toward target and is 100% physics-local (Auditor gate).
  - local_update_mech aligns with -mech_adjoint_gradient as beta->0 (rho->1, sign_match->1).

Uses d=0.1 throughout (d=0.3 crashes the solver on alternating-sign patterns — 01 finding).
eta=0.1 (not 2.0) for single-pattern tasks — 01 found 2.0 destabilises the solver at epoch 4
with a single pattern and no multi-pattern averaging to damp the update.
"""
import numpy as np
import pytest

from spring_network import SpringNetwork, triangulated_lattice, default_rest_lengths, dof
from audit import Auditor, PHYSICS_LOCAL


def _small_task():
    x0, edges = triangulated_lattice(3, 3)
    in_nodes = [0, 1, 2]
    net = SpringNetwork(x0, edges, pinned_dofs=[dof(1, 0), dof(1, 1), dof(0, 0)],
                        input_dofs=[dof(n, 1) for n in in_nodes], output_dof=dof(8, 1))
    l = default_rest_lengths(net)
    k = np.ones(len(edges))
    return net, k, l


def test_nudge_moves_readout_toward_target():
    from mechanical_learning import free_phase_mech, nudged_phase_mech, readout
    net, k, l = _small_task()
    pattern = np.array([1.0, -1.0, 1.0])
    x_free, _ = free_phase_mech(net, k, l, pattern, d=0.1)
    r_free = readout(net, x_free)
    target = r_free + 0.5         # push readout up
    x_nud, _, r0 = nudged_phase_mech(net, k, l, pattern, d=0.1, target=target, beta=0.2, x_free=x_free)
    assert r0 == pytest.approx(r_free, abs=1e-9)
    assert readout(net, x_nud) > r_free   # moved toward the (higher) target


def test_training_moves_readout_toward_target_and_is_physics_local():
    from mechanical_learning import free_phase_mech, readout, train_mech
    net, k0, l0 = _small_task()
    pattern = np.array([1.0, -1.0, 1.0])
    r0 = readout(net, free_phase_mech(net, k0, l0, pattern, d=0.1)[0])
    target = r0 + 0.05   # ask the network to shift its response
    task = {"net": net, "patterns": np.array([pattern]), "labels": np.array([1.0]),
            "d": 0.1, "target_pos": target, "target_neg": -target}
    audit = Auditor()
    # eta=0.1 (not 2.0): 2.0 destabilises the solver on single-pattern tasks (01 finding)
    res = train_mech(task, k0, l0, beta=0.05, eta_k=0.1, eta_l=0.1, epochs=300, audit=audit)
    r_final = res["readouts"][0]
    assert abs(r_final - target) < abs(r0 - target)   # readout moved toward the target
    audit.assert_all_physics_local()                   # 100% physics-local (no-raise = pass)
    assert audit.breakdown() == {PHYSICS_LOCAL: 300 * 2 * len(net.edges)}


def test_local_update_aligns_with_true_gradient_as_beta_shrinks():
    """Mechanical keystone: local_update_mech aligns with -mech_adjoint_gradient as beta->0.

    Uses d=0.1 (d=0.3 causes solver crashes on alternating-sign patterns — 01 finding).
    Reproduces 01's exact configuration: single directional pattern, eta=1.0 for pure
    alignment check (no learning rate scaling affects alignment).
    """
    from mechanical_learning import free_phase_mech, nudged_phase_mech, local_update_mech
    from baselines import mech_adjoint_gradient, gradient_alignment

    x0, edges = triangulated_lattice(3, 3)
    net = SpringNetwork(x0, edges, pinned_dofs=[dof(1, 0), dof(1, 1), dof(0, 0)],
                        input_dofs=[dof(0, 1), dof(2, 1), dof(6, 1)], output_dof=dof(8, 1))
    l = default_rest_lengths(net)
    k = np.linspace(0.8, 1.2, len(edges))
    pattern = np.array([1.0, -1.0, 1.0])
    d = 0.1
    target = 0.1

    gk, gl = mech_adjoint_gradient(net, k, l, np.array([pattern]), d, np.array([target]))
    neg_grad = -np.concatenate([gk, gl])

    rhos = []
    for beta in (5.0, 1.0, 0.1, 0.01, 0.002):
        xf, _ = free_phase_mech(net, k, l, pattern, d)
        xn, _, _ = nudged_phase_mech(net, k, l, pattern, d, target, beta, xf)
        dk, dl = local_update_mech(net, k, l, xf, xn, beta, eta_k=1.0, eta_l=1.0)
        rhos.append(gradient_alignment(np.concatenate([dk, dl]), neg_grad)["rho"])

    # Alignment measurably improves as beta shrinks
    assert rhos[-1] >= rhos[0] + 0.01, f"alignment did not improve: {rhos}"

    # At smallest beta (0.002), check near-perfect alignment
    xf, _ = free_phase_mech(net, k, l, pattern, d)
    xn, _, _ = nudged_phase_mech(net, k, l, pattern, d, target, 0.002, xf)
    dk, dl = local_update_mech(net, k, l, xf, xn, 0.002, eta_k=1.0, eta_l=1.0)
    align = gradient_alignment(np.concatenate([dk, dl]), neg_grad)
    # Keystone claim is sign_match -> 1 and rho -> 1 at the smallest beta
    # (01 reports 1.00 / 1.0000); assert that, not a loose margin.
    assert align["sign_match"] == 1.0, f"sign_match not perfect: {align}"
    assert align["rho"] >= 0.999, f"rho too low: {align}"


# --- Solver-seam fix, promoted from 01 @ cf28568 / 64c0ec8 / e206ef0 (2026-11-06; harvested 2026-12-24) ---
# A cold-started Newton failure is NOT a physical instability: the free phase warm-starts, falls back to
# settle(), rejects saddles, and reports the measured stability margin.

def _snap_net():
    # pre-compressed two-bar snap cell with no inputs (wells at y = +/- sqrt(1.1^2 - 1), saddle at y = 0)
    x0 = np.array([[0.0, 0.0], [1.0, 0.0], [2.0, 0.0]])
    net = SpringNetwork(x0, [(0, 1), (1, 2)], pinned_dofs=[dof(0, 0), dof(0, 1), dof(2, 0), dof(2, 1)],
                        input_dofs=[], output_dof=dof(1, 1))
    return net, np.array([1.0, 1.0]), np.array([1.1, 1.1])


def test_free_phase_rescues_a_newton_failure_and_flags_it():
    from mechanical_learning import free_phase_mech
    net, k, l = _snap_net()
    near_saddle = net.x0.copy()
    near_saddle[1, 1] = 0.02
    with pytest.raises(RuntimeError):
        free_phase_mech(net, k, l, np.array([]), 1.0, x_init=near_saddle, robust=False)
    x, info = free_phase_mech(net, k, l, np.array([]), 1.0, x_init=near_saddle)
    assert info["rescued"] is True and abs(abs(x[1, 1]) - np.sqrt(1.1 ** 2 - 1)) < 1e-6
    x2, info2 = free_phase_mech(net, k, l, np.array([]), 1.0, x_init=x)   # warm start from the well
    assert info2["rescued"] is False and x2 == pytest.approx(x, abs=1e-8)


def test_free_phase_never_returns_a_saddle():
    from mechanical_learning import free_phase_mech
    net, k, l = _snap_net()
    # started exactly AT the saddle Newton "converges" immediately (zero force); the free phase must reject it
    x, info = free_phase_mech(net, k, l, np.array([]), 1.0, x_init=net.x0.copy())
    assert info["rescued"] is True and info["min_eig"] > 0 and abs(abs(x[1, 1]) - np.sqrt(1.1 ** 2 - 1)) < 1e-6


def test_train_mech_tracks_the_stability_margin_and_counts_rescues():
    from mechanical_learning import free_phase_mech, readout, train_mech
    net, k0, l0 = _small_task()
    pattern = np.array([1.0, -1.0, 1.0])
    r0 = readout(net, free_phase_mech(net, k0, l0, pattern, d=0.1)[0])
    task = {"net": net, "patterns": np.array([pattern]), "labels": np.array([1.0]),
            "d": 0.1, "target_pos": r0 + 0.05, "target_neg": -(r0 + 0.05)}
    res = train_mech(task, k0, l0, beta=0.05, eta_k=0.1, eta_l=0.1, epochs=5)
    assert len(res["min_eig_history"]) == 5 and all(v > 0 for v in res["min_eig_history"])
    assert res["rescues"] == 0
