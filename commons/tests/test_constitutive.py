"""Tests for `constitutive` — implement alongside the module (TDD).

Keystone checks (from the design):
  - resistor_law: g == w, dg == 0; current I == w·ΔV (vectorized).
  - poiseuille_law / linear_spring_law: correct linear form.
  - edge_state returns the edge-local observable (e.g. power w·ΔV**2) and nothing
    global — the locality guarantee the learning rule depends on.
  - dconductance_dweight returns ∂g/∂w for each law.
  - edge_energy_grad returns (∂g/∂w)·dv² — the learning-signal seam.
"""
import numpy as np
from constitutive import (
    resistor_law, poiseuille_law, linear_spring_law, edge_state,
    edge_energy_grad,
)


def test_resistor_is_linear():
    law = resistor_law()
    dv = np.array([2.0, -3.0]); w = np.array([0.5, 4.0])
    assert np.allclose(law.conductance(dv, w), w)          # g = w
    assert np.allclose(law.dconductance(dv, w), 0.0)       # linear


def test_poiseuille_scales_by_C():
    law = poiseuille_law(C=2.0)
    dv = np.array([1.0]); w = np.array([3.0])
    assert np.allclose(law.conductance(dv, w), 2.0 * 3.0)


def test_edge_state_is_dissipated_power():
    law = resistor_law()
    dv = np.array([2.0, -1.0]); w = np.array([0.5, 4.0])
    assert np.allclose(edge_state(dv, w, law), w * dv**2)  # [2.0, 4.0]


def test_resistor_conductance_broadcasts_to_dv_shape():
    """conductance must return an array shaped like dv, not a scalar."""
    law = resistor_law()
    dv = np.array([1.0, 2.0, 3.0])
    w = np.array([0.7, 0.7, 0.7])
    result = law.conductance(dv, w)
    assert result.shape == dv.shape
    assert np.allclose(result, w)


def test_poiseuille_default_C_is_1():
    """poiseuille_law() with no args acts as C=1 (conductance == w)."""
    law = poiseuille_law()
    dv = np.array([1.0, 2.0]); w = np.array([0.5, 1.5])
    assert np.allclose(law.conductance(dv, w), 1.0 * w)
    assert np.allclose(law.dconductance(dv, w), 0.0)


def test_linear_spring_law():
    """Linear spring: F = w·Δx, so conductance = w, dconductance = 0."""
    law = linear_spring_law()
    dv = np.array([0.1, -0.2]); w = np.array([10.0, 5.0])
    assert np.allclose(law.conductance(dv, w), w)
    assert np.allclose(law.dconductance(dv, w), 0.0)


def test_edge_state_values():
    """Spot-check: edge_state = w * dv**2 for a known resistor case."""
    law = resistor_law()
    dv = np.array([2.0, -1.0]); w = np.array([0.5, 4.0])
    expected = np.array([0.5 * 4.0, 4.0 * 1.0])  # [2.0, 4.0]
    assert np.allclose(edge_state(dv, w, law), expected)


# ---------------------------------------------------------------------------
# Task 13: dconductance_dweight and edge_energy_grad (learning-signal seam)
# ---------------------------------------------------------------------------

def test_dconductance_dweight_resistor():
    """Resistor: ∂g/∂w = 1.0 (C=1), broadcast to dv shape."""
    law = resistor_law()
    dv = np.array([2.0, -1.0]); w = np.array([0.5, 4.0])
    result = law.dconductance_dweight(dv, w)
    assert result.shape == dv.shape
    assert np.allclose(result, 1.0)


def test_dconductance_dweight_poiseuille():
    """Poiseuille(C=2): ∂g/∂w = C = 2.0, broadcast to dv shape."""
    law = poiseuille_law(C=2.0)
    dv = np.array([2.0, -1.0]); w = np.array([0.5, 4.0])
    result = law.dconductance_dweight(dv, w)
    assert result.shape == dv.shape
    assert np.allclose(result, 2.0)


def test_edge_energy_grad_resistor_equals_dv_squared():
    """Resistor: edge_energy_grad = dv² (independent of w, since ∂g/∂w=1)."""
    law = resistor_law()
    dv = np.array([2.0, -1.0]); w = np.array([0.5, 4.0])
    result = edge_energy_grad(dv, w, law)
    expected = dv ** 2  # [4.0, 1.0]
    assert np.allclose(result, expected)


def test_edge_energy_grad_poiseuille_trap():
    """Trap-closing test: poiseuille(C=2) → edge_energy_grad = 2.0 * dv².

    This proves non-unit ∂g/∂w is honored. The unit_w=1 hack would have
    given dv² (wrong by a factor of C=2). This test would have caught the bug.
    """
    law = poiseuille_law(C=2.0)
    dv = np.array([2.0, -1.0]); w = np.array([0.5, 4.0])
    result = edge_energy_grad(dv, w, law)
    expected = 2.0 * dv ** 2  # [8.0, 2.0]
    assert np.allclose(result, expected)
