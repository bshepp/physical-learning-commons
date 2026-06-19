"""Substrate description: nodes, edges, weights, and clamp/boundary spec.

A `Network` is the topology plus the per-edge weights and a chosen constitutive
law. It carries *no* learning logic — it is the thing the solver relaxes and the
learning rule updates. Builders create small random / lattice nets with
designated input and output nodes for the task harness.

Substrate-agnostic: the same `Network` drives a resistor, a flow pipe-mesh, or a
spring lattice — only the attached `constitutive.ConstitutiveLaw` differs.

Status: SCAFFOLD stub — implement after the spec (brainstorming -> writing-plans).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


@dataclass
class Network:
    """Topology + weights + law. Edges are (i, j) index pairs into the node set.

    Attributes (intended):
        n_nodes : int
        edges   : (E, 2) int array of node-index pairs
        weights : (E,) float array, w > 0 for passive substrates
        law     : constitutive.ConstitutiveLaw
        inputs  : indices of input/drive nodes
        outputs : indices of output/read nodes
    """

    n_nodes: int
    edges: object
    weights: object
    law: object
    inputs: Sequence[int]
    outputs: Sequence[int]


def random_network(n_nodes, n_edges, law, *, inputs, outputs, seed=0) -> Network:
    """Build a connected random network with designated I/O nodes."""
    raise NotImplementedError("scaffold: implement after spec")


def lattice_network(rows, cols, law, *, inputs, outputs) -> Network:
    """Build a 2-D grid network (the canonical allostery substrate)."""
    raise NotImplementedError("scaffold: implement after spec")


def make_clamp(network: Network, node_values: dict):
    """Build the clamp/boundary spec the solver consumes.

    Maps node index -> fixed value (voltage / pressure / position); unlisted
    nodes float. Returned in whatever shape `solver.relax` expects.
    """
    raise NotImplementedError("scaffold: implement after spec")
