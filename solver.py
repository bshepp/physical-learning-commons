"""Equilibrium solver — the single `relax` seam.

`relax(network, clamp) -> node_state` drives the substrate to its steady state.
For a linear law (resistor / Poiseuille / linear spring) the Newton iteration
degenerates to one weighted-Laplacian solve; nonlinear laws iterate. The solve
is **batched** over task patterns so a whole dataset relaxes in one factorization.

This is the one seam where a substrate's solver plugs in. A future vector
nonlinear-spring solver (geometric stiffness Jacobian) replaces the body here
without changing the signature.

Origin: PORT of self-assembly/stage2_solver.py (batched Newton/Laplacian solve),
copied + adapted with attribution rather than imported across repos.

Status: SCAFFOLD stub — implement after the spec (brainstorming -> writing-plans).
"""
from __future__ import annotations


def assemble_laplacian(edges, node_state, conductance_fn):
    """Weighted graph Laplacian L(g) for the current node state. Vectorized."""
    raise NotImplementedError("scaffold: implement after spec")


def solve_batched(edges, node_state, floating, law, *, max_iter=60, tol=1e-11):
    """Batched Newton solve to equilibrium; returns relaxed node state.

    `floating` marks the free (unclamped) DOFs; clamped DOFs are held fixed.
    Linear laws converge in one step.
    """
    raise NotImplementedError("scaffold: implement after spec")


def relax(network, clamp, **kw):
    """Relax `network` under `clamp` to equilibrium → node_state. THE SEAM."""
    raise NotImplementedError("scaffold: implement after spec")
