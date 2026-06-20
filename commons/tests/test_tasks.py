"""Tests for `tasks` — ported from 01-coupled-learning-networks/tests/test_tasks.py
with additional two_sided_separation sign tests and a verdict table.

Keystone checks:
  - allostery + regression datasets well-formed; error metrics correct.
  - verdict returns PASS / FORECLOSE / AMBIGUOUS at the pre-registered thresholds.
  - two_sided_separation: positive when classes are separable, negative on overlap.
  - parity3_mech_task: guarded by skip until spring_network is promoted (Task 8).
"""
import numpy as np
import pytest
from tasks import (
    task_error,
    regression_task,
    allostery_task,
    verdict,
    two_sided_separation,
    verdict_b,
)


def test_task_error_zero_and_positive():
    t = np.array([[0.4], [0.6]])
    assert task_error(t, t) == pytest.approx(0.0)
    assert task_error(t + 0.1, t) > 0.0


def test_regression_targets_representable():
    # passive network output obeys the maximum principle: target must lie within input range
    task = regression_task()
    assert task.targets.min() >= 0.0
    assert task.targets.max() <= task.inputs.max() + 1e-9


def test_allostery_targets_are_ratio_of_source():
    task = allostery_task(ratio=0.5)
    assert task.targets == pytest.approx(0.5 * task.inputs)


def test_verdict_branches():
    """Verdict table: PASS / FORECLOSE / AMBIGUOUS at pre-registered thresholds."""
    # PASS: learns (local <= baseline*(1+tol)) AND aligned (sign_match>=0.95, rho>=0.9)
    assert verdict(0.01, 0.01, 1.0, 1.0)["status"] == "PASS"
    # FORECLOSE: local cannot reach baseline (local >> baseline)
    assert verdict(0.5, 0.01, 1.0, 1.0)["status"] == "FORECLOSE"
    # AMBIGUOUS: learns but not aligned
    assert verdict(0.01, 0.01, 0.5, 0.5)["status"] == "AMBIGUOUS"


def test_verdict_returns_dict_with_fields():
    result = verdict(0.05, 0.04, 1.0, 1.0)
    assert "status" in result
    assert "local_error" in result
    assert "baseline_error" in result
    assert "sign_match" in result
    assert "rho" in result


# --- two_sided_separation sign tests ---

def test_two_sided_separation_positive_when_separable():
    """Classes perfectly separated: pos readings all high, neg all low."""
    r = np.array([0.8, 0.9, 0.1, 0.05])
    y = np.array([1, 1, -1, -1])
    sep = two_sided_separation(r, y)
    assert sep > 0.0, f"Expected positive separation for separable classes, got {sep}"


def test_two_sided_separation_negative_on_overlap():
    """Classes overlap in both polarities: interleaved so neither sign can separate."""
    # pos readings span [0.2, 0.8], neg readings span [0.1, 0.9] — each contains the other
    r = np.array([0.2, 0.8, 0.1, 0.9])
    y = np.array([1,   1,   -1,  -1])
    # min(pos)-max(neg) = 0.2 - 0.9 = -0.7; min(neg)-max(pos) = 0.1 - 0.8 = -0.7 -> max=-0.7
    sep = two_sided_separation(r, y)
    assert sep <= 0.0, f"Expected non-positive separation for overlapping classes, got {sep}"


def test_two_sided_separation_empty_class_returns_neginf():
    """Only one class present: separation is undefined — returns -inf."""
    r = np.array([0.1, 0.2, 0.3])
    y = np.array([1, 1, 1])
    assert two_sided_separation(r, y) == float("-inf")


# --- verdict_b tests ---

def test_verdict_b_multistability_foreclose():
    result = verdict_b(local_sep=0.5, baseline_sep=0.5, floor=0.1,
                       jump_rate=0.3, sign_match=1.0, rho=1.0)
    assert result["status"] == "MULTISTABILITY-FORECLOSE"


def test_verdict_b_foreclose_representability():
    result = verdict_b(local_sep=0.5, baseline_sep=-0.1, floor=0.1,
                       jump_rate=0.0, sign_match=1.0, rho=1.0)
    assert result["status"] == "FORECLOSE-REPRESENTABILITY"


def test_verdict_b_foreclose_learnability():
    result = verdict_b(local_sep=-0.1, baseline_sep=0.5, floor=0.1,
                       jump_rate=0.0, sign_match=1.0, rho=1.0)
    assert result["status"] == "FORECLOSE-LEARNABILITY"


def test_verdict_b_pass():
    # floor=0.1, local_sep=0.5 -> snr=5.0 >= k=3.0, sign_match=1.0>=0.9, rho=1.0>=0.8
    result = verdict_b(local_sep=0.5, baseline_sep=0.5, floor=0.1,
                       jump_rate=0.0, sign_match=1.0, rho=1.0)
    assert result["status"] == "PASS"


def test_verdict_b_ambiguous():
    # snr >= k but alignment fails -> AMBIGUOUS
    result = verdict_b(local_sep=0.5, baseline_sep=0.5, floor=0.1,
                       jump_rate=0.0, sign_match=0.5, rho=0.5)
    assert result["status"] == "AMBIGUOUS"


@pytest.mark.skip(reason="RECONCILE(00-agent): vs self-assembly canonical separation — "
                          "parity3_mech_task requires spring_network (Task 8, not yet promoted)")
def test_parity3_mech_task_shape():
    from tasks import parity3_mech_task
    task = parity3_mech_task()
    assert task["patterns"].shape == (8, 3)
    assert task["labels"].shape == (8,)
    assert set(task.keys()) >= {"net", "patterns", "labels", "d", "target_pos", "target_neg"}
