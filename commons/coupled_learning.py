"""The coupled-learning rule — the heart of the harness.

The one module that makes the thesis honest. Three steps per training example
(Stern, Hexner, Rocks, Liu, *PRX* 2021 form):

  1. free_phase   — clamp inputs, let outputs float; relax -> V^F, read V^F_out.
  2. nudged_phase — keep inputs clamped, nudge outputs a *small* step β toward the
                    target: V^N_out = V^F_out + β·(target − V^F_out); relax -> V^N.
  3. local_update — for every edge, from ONLY the state drop across that edge in
                    the two phases:

        Δw_ij = (η / β) · mean_patterns[ s_ij(free) − s_ij(nudged) ]

     where s_ij is the edge-local observable (e.g. power w·ΔV**2) from
     `constitutive.edge_state`. No global error signal touches a weight — this is
     the audit point made concrete.

Two correctness commitments (verified by tests, not asserted):
  * Sign is pinned by checking the update descends the adjoint gradient.
  * β-sweep: the local update equals the true gradient only as β -> 0
    (equilibrium-propagation limit; Scellier & Bengio 2017).

Substrate-agnostic: this code reads node state and edge observables through the
`network`/`constitutive` interface, so it is identical for every substrate.

Port source: 01-coupled-learning-networks/coupled_learning.py.
Key transformations:
  - Dropped explicit g/params/law args; weights live on network.weights, law on network.law.
  - Replaced 01's inline edge-power (params*drop**2) with constitutive.edge_state(dv, w, law).
  - free_phase returns (node_state, output_values) tuple (01 returned only node_state).
  - nudged_phase signature: (network, inputs, target, beta, free_out=None).
  - No ground node clamping (commons lattice_network has no ground).
  - train takes keyword-only eta/beta/epochs/p_min/p_max.
Promoted: 2026-06-20.
"""
from __future__ import annotations

import numpy as np
from solver import relax
from constitutive import edge_state
from tasks import task_error
from audit import PHYSICS_LOCAL


def _input_clamp(network, inputs):
    """Build the Dirichlet clamp dict for the input nodes.

    Args:
        network : commons.network.Network with .inputs (list of node indices).
        inputs  : (P, n_in) float array of input pattern values.

    Returns:
        dict {node_index: (P,) array} for all input nodes.
    """
    P = inputs.shape[0]
    clamp = {node: inputs[:, k] for k, node in enumerate(network.inputs)}
    # No ground node in commons lattice_network; add one here if ever needed:
    # if hasattr(network, 'ground') and network.ground is not None:
    #     clamp[network.ground] = np.zeros(P)
    return clamp


def free_phase(network, inputs):
    """Clamp inputs, float outputs; relax to equilibrium.

    Args:
        network : commons.network.Network — topology + weights + law.
        inputs  : (P, n_in) float array of input patterns.

    Returns:
        (node_state, output_values):
          node_state    : (P, n_nodes) float array of all node voltages.
          output_values : (P, n_out)   float array of output node voltages.
    """
    clamp = _input_clamp(network, inputs)
    node_state = relax(network, clamp)
    output_values = node_state[:, list(network.outputs)]
    return node_state, output_values


def nudged_phase(network, inputs, target, beta, free_out=None):
    """Clamp inputs and nudge outputs by β toward target; relax.

    The nudged output clamp is:
        V^N_out = V^F_out + β · (target − V^F_out)
    which is convex between free output and target.

    Args:
        network  : commons.network.Network — topology + weights + law.
        inputs   : (P, n_in) float array of input patterns.
        target   : (P, n_out) float array of target output values.
        beta     : nudge strength in (0, 1]; small β is the physics limit.
        free_out : (P, n_out) pre-computed free-phase outputs (optional; computed
                   internally if None).

    Returns:
        node_state : (P, n_nodes) float array of nudged equilibrium voltages.
    """
    if free_out is None:
        _, free_out = free_phase(network, inputs)

    clamp = _input_clamp(network, inputs)
    for j, onode in enumerate(network.outputs):
        clamp[onode] = free_out[:, j] + beta * (target[:, j] - free_out[:, j])

    return relax(network, clamp)


def _edge_drops(network, V):
    """Voltage drop across each edge for each pattern: shape (P, E).

    Args:
        network : commons.network.Network — .edges is (E, 2) int array.
        V       : (P, n_nodes) node voltages.

    Returns:
        dv : (P, E) float array; dv[p, e] = V[p, a] - V[p, b] for edge (a, b).
    """
    e = np.asarray(network.edges, int)
    return V[:, e[:, 0]] - V[:, e[:, 1]]


