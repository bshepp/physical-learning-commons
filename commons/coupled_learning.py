"""The coupled-learning rule — the heart of the harness.

The one module that makes the thesis honest. Three steps per training example
(Stern, Hexner, Rocks, Liu, *PRX* 2021 form):

  1. free_phase   — clamp inputs, let outputs float; relax -> V^F, read V^F_out.
  2. nudged_phase — keep inputs clamped, nudge outputs a *small* step β toward the
                    target: V^N_out = V^F_out + β·(target − V^F_out); relax -> V^N.
  3. local_update — for every edge, from ONLY the state drop across that edge in
                    the two phases:

        Δw_ij = (η / β) · [ s_ij(free) − s_ij(nudged) ]

     where s_ij is the edge-local observable (e.g. power w·ΔV**2) from
     `constitutive.edge_state`. No global error signal touches a weight — this is
     the audit point made concrete.

Two correctness commitments (verified by tests, not asserted):
  * Sign is pinned by checking the update descends the adjoint gradient.
  * β-sweep: the local update equals the true gradient only as β -> 0
    (equilibrium-propagation limit; Scellier & Bengio 2017).

Substrate-agnostic: this code reads node state and edge observables through the
`network`/`constitutive` interface, so it is identical for every substrate.

Status: SCAFFOLD stub — implement after the spec (brainstorming -> writing-plans).
"""
from __future__ import annotations


def free_phase(network, inputs):
    """Clamp inputs, float outputs; relax. Returns (node_state, output_values)."""
    raise NotImplementedError("scaffold: implement after spec")


def nudged_phase(network, inputs, target, beta):
    """Clamp inputs, nudge outputs by β toward target; relax. Returns node_state."""
    raise NotImplementedError("scaffold: implement after spec")


def local_update(network, free_state, nudged_state, *, eta, beta, audit=None):
    """Per-edge contrastive update from edge-LOCAL two-phase observables only.

    If `audit` is given, every weight change is tagged `physics-local`.
    Returns Δw (caller clips w into the passive range).
    """
    raise NotImplementedError("scaffold: implement after spec")


def train(network, task, *, epochs, eta, beta, audit=None):
    """Full coupled-learning loop over a task; returns per-epoch task error."""
    raise NotImplementedError("scaffold: implement after spec")
