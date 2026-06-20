"""Tests for `network` — topology, weights, and clamp spec.

Keystone checks:
  - lattice_network: correct node count, valid edges, weights initialized > 0.
  - n_in / n_out > rows guard raises ValueError.
  - make_clamp maps supplied nodes to values; unlisted nodes float.
"""
import numpy as np
import pytest

from constitutive import resistor_law
from network import lattice_network, make_clamp, Network


def test_lattice_has_expected_nodes_and_weights():
    net = lattice_network(3, 3, resistor_law(), n_in=1, n_out=1)
    assert net.n_nodes == 9
    assert net.weights.shape[0] == net.edges.shape[0]
    assert np.all(net.weights > 0)


def test_lattice_rejects_too_many_io():
    """Guard ported from 01's grid_network: n_in/n_out must not exceed rows."""
    with pytest.raises(ValueError):
        lattice_network(3, 3, resistor_law(), n_in=5, n_out=5)


def test_make_clamp_maps_nodes_to_values():
    net = lattice_network(3, 3, resistor_law())
    clamp = make_clamp(net, {0: 1.0, 8: 0.0})
    assert clamp[0] == 1.0 and clamp[8] == 0.0


def test_lattice_topology():
    """3x3 grid: 12 edges (3*2 horizontal + 2*3 vertical), distinct I/O nodes."""
    net = lattice_network(3, 3, resistor_law(), n_in=2, n_out=1)
    assert net.n_nodes == 9
    assert net.edges.shape == (12, 2)
    assert len(net.inputs) == 2 and len(net.outputs) == 1
    # I/O should be distinct
    all_io = list(net.inputs) + list(net.outputs)
    assert len(set(all_io)) == len(all_io)


def test_lattice_rejects_too_many_io_individual():
    """Guard applies to n_in and n_out individually."""
    with pytest.raises(ValueError):
        lattice_network(2, 2, resistor_law(), n_in=3, n_out=1)
    with pytest.raises(ValueError):
        lattice_network(2, 2, resistor_law(), n_in=1, n_out=3)


def test_explicit_io_bypasses_n_in_guard():
    """Explicit inputs/outputs override n_in/n_out and must NOT trip the guard."""
    # n_in/n_out exceed rows, but explicit lists are supplied -> no raise.
    net = lattice_network(
        2, 2, resistor_law(), inputs=[0, 1], outputs=[2, 3], n_in=9, n_out=9
    )
    assert list(net.inputs) == [0, 1]
    assert list(net.outputs) == [2, 3]
