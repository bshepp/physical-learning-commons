"""Task / verdict harness — friendly tasks every substrate can be scored on.

Two tasks, both representable by a passive positive-weight linear network:

  * allostery  — designate source node(s) and *distant* target node(s); train so a
                 source drive produces a specified target response (Stern/Dillavou
                 canonical task).
  * regression — learn a representable linear input -> output map over a dataset.

Plus the error metric (normalized MSE / relative error) and the pre-registered
verdict logic shared across the portfolio.

Also includes Experiment B (elastic) task: parity3_mech_task, two_sided_separation,
and verdict_b.  parity3_mech_task builds a triangulated spring lattice; it imports
spring_network lazily (at call time) to keep tasks.py free of a hard module-level
dependency on the elastic substrate.

Port source: 01-coupled-learning-networks/tasks.py (verbatim in behavior).
Promoted: 2026-06-20.
"""
from __future__ import annotations

import numpy as np
from dataclasses import dataclass
from network import lattice_network, Network
from constitutive import resistor_law


@dataclass
class Task:
    """A dataset + the I/O node assignment + an error metric."""

    name: str
    net: Network
    inputs: np.ndarray    # (P, n_in)
    targets: np.ndarray   # (P, n_out)


def task_error(outputs, targets) -> float:
    # Canonical signature (outputs, targets) — confirmed 2026-06-21 (the stub's (network, task)
    # form was superseded; 01's is the accepted commons API).
    """Normalized MSE: mean((out - tgt)^2) / (mean(tgt^2) + eps)."""
    outputs = np.asarray(outputs, float)
    targets = np.asarray(targets, float)
    return float(np.mean((outputs - targets) ** 2) / (np.mean(targets ** 2) + 1e-12))


def regression_task(rows=3, cols=3, n_in=2, n_out=1, n_samples=8,
                    weights=(0.4, 0.3), seed=0) -> Task:
    """Map input-node voltages to an output voltage via a positive linear map whose
    weights sum to < 1 (so targets stay inside the achievable range)."""
    net = lattice_network(rows, cols, resistor_law(), n_in=n_in, n_out=n_out)
    rng = np.random.default_rng(seed)
    X = rng.uniform(0.2, 1.0, size=(n_samples, n_in))
    w = np.asarray(weights, float)[:n_in]
    Y = (X @ w).reshape(-1, n_out)
    return Task("regression", net, X, Y)


def allostery_task(rows=3, cols=3, ratio=0.5, n_samples=6, seed=1) -> Task:
    """Train so a single source drive produces target = ratio * source at a distant node."""
    net = lattice_network(rows, cols, resistor_law(), n_in=1, n_out=1)
    rng = np.random.default_rng(seed)
    V_src = rng.uniform(0.3, 1.0, size=(n_samples, 1))
    Y = ratio * V_src
    return Task("allostery", net, V_src, Y)


def verdict(local_error, baseline_error, sign_match, rho,
            tol=0.15, sm_thresh=0.95, rho_thresh=0.9) -> dict:
    # Canonical signature (..., sign_match, rho) — confirmed 2026-06-21 (the stub's `alignment`
    # form was superseded; 01's explicit pair is the accepted commons API).
    """PASS: local rule reaches the offline baseline AND its update aligns with the true
    gradient. FORECLOSE: local rule cannot reach the baseline. AMBIGUOUS: otherwise.

    Caution (2026-12-30, from 01's Experiment C): the verdict is only as good as `baseline_error`.
    "Matched-budget descent at lr = eta" is a matched step only when the local update and the
    gradient are the same size; the ratio at init has measured 1.7-2.0 (01's resistor net), 0.66
    (its elastic lattice) and 0.06 (its snap device at small deformation). Hand this a ratio-matched or converged baseline, and report the ratio
    (synthesis/lessons-ledger.md#a-matched-control-must-match-the-step)."""
    learns = local_error <= baseline_error * (1.0 + tol)
    aligned = (sign_match >= sm_thresh) and (rho >= rho_thresh)
    if learns and aligned:
        status = "PASS"
    elif not learns:
        status = "FORECLOSE"
    else:
        status = "AMBIGUOUS"
    return {"status": status, "local_error": float(local_error),
            "baseline_error": float(baseline_error), "sign_match": float(sign_match),
            "rho": float(rho)}


