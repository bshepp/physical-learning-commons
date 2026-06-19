"""Tests for `audit` — implement alongside the module (TDD).

Keystone checks (from the design):
  - provenance tagging counts physics-local vs offline-gradient correctly.
  - assert_all_physics_local passes a pure run, raises on a mixed run.
  - breakdown() matches what was recorded.
"""
import pytest

pytest.skip(
    "scaffold: implement after spec (brainstorming -> writing-plans)",
    allow_module_level=True,
)
