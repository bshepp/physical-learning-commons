"""Tests for `baselines` — TDD.

Keystone checks:
  - adjoint_gradient == finite_difference_gradient on a tiny resistor network (max err < 1e-6).
  - offline_train converges on a representable regression task.
  - gradient_alignment reports sign-match and ρ correctly on known vectors.
  - mech_adjoint_gradient vs central-difference (skipped until Tasks 8-9 land).
"""
import numpy as np
import pytest

from constitutive import resistor_law
from network import lattice_network
from tasks import regression_task
from baselines import (
    adjoint_gradient,
    finite_difference_gradient,
    offline_train,
    gradient_alignment,
    _free_phase_batched,
)


# ---------------------------------------------------------------------------
# KEYSTONE: adjoint == finite-difference on scalar resistor network
# ---------------------------------------------------------------------------

def test_adjoint_matches_finite_difference():
    """Adjoint gradient must equal central-difference gradient to < 1e-6 max abs err.

    Uses the task's own network (n_in=2, n_out=1) so the Laplacian is non-degenerate
    (two different input voltages drive current through the grid) and the gradient
    is non-trivially non-zero, making this a real keystone cross-check.
    """
    task = regression_task(seed=2)   # seed=2 for a different weight init
    net = task.net
    # Perturb weights slightly from uniform so the gradient varies across edges
    rng = np.random.default_rng(42)
    net.weights = rng.uniform(0.5, 1.5, len(net.edges))
    g_adj = adjoint_gradient(net, task)
    g_fd  = finite_difference_gradient(net, task, eps=1e-6)
    max_err = float(np.max(np.abs(g_adj - g_fd)))
    assert max_err < 1e-6, f"max abs err = {max_err:.2e} (should be < 1e-6)"
    # Sanity: gradient should be non-trivially non-zero
    assert np.max(np.abs(g_adj)) > 1e-8, "gradient is suspiciously zero"


# ---------------------------------------------------------------------------
# offline_train converges on a representable task
# ---------------------------------------------------------------------------

def test_offline_train_converges():
    """offline_train should reduce error relative to the initial state.

    The regression_task with a 3x3 grid has a representability floor ~0.15
    (the target weights 0.4, 0.3 sum to < 1, pushing targets below what a
    pure convex-combination network can achieve). So we check that:
      (a) error is reduced from the initial value, and
      (b) the final error is below a generous ceiling.
    """
    task = regression_task(seed=1)     # seed=1 has larger initial error, more headroom
    net = task.net
    # Score before training
    V0 = _free_phase_batched(net, task.inputs)
    out0 = V0[:, list(net.outputs)]
    from tasks import task_error
    initial_error = task_error(out0, task.targets)

    result = offline_train(net, task, epochs=400, lr=1.0)
    assert result["final_error"] < initial_error, (
        f"final_error={result['final_error']:.4f} must be < initial_error={initial_error:.4f}"
    )
    assert result["final_error"] < 0.25, (
        f"final_error={result['final_error']:.4f} should be < 0.25 (representability ceiling)"
    )


def test_offline_train_history_length():
    """history should have exactly `epochs` entries."""
    task = regression_task(seed=0)
    result = offline_train(task.net, task, epochs=20, lr=0.1)
    assert len(result["history"]) == 20


def test_offline_train_audit_records_offline_gradient():
    """When an audit is provided, offline_train tags OFFLINE_GRADIENT entries."""
    from audit import Auditor, OFFLINE_GRADIENT
    task = regression_task(seed=0)
    aud = Auditor()
    offline_train(task.net, task, epochs=5, lr=0.1, audit=aud)
    breakdown = aud.breakdown()
    assert OFFLINE_GRADIENT in breakdown
    assert breakdown[OFFLINE_GRADIENT] > 0


# ---------------------------------------------------------------------------
# gradient_alignment unit test on known vectors
# ---------------------------------------------------------------------------

def test_gradient_alignment_identical():
    v = np.array([1.0, -2.0, 3.0, -0.5])
    result = gradient_alignment(v, v)
    assert result["sign_match"] == pytest.approx(1.0)
    assert result["rho"] == pytest.approx(1.0)
    assert result["cosine"] == pytest.approx(1.0)


def test_gradient_alignment_opposite():
    v = np.array([1.0, -2.0, 3.0, -0.5])
    result = gradient_alignment(v, -v)
    assert result["sign_match"] == pytest.approx(0.0)
    assert result["cosine"] == pytest.approx(-1.0)
    assert result["rho"] == pytest.approx(-1.0)


def test_gradient_alignment_keys():
    v = np.array([1.0, 2.0, -1.0])
    result = gradient_alignment(v, v * 0.5)
    assert set(result.keys()) == {"sign_match", "rho", "cosine"}


# ---------------------------------------------------------------------------
# KEYSTONE (elastic): mech_adjoint_gradient vs central-difference
# Skip until spring_network / mechanical_solver are promoted (Tasks 8-9).
# ---------------------------------------------------------------------------

