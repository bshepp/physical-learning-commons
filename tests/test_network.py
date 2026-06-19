"""Tests for `network` — implement alongside the module (TDD).

Keystone checks (from the design):
  - random_network / lattice_network: connected, valid edges, I/O nodes assigned.
  - weights initialized in the passive range (w > 0).
  - make_clamp fixes the right DOFs and floats the rest.
"""
import pytest

pytest.skip(
    "scaffold: implement after spec (brainstorming -> writing-plans)",
    allow_module_level=True,
)
