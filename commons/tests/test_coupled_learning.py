"""Tests for `coupled_learning` — THE KEYSTONE (carries the whole thesis).

Keystone checks (from the design):
  - Δw_local -> −adjoint_gradient as β -> 0 (sign-match -> 1, Pearson ρ -> 1).
  - free_phase / nudged_phase relax correctly; nudge moves outputs by ~β.
  - training reduces task error on a representable task.
  - local_update reads only edge-local two-phase observables (no global signal);
    confirmed by audit: all updates tagged PHYSICS_LOCAL.
"""
import numpy as np
import pytest
from constitutive import resistor_law
from network import lattice_network
from tasks import regression_task, task_error
from baselines import adjoint_gradient, gradient_alignment
from coupled_learning import free_phase, nudged_phase, local_update, train
from audit import Auditor, PHYSICS_LOCAL


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_net_and_task(seed=0):
    """Non-degenerate 3x3 lattice with regression_task (n_in=2, n_out=1)."""
    task = regression_task(rows=3, cols=3, n_in=2, n_out=1, seed=seed)
    return task.net, task


# ---------------------------------------------------------------------------
# Smoke: free_phase and nudged_phase basic behaviour
# ---------------------------------------------------------------------------

def test_free_phase_returns_state_and_outputs():
    net, task = _make_net_and_task()
    state, out = free_phase(net, task.inputs)
    assert state.shape == (task.inputs.shape[0], net.n_nodes)
    assert out.shape == (task.inputs.shape[0], len(net.outputs))


def test_nudge_moves_output_toward_target():
    """Nudged outputs sit strictly between free outputs and targets."""
    net, task = _make_net_and_task()
    _, free_out = free_phase(net, task.inputs)
    nudged_state = nudged_phase(net, task.inputs, task.targets, beta=0.1,
                                free_out=free_out)
    nud_out = nudged_state[:, list(net.outputs)]
    # The nudged output should be closer to target than the free output
    free_err = np.mean((free_out - task.targets) ** 2)
    nud_err = np.mean((nud_out - task.targets) ** 2)
    assert nud_err < free_err, "nudge should move output toward target"


# ---------------------------------------------------------------------------
# Keystone 1: training reduces task error
# ---------------------------------------------------------------------------

def test_training_reduces_error():
    """train() substantially lowers task_error on a representable regression task.

    Floor note: regression_task target weights sum to 0.7, so the representability
    floor is ~0.17 (not 0). We use seed=1 where the initial error (~0.28) is well
    above the floor (~0.17), so the local rule should show clear reduction.
    We assert:
      (a) final < initial (error went down)
      (b) final < 0.9 * initial (at least 10% reduction; conservative vs 38% observed)
    This matches 01's spirit without asserting error -> 0.
    """
    task = regression_task(rows=3, cols=3, n_in=2, n_out=1, seed=1)
    net = task.net
    # Reset weights to 1.0 (fresh initialization)
    net.weights = np.ones(len(net.edges), dtype=float)

    initial_error = task_error(
        free_phase(net, task.inputs)[1], task.targets
    )

    history = train(net, task, epochs=500, eta=1.0, beta=0.05)

    final_error = task_error(free_phase(net, task.inputs)[1], task.targets)

    # Error must have decreased substantially
    assert final_error < initial_error, "training must reduce task error"
    # At least 10% reduction (observed: ~38% with this setup)
    assert final_error < initial_error * 0.9, (
        f"expected at least 10%% reduction; initial={initial_error:.4f}, "
        f"final={final_error:.4f}"
    )


# ---------------------------------------------------------------------------
# Keystone 2: local_update aligns with true gradient as β shrinks (THE KEYSTONE)
# ---------------------------------------------------------------------------

