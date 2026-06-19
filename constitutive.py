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

Status: SCAFFOLD stub — implement after the spec (brainstorming -> writing-plans).
Port reference: self-assembly/stage2_solver.py (constitutive handling).
"""
from __future__ import annotations

from typing import Callable, Protocol


class ConstitutiveLaw(Protocol):
    """The contract every substrate law satisfies (duck-typed, edge-local)."""

    def conductance(self, dv, w):
        """Effective conductance g(ΔV; w) such that current I = g·ΔV. Vectorized."""
        ...

    def dconductance(self, dv, w):
        """∂g/∂(ΔV) for the Newton step. Zero for linear laws. Vectorized."""
        ...


def resistor_law() -> ConstitutiveLaw:
    """Ohmic resistor: I = w·ΔV, so g = w, dg = 0 (linear)."""
    raise NotImplementedError("scaffold: implement after spec")


def poiseuille_law() -> ConstitutiveLaw:
    """Hagen–Poiseuille laminar pipe: linear in ΔP, w ∝ radius**4 / length."""
    raise NotImplementedError("scaffold: implement after spec")


def linear_spring_law() -> ConstitutiveLaw:
    """Hookean spring: F = w·Δx (the mechanical analog; scalar/linear)."""
    raise NotImplementedError("scaffold: implement after spec")


def edge_state(dv, w, law: ConstitutiveLaw):
    """The edge-LOCAL learning quantity (e.g. dissipated power w·ΔV**2).

    This is the only thing `coupled_learning.local_update` is permitted to read
    per edge — the physical observable available at the element itself.
    """
    raise NotImplementedError("scaffold: implement after spec")