def test_mech_adjoint_matches_finite_difference():
    """mech_adjoint_gradient vs central-difference for both k and l at d=0.1.

    NOTE: d=0.3 crashes the solver on alternating-sign patterns (01 finding);
    use d=0.1 here.
    """
    from baselines import mech_adjoint_gradient
    from tasks import parity3_mech_task

    task = parity3_mech_task(rows=4, cols=4, d=0.1, seed=0)
    net = task["net"]
    patterns = task["patterns"]
    labels = task["labels"]
    d = task["d"]
    targets = np.where(labels > 0, task["target_pos"], task["target_neg"])

    # Use only the first 2 patterns for speed
    patterns_sub = patterns[:2]
    targets_sub = targets[:2]

    eps = 1e-4
    k0 = net.k.copy() if hasattr(net, "k") else np.ones(len(net.edges))
    l0 = net.l0.copy() if hasattr(net, "l0") else np.ones(len(net.edges))

    gk, gl = mech_adjoint_gradient(net, k0, l0, patterns_sub, d, targets_sub)

    # Central-difference for k
    from mechanical_learning import free_phase_mech, readout
    def loss_at(k, l):
        total = 0.0
        for p_idx in range(len(patterns_sub)):
            x, _ = free_phase_mech(net, k, l, patterns_sub[p_idx], d)
            r = readout(net, x)
            total += 0.5 * (r - targets_sub[p_idx]) ** 2
        return total / len(patterns_sub)

    gk_fd = np.zeros_like(k0)
    for b in range(len(k0)):
        kp, km = k0.copy(), k0.copy()
        kp[b] += eps; km[b] -= eps
        gk_fd[b] = (loss_at(kp, l0) - loss_at(km, l0)) / (2 * eps)

    gl_fd = np.zeros_like(l0)
    for b in range(len(l0)):
        lp, lm = l0.copy(), l0.copy()
        lp[b] += eps; lm[b] -= eps
        gl_fd[b] = (loss_at(k0, lp) - loss_at(k0, lm)) / (2 * eps)

    assert np.max(np.abs(gk - gk_fd)) < 1e-4, "k adjoint/FD mismatch"
    assert np.max(np.abs(gl - gl_fd)) < 1e-4, "l adjoint/FD mismatch"


# ---------------------------------------------------------------------------
# Two-ceiling menu (ported/generalized from 02's ceilings.py)
#   learnability_ceiling  — substrate-INDEPENDENT MLP backprop: "is the task learnable at all?"
#   representability_ceiling — offline-optimize the substrate's OWN weights: "can THIS net express it?"
# ---------------------------------------------------------------------------

_XOR_X = np.array([[-1.0, -1.0], [-1.0, 1.0], [1.0, -1.0], [1.0, 1.0]])
_XOR_Y = np.array([-1, 1, 1, -1])     # parity-2 / XOR — linearly inseparable


def test_learnability_ceiling_solves_xor():
    """The learnability ceiling (an ideal tanh-MLP under backprop) solves XOR on most seeds —
    a linearly inseparable task is still learnable by a gradient learner."""
    from baselines import learnability_ceiling
    res = learnability_ceiling(_XOR_X, _XOR_Y, n_hid=8, n_restarts=10, epochs=3000, lr=0.5)
    assert res["frac_solved"] >= 0.5, (
        f"XOR should be learnable by a tanh-MLP ceiling; frac_solved={res['frac_solved']}"
    )


def test_learnability_ceiling_result_shape():
    """Returns exactly frac_solved + n_seeds; n_seeds == n_restarts."""
    from baselines import learnability_ceiling
    res = learnability_ceiling(_XOR_X, _XOR_Y, n_restarts=5, epochs=500)
    assert set(res.keys()) == {"frac_solved", "n_seeds"}
    assert res["n_seeds"] == 5


def test_representability_ceiling_gradient_matches_or_beats_offline_train():
    """The gradient ceiling (L-BFGS multi-restart on the adjoint) reaches an error at least as
    low as offline_train's plain GD — it's the better-converged representability probe (a guard
    against the budget-artifact failure mode)."""
    from baselines import representability_ceiling
    task_gd = regression_task(seed=1)
    ot = offline_train(task_gd.net, task_gd, epochs=400, lr=1.0)
    task_lb = regression_task(seed=1)           # fresh, independent net (same task)
    res = representability_ceiling(task_lb.net, task_lb, method="gradient",
                                   score="error", n_restarts=3, maxiter=200)
    assert res["error"] <= ot["final_error"] * 1.05, (
        f"L-BFGS ceiling {res['error']:.4f} should match/beat GD offline_train {ot['final_error']:.4f}"
    )
    assert res["error"] < 0.25
    assert {"error", "weights", "method", "score"} <= set(res.keys())


def test_representability_ceiling_de_reaches_ceiling():
    """The gradient-free DE method also reaches the representable ceiling on a representable task."""
    from baselines import representability_ceiling
    task = regression_task(seed=1)
    res = representability_ceiling(task.net, task, method="de", score="error",
                                   n_restarts=2, maxiter=80)
    assert res["error"] < 0.25, f"DE ceiling {res['error']:.4f} should reach the representable ceiling"