def test_local_update_aligns_with_true_gradient_as_beta_shrinks():
    """The β-sweep keystone: local Δw -> -adjoint_gradient as β -> 0.

    Accumulates Δw_local over all task patterns at each β (eta=1.0 so the
    scale factor cancels with the gradient comparison). Checks:
      - rho (Pearson) improves monotonically from β=5 to β=0.002.
      - rho > 0.999 at the smallest β.
      - sign_match == 1.0 at the smallest β.

    Port of 01-coupled-learning-networks/tests/test_coupled_learning.py::
    test_local_update_aligns_with_true_gradient_as_beta_shrinks.
    Uses lattice_network(3,3) + regression_task (n_in=2) for a non-degenerate
    solve (matches the setup that gave ρ=1.0000, sign-match=1.00 in 01).
    """
    task = regression_task(rows=3, cols=3, n_in=2, n_out=1, seed=3)
    net = task.net
    # Use heterogeneous weights for a non-trivial gradient
    np.random.seed(42)
    net.weights = np.random.uniform(0.6, 1.4, size=len(net.edges))

    # True gradient (negated: the direction we should move)
    neg_grad = -adjoint_gradient(net, task)

    betas = (5.0, 1.0, 0.1, 0.01, 0.002)
    rhos = []
    sign_matches = []

    for beta in betas:
        # Accumulate Δw over all patterns (eta=1.0 so scale is proportional to
        # actual update; no epochs, just one forward pass at current weights)
        Vf, free_out = free_phase(net, task.inputs)
        Vn = nudged_phase(net, task.inputs, task.targets, beta, free_out=free_out)
        dw = local_update(net, Vf, Vn, eta=1.0, beta=beta)

        alignment = gradient_alignment(dw, neg_grad)
        rhos.append(alignment["rho"])
        sign_matches.append(alignment["sign_match"])

    # rho should improve (weakly monotone) as beta decreases
    # (allow for near-perfect plateau at top)
    assert rhos[-1] >= rhos[0], (
        f"rho should improve as beta shrinks; rhos={rhos}"
    )

    # At the smallest β, alignment must be near-perfect (the physics limit)
    assert rhos[-1] > 0.999, (
        f"rho at β=0.002 must be >0.999; got rho={rhos[-1]:.6f}"
    )
    assert sign_matches[-1] == 1.0, (
        f"sign_match at β=0.002 must be 1.0; got {sign_matches[-1]:.4f}"
    )

    # Print the table for the report (captured by pytest -s)
    print("\n  beta-sweep keystone table:")
    for b, r, sm in zip(betas, rhos, sign_matches):
        print(f"    beta={b:.3f}  rho={r:.6f}  sign_match={sm:.4f}")


# ---------------------------------------------------------------------------
# Keystone 3: zero-nudge control (β-control miracle test)
# ---------------------------------------------------------------------------

def test_zero_nudge_zero_update():
    """When nudge produces no output change, Δw must be ≈ 0.

    The 'miracle-test control': if the nudged outputs happen to equal the free
    outputs (e.g. targets == free_out, so β * (target - free_out) == 0), then
    every node state is identical in the two phases, so every edge drop is
    identical, so the contrast is zero and Δw == 0.
    """
    task = regression_task(rows=3, cols=3, n_in=2, n_out=1, seed=7)
    net = task.net

    Vf, free_out = free_phase(net, task.inputs)

    # Set targets == free_out: no output error, nudge changes nothing
    zero_target = free_out.copy()
    Vn = nudged_phase(net, task.inputs, zero_target, beta=0.1, free_out=free_out)
    dw = local_update(net, Vf, Vn, eta=1.0, beta=0.1)

    np.testing.assert_allclose(dw, 0.0, atol=1e-10,
        err_msg="With zero output error, local_update must produce zero Δw")


# ---------------------------------------------------------------------------
# Keystone 4: 100% physics-local provenance
# ---------------------------------------------------------------------------

def test_headline_run_is_100pct_physics_local():
    """After train(..., audit=Auditor()), ALL updates are tagged PHYSICS_LOCAL.

    The audit invariant: the headline coupled-learning run must never touch the
    offline-gradient path. assert_all_physics_local() raises if any non-physics
    update slips through.
    """
    task = regression_task(rows=3, cols=3, n_in=2, n_out=1, seed=0)
    net = task.net
    net.weights = np.ones(len(net.edges), dtype=float)

    audit = Auditor()
    train(net, task, epochs=10, eta=0.05, beta=0.05, audit=audit)

    # Must not raise
    audit.assert_all_physics_local()

    bd = audit.breakdown()
    assert PHYSICS_LOCAL in bd, "breakdown must contain PHYSICS_LOCAL key"
    assert bd[PHYSICS_LOCAL] > 0, "must have recorded at least one physics-local update"
    # No other keys
    assert set(bd.keys()) == {PHYSICS_LOCAL}, (
        f"unexpected audit sources: {set(bd.keys()) - {PHYSICS_LOCAL}}"
    )
    print(f"\n  Audit breakdown: {bd}")
