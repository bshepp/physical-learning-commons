"""Tests for `coupled_learning` — THE KEYSTONE (carries the whole thesis).

Keystone checks (from the design):
  - Δw_local -> −adjoint_gradient as β -> 0 (sign-match -> 1, Pearson ρ -> 1).
  - free_phase / nudged_phase relax correctly; nudge moves outputs by ~β.
  - one local_update step reduces the loss on a representable task.
  - local_update reads only edge-local two-phase observables (no global signal).
"""
import pytest

pytest.skip(
    "scaffold: implement after spec (brainstorming -> writing-plans)",
    allow_module_level=True,
)
