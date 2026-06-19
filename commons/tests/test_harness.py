"""Tests for `harness` — implement alongside the module (TDD).

Keystone checks (from the design):
  - end-to-end smoke on a tiny config -> verdict + JSON.
  - headline coupled-learning run is 100% physics-local (audit gate).
  - run() returns the expected results keys (errors, alignment-vs-β, verdict).
"""
import pytest

pytest.skip(
    "scaffold: implement after spec (brainstorming -> writing-plans)",
    allow_module_level=True,
)
