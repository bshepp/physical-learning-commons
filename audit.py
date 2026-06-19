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

Status: SCAFFOLD stub — implement after the spec (brainstorming -> writing-plans).
"""
from __future__ import annotations

PHYSICS_LOCAL = "physics-local"
OFFLINE_GRADIENT = "offline-gradient"


class Auditor:
    """Records the provenance of every weight update in a run."""

    def __init__(self):
        raise NotImplementedError("scaffold: implement after spec")

    def record(self, source: str, n_updates: int = 1) -> None:
        """Tag `n_updates` weight changes with `source` (PHYSICS_LOCAL/OFFLINE_GRADIENT)."""
        raise NotImplementedError("scaffold: implement after spec")

    def breakdown(self) -> dict:
        """Return {source: count} for the run summary / JSON."""
        raise NotImplementedError("scaffold: implement after spec")

    def assert_all_physics_local(self) -> None:
        """Raise if any update was not physics-local (the headline-run gate)."""
        raise NotImplementedError("scaffold: implement after spec")
