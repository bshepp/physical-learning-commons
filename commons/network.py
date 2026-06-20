"""Substrate description: nodes, edges, weights, and clamp/boundary spec.

A `Network` is the topology plus the per-edge weights and a chosen constitutive
law. It carries *no* learning logic — it is the thing the solver relaxes and the
learning rule updates. Builders create small random / lattice nets with
designated input and output nodes for the task harness.

Substrate-agnostic: the same `Network` drives a resistor, a flow pipe-mesh, or a
spring lattice — only the attached `constitutive.ConstitutiveLaw` differs.

Key difference from 01-coupled-learning-networks/network.py:
  01's Network does NOT store weights — they are threaded separately as a `g`
  array. Here, `Network.weights` holds the (E,) per-edge weight array so
  downstream solver and learning modules read/mutate `network.weights` directly.

Port source: 01-coupled-learning-networks/network.py (Network, grid_network).
Promoted: 2026-06-20.
"""
from __future__ import annotations

import numpy as np
from dataclasses import dataclass, field
from typing import Optional, Sequence


@dataclass
class Network:
    """Topology + weights + law. Edges are (i, j) index pairs into the node set.

    Attributes:
        n_nodes : int — number of nodes in the graph.
        edges   : (E, 2) int array of node-index pairs (each row is one edge).
        weights : (E,) float array; w > 0 for passive substrates.
        law     : constitutive.ConstitutiveLaw attached to all edges.
        inputs  : list of input/drive node indices.
        outputs : list of output/read node indices.
    """

    n_nodes: int
    edges: object        # (E, 2) int ndarray
    weights: object      # (E,) float ndarray, w > 0
    law: object          # constitutive.ConstitutiveLaw
    inputs: Sequence[int]
    outputs: Sequence[int]


def lattice_network(
    rows: int,
    cols: int,
    law,
    *,
    inputs: Optional[Sequence[int]] = None,
    outputs: Optional[Sequence[int]] = None,
    n_in: int = 1,
    n_out: int = 1,
) -> Network:
    """Build a 2-D grid network (the canonical allostery / coupled-learning substrate).

    Port of 01-coupled-learning-networks/network.py::grid_network, with two
    changes:
      1. Returns a `Network` that stores `weights` (initialized to 1.0) rather
         than threading a separate `g` array.
      2. Default I/O selection uses `n_in` / `n_out` column-based placement
         identical to 01's grid_network convention; explicit `inputs` / `outputs`
         override that.

    Layout:
      - Inputs  = top n_in nodes of the LEFT  column (indices 0, cols, 2*cols, …).
      - Outputs = bottom n_out nodes of the RIGHT column.
      - Weights initialized to 1.0 (all edges equally conductive / stiff).

    Guard (ported from 01): n_in and n_out must not exceed rows.

    Args:
        rows, cols : grid dimensions.
        law        : constitutive.ConstitutiveLaw to attach.
        inputs     : explicit list of input node indices (overrides n_in).
        outputs    : explicit list of output node indices (overrides n_out).
        n_in       : number of input nodes if `inputs` is None.
        n_out      : number of output nodes if `outputs` is None.

    Returns:
        Network with .weights initialized to 1.0.
    """
    def idx(r, c):
        return r * cols + c

    edge_list = []
    for r in range(rows):
        for c in range(cols):
            if c + 1 < cols:
                edge_list.append((idx(r, c), idx(r, c + 1)))
            if r + 1 < rows:
                edge_list.append((idx(r, c), idx(r + 1, c)))

    edges = np.array(edge_list, dtype=int)          # (E, 2)
    weights = np.ones(len(edge_list), dtype=float)  # (E,), all 1.0

    # The n_in/n_out guard applies only to the auto-generated default I/O
    # (one node per row). Explicit inputs/outputs override n_in/n_out and are
    # the caller's responsibility, so they bypass this check.
    if inputs is None:
        if n_in > rows:
            raise ValueError(f"n_in={n_in} must not exceed rows={rows}")
        inputs = [idx(r, 0) for r in range(n_in)]
    if outputs is None:
        if n_out > rows:
            raise ValueError(f"n_out={n_out} must not exceed rows={rows}")
        outputs = [idx(rows - 1 - j, cols - 1) for j in range(n_out)]

    return Network(
        n_nodes=rows * cols,
        edges=edges,
        weights=weights,
        law=law,
        inputs=list(inputs),
        outputs=list(outputs),
    )


def random_network(
    n_nodes: int,
    n_edges: int,
    law,
    *,
    inputs: Sequence[int],
    outputs: Sequence[int],
    seed: int = 0,
) -> Network:
    """Build a connected random network with designated I/O nodes.

    Constructs a random spanning tree (guaranteeing connectivity) and then adds
    random edges until n_edges is reached. Weights are initialized to 1.0.

    Args:
        n_nodes : total node count.
        n_edges : target edge count (must be >= n_nodes - 1 for connectivity).
        law     : constitutive.ConstitutiveLaw to attach.
        inputs  : input node indices (keyword-only).
        outputs : output node indices (keyword-only).
        seed    : RNG seed for reproducibility.

    Returns:
        Network with .weights initialized to 1.0.
    """
    rng = np.random.default_rng(seed)

    if n_edges < n_nodes - 1:
        raise ValueError(
            f"n_edges={n_edges} < n_nodes-1={n_nodes - 1}: cannot form a connected graph"
        )

    # Build a random spanning tree via random Prüfer sequence approach:
    # simpler: shuffle nodes and link sequentially to guarantee connectivity.
    perm = rng.permutation(n_nodes)
    edge_set = set()
    for i in range(n_nodes - 1):
        a, b = int(perm[i]), int(perm[i + 1])
        if a > b:
            a, b = b, a
        edge_set.add((a, b))

    # Fill to n_edges with additional random edges (no self-loops, no duplicates)
    max_possible = n_nodes * (n_nodes - 1) // 2
    target = min(n_edges, max_possible)
    attempts = 0
    while len(edge_set) < target:
        a, b = sorted(rng.choice(n_nodes, size=2, replace=False))
        edge_set.add((int(a), int(b)))
        attempts += 1
        if attempts > target * 100:
            break  # can't add more unique edges

    edges = np.array(sorted(edge_set), dtype=int)   # (E, 2)
    weights = np.ones(len(edges), dtype=float)       # (E,)

    return Network(
        n_nodes=n_nodes,
        edges=edges,
        weights=weights,
        law=law,
        inputs=list(inputs),
        outputs=list(outputs),
    )


def make_clamp(network: Network, node_values: dict) -> dict:
    """Build the clamp / boundary spec the solver consumes.

    Maps node index -> fixed value (voltage / pressure / displacement).
    Nodes not listed in `node_values` are left free (floating).

    Args:
        network     : the Network being solved (used for validation only).
        node_values : {node_index: fixed_value, …} for all clamped nodes.

    Returns:
        A plain dict {node_index: fixed_value}; `solver.relax` interprets this
        as the Dirichlet boundary condition — listed nodes are pinned, rest float.
    """
    return dict(node_values)
