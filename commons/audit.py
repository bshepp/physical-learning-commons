# RECONCILE(00-agent): one-axis (gradient-source) recorder; the ledger's audit-is-two-axis lesson wants 04's (source x write-mechanism) recorder.

"""The audit hook — makes "who computes the update?" a logged, checkable fact.

A lightweight recorder each run holds. Every weight change is tagged at its
source:

  * physics-local    — from `coupled_learning.local_update` (edge-local two-phase
                       quantities only),
  * offline-gradient — from the adjoint/CPU baseline (allowed ONLY in the baseline
                       run).

The run's JSON summary reports the provenance breakdown. The headline
coupled-learning run MUST be 100% physics-local (asserted at run end); any mixed
run is flagged as a bug. The thesis claim becomes mechanically verifiable rather
than asserted in prose.

Status: implemented (Tier 2, provisional). Promoted from 01-coupled-learning-networks
(2026-06-20) as a one-axis (gradient-source) recorder; the planned upgrade to 04's
two-axis (source × write-mechanism) recorder is tracked by the RECONCILE note at the
top of this file.
"""
from __future__ import annotations

PHYSICS_LOCAL = "physics-local"
OFFLINE_GRADIENT = "offline-gradient"


class Auditor:
    """Records the provenance of every weight update in a run."""

    def __init__(self):
        self._counts = {}

    def record(self, source: str, n_updates: int = 1) -> None:
        """Tag `n_updates` weight changes with `source` (PHYSICS_LOCAL/OFFLINE_GRADIENT)."""
        self._counts[source] = self._counts.get(source, 0) + n_updates

    def breakdown(self) -> dict:
        """Return {source: count} for the run summary / JSON."""
        return dict(self._counts)

    def assert_all_physics_local(self) -> None:
        """Raise if any update was not physics-local (the headline-run gate)."""
        bad = {s: c for s, c in self._counts.items() if s != PHYSICS_LOCAL}
        if bad:
            raise AssertionError(f"non-physics-local updates: {bad}")
