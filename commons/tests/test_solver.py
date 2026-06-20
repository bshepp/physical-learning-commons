"""Tests for `solver` — implement alongside the module (TDD).

Keystone checks (from the design):
  - relax matches a hand-solved small network (e.g. equal-series divider midpoint).
  - linear law -> single solve (Newton converges in one step).
  - batched patterns solved in one factorization.
  - all-clamped returns the clamps; Laplacian is symmetric.
"""
import numpy as np
import pytest
from constitutive import resistor_law
from network import Network
from solver import assemble_laplacian, relax, solve_batched


# ---------------------------------------------------------------------------
# 1. Series voltage divider: hand-solved midpoint must be 0.5
# ---------------------------------------------------------------------------

def test_series_divider_midpoint():
    """3 nodes in series, equal weights, clamp ends 1.0 and 0.0 → midpoint 0.5."""
    net = Network(
        n_nodes=3,
        edges=np.array([[0, 1], [1, 2]]),
        weights=np.array([1.0, 1.0]),
        law=resistor_law(),
        inputs=[0],
        outputs=[2],
    )
    V = relax(net, {0: 1.0, 2: 0.0})
    # V shape is (P, n_nodes); P=1 for scalar clamps
    assert V.shape[1] == 3
    assert np.isclose(V[0, 1], 0.5), f"expected 0.5, got {V[0, 1]}"


# ---------------------------------------------------------------------------
# 2. All-clamped: no DOFs float, solver must return the clamped values
# ---------------------------------------------------------------------------

def test_all_clamped_returns_clamps():
    """When every node is clamped the result is exactly the clamped values."""
    net = Network(3, np.array([[0, 1], [1, 2]]), np.array([1.0, 1.0]),
                  resistor_law(), [0], [2])
    V = relax(net, {0: 1.0, 1: 0.3, 2: 0.0})
    assert np.isclose(V[0, 0], 1.0)
    assert np.isclose(V[0, 1], 0.3)
    assert np.isclose(V[0, 2], 0.0)


# ---------------------------------------------------------------------------
# 3. Symmetric Laplacian
# ---------------------------------------------------------------------------

def test_laplacian_is_symmetric():
    """assemble_laplacian must return a symmetric matrix (Kirchhoff = transpose).

    Uses a unit-weight conductance_fn (w=1.0 baked in, since the public API
    passes w=1.0 as a dummy and real weights are handled internally).
    Symmetry holds regardless of weights; the test confirms the assembly loop.
    """
    edges = np.array([[0, 1], [1, 2], [0, 2]])
    law = resistor_law()
    # Build a (1, 3) node_state (all zeros — only shape matters for linear law)
    node_state = np.zeros((1, 3))
    # conductance_fn receives (u, w=1.0 dummy from public API) → returns g = 1.0
    conductance_fn = lambda u, w: np.ones_like(u)
    L = assemble_laplacian(edges, node_state, conductance_fn)
    # L has shape (1, 3, 3)
    assert L.shape == (1, 3, 3)
    assert np.allclose(L[0], L[0].T), "Laplacian must be symmetric"


# ---------------------------------------------------------------------------
# 4. Linear law converges in ONE Newton step
# ---------------------------------------------------------------------------

def test_linear_law_single_solve():
    """For a linear resistor law Newton should converge immediately (residual < tol
    after the warm-start that is the exact linear solve).

    Checks the Kirchhoff residual at floating nodes using weight-aware conductances
    (law.conductance(dv, w) with the real edge weight w, not a unit dummy).
    """
    edges = np.array([[0, 1], [1, 2], [2, 3], [0, 3]])
    weights = np.array([1.0, 2.0, 1.0, 3.0])
    net = Network(
        n_nodes=4,
        edges=edges,
        weights=weights,
        law=resistor_law(),
        inputs=[0],
        outputs=[3],
    )
    # Clamp node 0 at 1.0 and node 3 at 0.0; nodes 1, 2 float
    V = relax(net, {0: 1.0, 3: 0.0})
    # Verify equilibrium: Kirchhoff residual at each floating node must be ~0.
    # Build the Laplacian with real weights so conductance_fn receives (u, w).
    law = net.law
    P, n = V.shape
    L = np.zeros((P, n, n))
    for i, (a, b) in enumerate(edges):
        a, b = int(a), int(b)
        w = float(weights[i])
        u = V[:, a] - V[:, b]
        g = law.conductance(u, w)
        L[:, a, a] += g; L[:, b, b] += g
        L[:, a, b] -= g; L[:, b, a] -= g
    residual = np.einsum("pij,pj->pi", L, V)   # (P, n)
    # Floating nodes 1 and 2: residual must be ~0
    assert np.allclose(residual[0, [1, 2]], 0.0, atol=1e-10), \
        f"Kirchhoff residual not zero: {residual[0, [1, 2]]}"


# ---------------------------------------------------------------------------
# 5. Batched patterns — multiple patterns in one call
# ---------------------------------------------------------------------------

def test_batched_patterns():
    """Two patterns solved simultaneously: each must satisfy its own divider."""
    net = Network(
        n_nodes=3,
        edges=np.array([[0, 1], [1, 2]]),
        weights=np.array([1.0, 1.0]),
        law=resistor_law(),
        inputs=[0],
        outputs=[2],
    )
    # Pattern 0: ends at 1.0 / 0.0 → midpoint 0.5
    # Pattern 1: ends at 2.0 / 0.0 → midpoint 1.0
    clamp = {0: np.array([1.0, 2.0]), 2: np.array([0.0, 0.0])}
    V = relax(net, clamp)
    assert V.shape == (2, 3)
    assert np.isclose(V[0, 1], 0.5), f"pattern 0 midpoint: {V[0, 1]}"
    assert np.isclose(V[1, 1], 1.0), f"pattern 1 midpoint: {V[1, 1]}"
