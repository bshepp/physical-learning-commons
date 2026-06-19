"""Tests for `constitutive` — implement alongside the module (TDD).

Keystone checks (from the design):
  - resistor_law: g == w, dg == 0; current I == w·ΔV (vectorized).
  - poiseuille_law / linear_spring_law: correct linear form.
  - edge_state returns the edge-local observable (e.g. power w·ΔV**2) and nothing
    global — the locality guarantee the learning rule depends on.
"""
import pytest

pytest.skip(
    "scaffold: implement after spec (brainstorming -> writing-plans)",
    allow_module_level=True,
)
