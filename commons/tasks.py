"""Task / verdict harness — friendly tasks every substrate can be scored on.

Two tasks, both representable by a passive positive-weight linear network:

  * allostery  — designate source node(s) and *distant* target node(s); train so a
                 source drive produces a specified target response (Stern/Dillavou
                 canonical task).
  * regression — learn a representable linear input -> output map over a dataset.

Plus the error metric (normalized MSE / relative error) and the pre-registered
verdict logic shared across the portfolio.

Status: SCAFFOLD stub — implement after the spec (brainstorming -> writing-plans).
Metric idioms ported from self-assembly/stage1_network.py.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Task:
    """A dataset + the I/O node assignment + an error metric."""

    name: str
    inputs: object
    targets: object


def allostery_task(network, *, ratio, amplitudes) -> Task:
    """Source-drive -> distant-target-response at a desired ratio, over amplitudes."""
    raise NotImplementedError("scaffold: implement after spec")


def regression_task(n_samples, *, in_dim, seed=0) -> Task:
    """Linear ground-truth map (friendly = representable by a linear substrate)."""
    raise NotImplementedError("scaffold: implement after spec")


def task_error(network, task) -> float:
    """Normalized MSE (relative error for allostery) between output and target."""
    raise NotImplementedError("scaffold: implement after spec")


def verdict(local_error, baseline_error, alignment, *, tol, sign_thresh, rho_thresh) -> str:
    """Return 'PASS' | 'FORECLOSE' | 'AMBIGUOUS' from pre-registered thresholds."""
    raise NotImplementedError("scaffold: implement after spec")
