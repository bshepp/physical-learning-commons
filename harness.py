"""Generic driver — wire a substrate to a task, train, compare, emit a verdict.

This is the substrate-agnostic analog of a per-project `experiment_*.py`: pick a
constitutive law, build a network, choose a task, run the coupled-learning loop
under an audit, compare to the offline-gradient baseline, measure gradient
alignment across a β-sweep, and emit the pre-registered verdict as a printed
table + JSON.

Downstream projects (01/02/03) either call this with their own law/task or port
it and specialize. Running it on the resistor law reproduces the `01` headline.

House code pattern: `main()` prints a table and dumps JSON; functions return
numbers.

Status: SCAFFOLD stub — implement after the spec (brainstorming -> writing-plans).
"""
from __future__ import annotations


def run(*, law, task_factory, betas, epochs, eta, lr, tol, seed=0) -> dict:
    """Full experiment: train (physics-local) + baseline (offline) + alignment.

    Returns a results dict (errors, alignment-vs-β, audit breakdown, verdict).
    """
    raise NotImplementedError("scaffold: implement after spec")


def main() -> None:
    """Run a default config; print the verdict table; write <name>_results.json."""
    raise NotImplementedError("scaffold: implement after spec")


if __name__ == "__main__":
    main()