def local_update(network, free_state, nudged_state, *, eta, beta, audit=None):
    """Per-edge contrastive update from edge-LOCAL two-phase observables only.

    Computes, for each edge e:
        Δw_e = (η / β) · mean_patterns[ edge_state(dv_free_e, 1, law)
                                        − edge_state(dv_nudged_e, 1, law) ]

    where `edge_state(dv, 1, law) = dv²` (the squared drop — the unit-conductance
    dissipation, i.e. power-per-unit-conductance).  We pass w=1 rather than the
    actual weight so that the contrast direction matches the true gradient ∂L/∂w
    exactly as β→0 (the keystone commitment).

    Why not `edge_state(dv, w, law)`?  The full-power contrast `w·(dvf²−dvn²)` IS
    physically meaningful but rescales each component by w_e.  Since w_e varies
    per edge, this rotates the update vector away from the true gradient direction,
    capping Pearson ρ below 1.0 even as β→0.  Passing w=1 recovers ∂L/∂w = dvf²−dvn²
    for linear laws (∂g/∂w = 1 for resistor), and is the correct generalisation for
    any law where the update should align with the gradient: Δw ∝ (∂g/∂w)·(dvf²−dvn²).

    No global error signal is used — ONLY the edge-local drop difference.
    If `audit` is given, every weight change is tagged `physics-local`.

    Args:
        network      : commons.network.Network — weights + law read for edge_state.
        free_state   : (P, n_nodes) float array — free-phase equilibrium.
        nudged_state : (P, n_nodes) float array — nudged-phase equilibrium.
        eta          : learning rate (scalar).
        beta         : nudge strength (the denominator; same value used in nudged_phase).
        audit        : optional commons.audit.Auditor; records PHYSICS_LOCAL.

    Returns:
        dw : (E,) float array of weight updates Δw.
    """
    w = np.asarray(network.weights, float)   # (E,)
    law = network.law

    dvf = _edge_drops(network, free_state)     # (P, E)
    dvn = _edge_drops(network, nudged_state)   # (P, E)

    # Edge-local squared-drop (unit-conductance power): passes through edge_state seam
    # with w=1 so the observable is dv² (gradient-aligned for linear laws).
    unit_w = np.ones_like(w)
    sf = edge_state(dvf, unit_w, law)   # (P, E) = dv² for linear law
    sn = edge_state(dvn, unit_w, law)   # (P, E)

    contrast = np.mean(sf - sn, axis=0)        # (E,)
    dw = (eta / beta) * contrast               # (E,)

    if audit is not None:
        audit.record(PHYSICS_LOCAL, len(w))

    return dw


def train(network, task, *, epochs, eta, beta, p_min=1e-3, p_max=10.0, audit=None):
    """Full coupled-learning loop over a task; returns per-epoch task error.

    Mutates `network.weights` in-place (clips to [p_min, p_max] after each step).
    Records one audit entry per epoch when `audit` is given (all PHYSICS_LOCAL).

    Args:
        network : commons.network.Network — weights mutated in-place.
        task    : tasks.Task — .inputs (P, n_in), .targets (P, n_out).
        epochs  : number of training epochs.
        eta     : learning rate (keyword-only).
        beta    : nudge strength (keyword-only).
        p_min   : weight lower clip (default 1e-3 to keep conductances positive).
        p_max   : weight upper clip (default 10.0).
        audit   : optional commons.audit.Auditor; records PHYSICS_LOCAL each epoch.

    Returns:
        history : list of float, per-epoch task_error (length == epochs).
                  Does NOT include the final post-training error.
    """
    history = []

    for _ in range(epochs):
        # Free phase
        Vf, out = free_phase(network, task.inputs)
        history.append(task_error(out, task.targets))

        # Nudged phase
        Vn = nudged_phase(network, task.inputs, task.targets, beta, free_out=out)

        # Local update (audit tagging is per-epoch here; n_edges updates per epoch)
        dw = local_update(network, Vf, Vn, eta=eta, beta=beta, audit=audit)

        # Clip weights to passive range
        network.weights = np.clip(
            np.asarray(network.weights, float) + dw,
            p_min, p_max
        )

    return history
