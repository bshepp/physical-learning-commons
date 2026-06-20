"""Tests for `audit` — implement alongside the module (TDD).

Keystone checks (from the design):
  - provenance tagging counts physics-local vs offline-gradient correctly.
  - assert_all_physics_local passes a pure run, raises on a mixed run.
  - breakdown() matches what was recorded.
"""
import pytest
from audit import Auditor, PHYSICS_LOCAL, OFFLINE_GRADIENT


def test_breakdown_counts_by_source():
    a = Auditor()
    a.record(PHYSICS_LOCAL, 5)
    a.record(OFFLINE_GRADIENT, 2)
    assert a.breakdown() == {PHYSICS_LOCAL: 5, OFFLINE_GRADIENT: 2}


def test_assert_all_physics_local_passes_and_fails():
    a = Auditor()
    a.record(PHYSICS_LOCAL, 3)
    a.assert_all_physics_local()  # no raise
    a.record(OFFLINE_GRADIENT, 1)
    with pytest.raises(AssertionError):
        a.assert_all_physics_local()
