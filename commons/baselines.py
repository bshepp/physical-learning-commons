"""Offline baselines — the "CPU computes the update" control.

The honesty counterweight to coupled learning. Provides:

  * adjoint_gradient — exact ∂L/∂w through the linear Kirchhoff solve via the
    adjoint method (resistor networks are reciprocal, so the adjoint reuses the
    forward factorization). The "true gradient" reference.
  * finite_difference_gradient — a slow cross-check that the adjoint is correct.
  * offline_train — gradient descent on the adjoint gradient to convergence: the
    best achievable task error (the representability + learnability ceiling).
    Tagged `offline-gradient` by the audit hook — allowed ONLY as the baseline.
  * gradient_alignment — sign-match fraction and Pearson ρ / cosine between the
    local coupled-learning update and −∂L/∂w (expect -> 1.0 as β -> 0).

Status: SCAFFOLD stub — implement after the spec (brainstorming -> writing-plans).
"""
from __future__ import annotations


def adjoint_gradient(network, task):
    """Exact ∂L/∂w via the adjoint method through the linear solve."""
    raise NotImplementedError("scaffold: implement after spec")


def finite_difference_gradient(network, task, *, eps=1e-6):
    """Slow finite-difference ∂L/∂w — the test-time check on the adjoint."""
    raise NotImplementedError("scaffold: implement after spec")


def offline_train(network, task, *, epochs, lr, audit=None):
    """Gradient descent on the adjoint gradient → baseline task error."""
    raise NotImplementedError("scaffold: implement after spec")


def gradient_alignment(local_update, true_gradient) -> dict:
    """Sign-match fraction + Pearson ρ / cosine between Δw_local and −∂L/∂w."""
    raise NotImplementedError("scaffold: implement after spec")
