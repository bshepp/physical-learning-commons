"""Tests for `baselines` — implement alongside the module (TDD).

Keystone checks (from the design):
  - adjoint_gradient == finite_difference_gradient on a tiny network.
  - offline_train converges on a representable task (reaches the ceiling).
  - gradient_alignment reports sign-match and ρ correctly on known vectors.
"""
import pytest

pytest.skip(
    "scaffold: implement after spec (brainstorming -> writing-plans)",
    allow_module_level=True,
)
