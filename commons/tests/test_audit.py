"""Tests for `audit` — the two-axis provenance recorder + the legacy one-axis adapter.

Canonical (two-axis `Audit`, promoted from 04, per lessons-ledger#audit-is-two-axis):
  - record/breakdown count by (gradient_source, write_mechanism).
  - is_pure / assert_provenance gate an exact provenance.
  - is_physical gates "physics on both axes" (the PASS gate), substrate-agnostic.
  - open vocab by default; closed vocab rejects typos (recovers 04's strict recorder).

Legacy (one-axis `Auditor`, 01 API, now an adapter over `Audit`):
  - provenance tagging counts physics-local vs offline-gradient correctly.
  - assert_all_physics_local passes a pure run, raises on a mixed run.
  - breakdown() matches what was recorded.
"""
import pytest
from audit import (
    Audit, Auditor,
    PHYSICAL, CPU, ELECTRONIC,
    PHYSICS_LOCAL, OFFLINE_GRADIENT,
)


# --- two-axis Audit (canonical) ------------------------------------------------

def test_breakdown_counts_by_two_axes():
    a = Audit()
    a.record("optical", "physical-medium", 3)
    a.record("cpu", "electronic", 2)
    a.record("optical", "physical-medium")  # default n_updates=1
    assert a.breakdown() == {("optical", "physical-medium"): 4, ("cpu", "electronic"): 2}
    assert a.total() == 6


def test_is_pure_requires_single_provenance_and_nonempty():
    a = Audit()
    assert not a.is_pure("optical", "physical-medium")  # empty -> not pure
    a.record("optical", "physical-medium", 5)
    assert a.is_pure("optical", "physical-medium")
    a.record("cpu", "electronic", 1)
    assert not a.is_pure("optical", "physical-medium")


def test_assert_provenance_passes_pure_raises_mixed_and_empty():
    a = Audit()
    with pytest.raises(AssertionError):
        a.assert_provenance(PHYSICAL, PHYSICAL)  # empty must raise
    a.record(PHYSICAL, PHYSICAL, 4)
    a.assert_provenance(PHYSICAL, PHYSICAL)       # pure -> no raise
    a.record(CPU, ELECTRONIC, 1)
    with pytest.raises(AssertionError):
        a.assert_provenance(PHYSICAL, PHYSICAL)


def test_is_physical_gates_both_axes():
    a = Audit()
    a.record(PHYSICAL, PHYSICAL, 3)
    assert a.is_physical()                          # physical on both axes -> PASS gate open
    a.record(CPU, ELECTRONIC, 1)
    assert not a.is_physical()                      # an offline/electronic write -> gate closed


def test_is_physical_accepts_substrate_specific_poles():
    # 04 names its physical poles 'optical' (gradient) and 'physical-medium' (write).
    a = Audit()
    a.record("optical", "physical-medium", 2)
    assert a.is_physical(physical_values=("optical", "physical-medium"))
    assert not a.is_physical()                      # default poles don't recognize 04's strings


def test_open_vocab_accepts_any_nonempty_string_but_rejects_empty():
    a = Audit()
    a.record("anything", "goes", 1)                 # open vocab: fine
    assert a.total() == 1
    with pytest.raises(ValueError):
        a.record("", "electronic")
    with pytest.raises(ValueError):
        a.record("cpu", None)


def test_closed_vocab_recovers_04_strict_recorder():
    a = Audit(gradient_vocab={"cpu", "optical"},
              write_mechanism_vocab={"electronic", "physical-medium"})
    a.record("optical", "physical-medium")          # allowed
    with pytest.raises(ValueError):
        a.record("gpu", "physical-medium")          # bad gradient source
    with pytest.raises(ValueError):
        a.record("optical", "magic")                # bad write mechanism


# --- legacy one-axis Auditor (01 API, adapter over Audit) ----------------------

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


def test_legacy_labels_project_onto_two_axis_grid():
    """The adapter is genuinely backed by the two-axis Audit (the generalization is real)."""
    a = Auditor()
    a.record(PHYSICS_LOCAL, 2)
    # The underlying recorder holds the projected two-axis provenance.
    assert a._audit.is_physical()
    assert a._audit.breakdown() == {(PHYSICAL, PHYSICAL): 2}