# --- Experiment B: mechanical parity-3 ---------------------------------------
# spring_network is imported lazily (at call time) to keep tasks.py free of a hard
# module-level dependency on the elastic substrate.

def parity3_mech_task(rows=4, cols=4, d=0.3, seed=0):
    """Triangulated lattice; 3 input nodes on the bottom row (driven in y by +/-d), output node
    top-right (read y-displacement), bottom-left corner pinned fully + one more DOF to remove
    rigid-body motion. Targets span the achievable readout range for the nudge."""
    from spring_network import SpringNetwork, triangulated_lattice, default_rest_lengths, dof
    x0, edges = triangulated_lattice(rows, cols)
    in_nodes = [0 * cols + 0, 0 * cols + (cols // 2), 0 * cols + (cols - 1)]  # bottom row
    out_node = (rows - 1) * cols + (cols - 1)                                  # top-right
    pin_node = 0 * cols + 1                                                    # a bottom node not an input
    input_dofs = [dof(nd, 1) for nd in in_nodes]                               # drive in y
    pinned_dofs = [dof(pin_node, 0), dof(pin_node, 1), dof(in_nodes[0], 0)]   # 2 + 1 DOFs
    net = SpringNetwork(x0, edges, pinned_dofs=pinned_dofs, input_dofs=input_dofs,
                        output_dof=dof(out_node, 1))
    patterns = np.array([[1 - 2 * ((i >> b) & 1) for b in range(3)] for i in range(8)], float)
    labels = np.prod(patterns, axis=1)
    return {"net": net, "patterns": patterns, "labels": labels, "d": d,
            "target_pos": +0.5 * d, "target_neg": -0.5 * d}


def two_sided_separation(r, y) -> float:
    # Canonical: identical formula to self-assembly/stage1_network.separation
    # (max(min(+)-max(-), min(-)-max(+))) + an empty-class guard. Confirmed equivalent 2026-06-21 —
    # this IS the portfolio-canonical two-sided separation. (self-assembly's SNR verdict = verdict_b here.)
    """Separable in EITHER polarity: max(min(+)-max(-), min(-)-max(+)). >0 iff a threshold splits
    the classes; <=0 iff they overlap. (Ported idiom from self-assembly/stage1_network.py.)"""
    r = np.asarray(r, float)
    y = np.asarray(y)
    pos, neg = r[y > 0], r[y < 0]
    if pos.size == 0 or neg.size == 0:
        return float("-inf")   # only one class present: two-sided separation is undefined
    return float(max(np.min(pos) - np.max(neg), np.min(neg) - np.max(pos)))


def verdict_b(local_sep, baseline_sep, floor, jump_rate, sign_match, rho,
              k=3.0, jump_max=0.2, sm_min=0.9, rho_min=0.8) -> dict:
    """Five-way verdict, evaluated in order: multistability gate, then representability,
    learnability, PASS (SNR>=k and aligned and low jumps), else AMBIGUOUS."""
    snr = local_sep / floor if floor > 0 else float("inf")
    base_snr = baseline_sep / floor if floor > 0 else float("inf")
    out = {"local_sep": float(local_sep), "baseline_sep": float(baseline_sep),
           "snr": float(snr), "jump_rate": float(jump_rate),
           "sign_match": float(sign_match), "rho": float(rho)}
    if jump_rate > jump_max:
        out["status"] = "MULTISTABILITY-FORECLOSE"
    elif baseline_sep <= 0 or base_snr < 1.0:
        out["status"] = "FORECLOSE-REPRESENTABILITY"
    elif local_sep <= 0 or snr < 1.0:
        out["status"] = "FORECLOSE-LEARNABILITY"
    elif snr >= k and sign_match >= sm_min and rho >= rho_min:
        out["status"] = "PASS"
    else:
        out["status"] = "AMBIGUOUS"
    return out
