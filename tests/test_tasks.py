"""Tests for `tasks` — implement alongside the module (TDD).

Keystone checks (from the design):
  - allostery + regression datasets well-formed; error metrics correct.
  - untrained-network null sanity (error is high before training).
  - verdict returns PASS / FORECLOSE / AMBIGUOUS at the pre-registered thresholds.
"""
import pytest

pytest.skip(
    "scaffold: implement after spec (brainstorming -> writing-plans)",
    allow_module_level=True,
)