def test_representability_ceiling_separation_requires_labels():
    """score='separation' without labels is a contract error."""
    from baselines import representability_ceiling
    task = regression_task(seed=0)
    with pytest.raises(ValueError):
        representability_ceiling(task.net, task, score="separation", labels=None)


def test_representability_ceiling_separation_with_labels():
    """score='separation' (DE) returns a finite separation under the metric + the best weights."""
    from baselines import representability_ceiling
    task = regression_task(seed=0, n_samples=8)
    # a monotone-separable labeling the passive resistor net can actually separate
    labels = np.where(task.inputs.sum(axis=1) > np.median(task.inputs.sum(axis=1)), 1, -1)
    res = representability_ceiling(task.net, task, method="de", score="separation",
                                   labels=labels, n_restarts=2, maxiter=80)
    assert "separation" in res and np.isfinite(res["separation"])
    assert res["weights"].shape[0] == len(task.net.edges)


# ---------------------------------------------------------------------------
# representability_ceiling(scale_free=, confirm_tol=) — resolves the RECONCILE in
# PROMOTION-01-experiment-c (2026-12-30). 01 found that L-BFGS-B's tolerances are absolute below a
# loss of 1, so a small-scale task "converges" without moving; the same holds for this function.
# ---------------------------------------------------------------------------

def _scaled_regression(seed, s):
    """A linear resistor net is scale-free: scaling inputs and targets by s leaves the task, and its
    normalized error at any weights, unchanged. So a representability ceiling must not depend on s."""
    from tasks import Task
    t = regression_task(seed=seed)
    return Task("regression", t.net, t.inputs * s, t.targets * s)


def test_representability_ceiling_scale_free_does_not_depend_on_the_task_scale():
    from baselines import representability_ceiling
    for seed in (0, 1, 2):
        big = _scaled_regression(seed, 1.0)
        small = _scaled_regression(seed, 1e-3)
        e_big = representability_ceiling(big.net, big, method="gradient", scale_free=True)["error"]
        e_small = representability_ceiling(small.net, small, method="gradient", scale_free=True)["error"]
        assert e_small == pytest.approx(e_big, rel=1e-3), (
            f"seed {seed}: the same task at scale 1e-3 gave ceiling {e_small:.4f} vs {e_big:.4f}")


def test_representability_ceiling_scale_free_repairs_a_small_scale_false_negative():
    # The measured flaw (seed 1, scale 1e-3): the raw-loss path stops early and reports a ceiling
    # about a third worse than the one the same task has at scale 1. scale_free reaches that one.
    from baselines import representability_ceiling
    ref = _scaled_regression(1, 1.0)
    e_ref = representability_ceiling(ref.net, ref, method="gradient")["error"]
    raw = _scaled_regression(1, 1e-3)
    e_raw = representability_ceiling(raw.net, raw, method="gradient")["error"]
    fixed = _scaled_regression(1, 1e-3)
    e_fixed = representability_ceiling(fixed.net, fixed, method="gradient", scale_free=True)["error"]
    assert e_raw > 1.2 * e_ref               # the default path's false negative, as measured
    assert e_fixed == pytest.approx(e_ref, rel=1e-3)


def test_representability_ceiling_confirm_tol_restarts_from_the_best_point_and_reports_it():
    from baselines import representability_ceiling
    a = _scaled_regression(2, 1.0)
    plain = representability_ceiling(a.net, a, method="gradient", scale_free=True)
    assert "confirmed" not in plain and "confirmations" not in plain      # opt-in: keys absent by default
    b = _scaled_regression(2, 1.0)
    conf = representability_ceiling(b.net, b, method="gradient", scale_free=True, confirm_tol=1e-3)
    assert conf["confirmed"] is True and conf["confirmations"] >= 1
    assert conf["error"] <= plain["error"] * (1 + 1e-9)                    # a restart can only improve it


def test_representability_ceiling_default_path_is_bit_identical_to_the_old_function():
    # "The default path is unchanged" is tested against the old code, in one process.
    import importlib.util
    import pathlib
    from baselines import representability_ceiling
    path = pathlib.Path(__file__).parent / "data" / "baselines_at_143ee73.py"
    spec = importlib.util.spec_from_file_location("baselines_at_143ee73", path)
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    for seed in (0, 1, 2):
        for s in (1.0, 1e-2):
            for method, kw in (("gradient", {}), ("gradient", {"n_restarts": 2, "maxiter": 50}),
                               ("de", {"n_restarts": 1, "maxiter": 20})):
                ta, tb = _scaled_regression(seed, s), _scaled_regression(seed, s)
                ra = old.representability_ceiling(ta.net, ta, method=method, seed=seed, **kw)
                rb = representability_ceiling(tb.net, tb, method=method, seed=seed, **kw)
                assert set(ra) == set(rb)
                assert ra["error"] == rb["error"]
                assert ra["weights"].tobytes() == rb["weights"].tobytes()
