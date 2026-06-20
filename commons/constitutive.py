"""Pluggable per-edge constitutive laws — the substrate seam.

A constitutive law maps the state difference across an edge and that edge's
weight to a flow:

    I = f(ΔV; w)          electrical / hydraulic
    F = f(Δx; w)          mechanical (linear spring)

The harness is substrate-agnostic precisely because every law presents the same
interface. The equilibrium solver (`solver.relax`) needs, per edge:

  * `conductance(dv, w)`  — the effective conductance g = I / ΔV, so it can
    assemble a weighted Laplacian, and
  * `dconductance(dv, w)` — its derivative w.r.t. ΔV, for the Newton step.

Linear laws (resistor, Hagen–Poiseuille, linear spring) have ``dconductance == 0``
and the Newton solve degenerates to a single linear Laplacian solve.

This is the one module each downstream substrate project specializes:
  * 01 coupled-learning-networks : resistor (I = g·ΔV), Hagen–Poiseuille flow
  * 02 memristive-crossbar       : compact memristor I–V with an internal state
  * 03 energy-based-ising        : (different solver; shares the law/audit idiom)

Port source: 01-coupled-learning-networks/network.py (Law, RESISTOR, poiseuille_law).
Promoted: 2026-06-20.
"""
from __future__ import annotations

import numpy as np
from typing import Protocol


class ConstitutiveLaw(Protocol):
    """The contract every substrate law satisfies (duck-typed, edge-local)."""

    def conductance(self, dv, w):
        """Effective conductance g(ΔV; w) such that current I = g·ΔV. Vectorized."""
        ...

    def dconductance(self, dv, w):
        """∂g/∂(ΔV) for the Newton step. Zero for linear laws. Vectorized."""
        ...

    def dconductance_dweight(self, dv, w):
        """∂g/∂w, the conductance's sensitivity to the trainable weight. Vectorized."""
        ...


class _LinearLaw:
    """Shared implementation for all linear laws (g = C*w, dg/dΔV = 0).

    For resistor and linear-spring: C=1.0.
    For Poiseuille: C scales the effective weight.
    """

    def __init__(self, name: str, C: float = 1.0):
        self._name = name
        self._C = float(C)

    def conductance(self, dv, w):
        """g = C·w, broadcast to dv's shape."""
        dv = np.asarray(dv, float)
        w = np.asarray(w, float)
        return np.broadcast_to(self._C * w, dv.shape).copy()

    def dconductance(self, dv, w):
        """∂g/∂(ΔV) = 0 (linear law)."""
        dv = np.asarray(dv, float)
        return np.zeros_like(dv)

    def dconductance_dweight(self, dv, w):
        """∂g/∂w = C (constant for linear law g = C·w), broadcast to dv's shape."""
        dv = np.asarray(dv, float)
        return np.full(dv.shape, self._C)

    def __repr__(self):
        return f"_LinearLaw(name={self._name!r}, C={self._C})"


def resistor_law() -> ConstitutiveLaw:
    """Ohmic resistor: I = w·ΔV, so g = w, dg/dΔV = 0 (linear).

    Ported from 01-coupled-learning-networks/network.py::RESISTOR.
    """
    return _LinearLaw("resistor", C=1.0)


def poiseuille_law(C: float = 1.0) -> ConstitutiveLaw:
    """Hagen–Poiseuille laminar pipe: linear in ΔP, w ∝ radius**4 / length.

    In the commons harness the trainable weight w already encodes the hydraulic
    conductance (C·r⁴/L in SI); the law is therefore linear: g = C·w.

    C=1.0 is the default (unit conductance scale).  Pass C>1 to pre-scale all
    edge conductances by a constant factor.

    Ported from 01-coupled-learning-networks/network.py::poiseuille_law.
    Note: 01's poiseuille_law stored g = C·p**4 where p was a radius parameter;
    here w is already the conductance (the commons convention), so the law is
    linear in w and the exponent is absorbed into weight initialisation.
    """
    return _LinearLaw("poiseuille", C=float(C))


def linear_spring_law() -> ConstitutiveLaw:
    """Hookean spring: F = w·Δx (the mechanical analog; scalar/linear).

    Conductance analog: g = w (stiffness), dg/dΔx = 0.
    Ported from 01-coupled-learning-networks/spring_network.py convention.
    """
    return _LinearLaw("linear_spring", C=1.0)


def edge_state(dv, w, law: ConstitutiveLaw):
    """The edge-LOCAL observable: dissipated power w·ΔV².

    Returns w * dv**2 (vectorized). For the linear laws here, dissipated power is
    g·ΔV² = w·ΔV², so this is computed directly from (w, ΔV). The `law` argument is
    accepted for interface consistency and a future nonlinear `edge_state` (where
    the observable would route through `law`); it is not called for linear laws.

    Note: this is a genuine physical observable (power), NOT the learning signal.
    The learning-signal seam is `edge_energy_grad` below.
    """
    dv = np.asarray(dv, float)
    w = np.asarray(w, float)
    return w * dv ** 2


def edge_energy_grad(dv, w, law: ConstitutiveLaw):
    """The edge-LOCAL learning signal the coupled-learning weight update reads:
    the weight-gradient of the edge energy, (∂g/∂w)·dv².

    For the linear resistor (∂g/∂w=1) this is dv²; for poiseuille_law(C) it is
    C·dv². This — not the power edge_state — is what local_update is permitted
    to read per edge.

    Promoted by Task 13: fixes the latent correctness trap where the unit_w=1
    hack in coupled_learning gave dv² for resistor (correct, ∂g/∂w=1) but would
    silently give dv² instead of C·dv² for poiseuille_law(C) (wrong by C).
    """
    dv = np.asarray(dv, float)
    w = np.asarray(w, float)
    return law.dconductance_dweight(dv, w) * dv ** 2
