"""Tests for `solver` — implement alongside the module (TDD).

Keystone checks (from the design):
  - relax matches a hand-solved small network (e.g. equal-series divider midpoint).
  - linear law -> single solve (Newton converges in one step).
  - batched patterns solved in one factorization.
  - all-clamped returns the clamps; Laplacian is symmetric.
"""
import pytest

pytest.skip(
    "scaffold: implement after spec (brainstorming -> writing-plans)",
    allow_module_level=True,
)
