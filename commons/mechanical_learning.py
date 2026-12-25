# mechanical_learning.py
"""The two-phase mechanical coupled-learning rule (the heart of Experiment B).

Free phase clamps the input DOFs; the nudged phase additionally clamps the output readout
DOF a small step toward the target and is warm-started from the free equilibrium. Each bond
updates its stiffness k and rest length l from the LOCAL extension contrast between the two
relaxed states. No global signal touches a weight.

Ported near-verbatim from 01-coupled-learning-networks/mechanical_learning.py.

Regression notes (do not revert):
  - nudged_phase_mech is WARM-STARTED from x_free with NO cold-restart fallback
    (01 commit 0a49333 removed a fallback that broke basin continuity).
  - train_mech per-pattern except RuntimeError counts instability into jump_rate
    (crash-tolerance); keep it narrow (RuntimeError only, not Exception).
  - Solver-seam correction (01 @ cf28568 / 64c0ec8 / e206ef0, 2026-11-06; promoted 2026-12-24):
    the free phase WARM-STARTS from each pattern's previous equilibrium, falls back to settle()
    when Newton fails, and rejects stationary points that are not minima. Only a failure of
    settle() too is counted as instability. Before this, cold-start Newton failures on
    pre-stressed lattices (unique, stable equilibria) were counted as buckling — that is what
    produced 01-B's June-2026 "multistability" jump rates. Rescues are counted separately
    ("rescues") and the stability margin is measured ("min_eig_history").
  - Consequence of the warm start: once the landscape is multi-welled, a trained trajectory's
    readouts depend on which basin the path selected (01-B3). Validate any positive separation
    by multi-start minimization (01's experiment_b3.validate) before calling it a property of
    the lattice.
  - weight clips: k in [1e-2, 1e2], l in [0.1, 5].
  - train_mech records PHYSICS_LOCAL into the audit (headline path only).
"""
import numpy as np
from spring_network import bond_extensions, m, dm
from mechanical_solver import relax_mech, basin_jump, settle
from tasks import two_sided_separation
from audit import PHYSICS_LOCAL


def _input_clamp(net, pattern, d):
    """Build the DOF-clamp dict: pin all pinned_dofs at rest, shift input_dofs by pattern*d."""
    clamp = {dd: net.x0.reshape(-1)[dd] for dd in net.pinned_dofs}
    for bit, dd in zip(pattern, net.input_dofs):
        node, dim = divmod(dd, 2)
        clamp[dd] = net.x0[node, dim] + float(bit) * d
    return clamp


def readout(net, x):
    """Displacement of the output DOF from rest."""
    node, dim = divmod(net.output_dof, 2)
    return float(x[node, dim] - net.x0[node, dim])


def free_phase_mech(net, k, l, pattern, d, x_init=None, robust=True):
    """Relax to equilibrium with inputs clamped (free phase).

    x_init defaults to the reference geometry x0; pass the previous equilibrium to warm-start
    (the lattice does not reset between epochs). robust=True: if Newton's line search fails from
    the start point, or Newton returns a stationary point that is not a minimum (measured
    min_eig < 0), fall back to settle() (LM-damped) and flag it in info["rescued"]. A failure of
    settle() too is a genuine instability and still raises RuntimeError. robust=False restores
    the bare raising Newton solve.
    """
    clamp = _input_clamp(net, pattern, d)
    x0 = net.x0 if x_init is None else x_init
    try:
        x, info = relax_mech(net, k, l, clamp, x_init=x0)
        info["rescued"] = False
        # Newton converges to ANY stationary point; a free phase must be a MINIMUM (measured)
        if robust and info.get("min_eig", 1.0) < 0:
            raise RuntimeError("stationary point is not a minimum")
        return x, info
    except RuntimeError:
        if not robust:
            raise
        x, info = settle(net, k, l, clamp, x_init=x0)
        info["rescued"] = True
        return x, info


def nudged_phase_mech(net, k, l, pattern, d, target, beta, x_free):
    """Relax to equilibrium with inputs AND output nudged beta-fraction toward target.

    WARM-STARTED from x_free (no cold-restart fallback — 01 regression 0a49333).
    Returns (x_nudged, info, r_free) where r_free is the free-phase readout.
    """
    r_free = readout(net, x_free)
    clamp = _input_clamp(net, pattern, d)
    node, dim = divmod(net.output_dof, 2)
    clamp[net.output_dof] = net.x0[node, dim] + (r_free + beta * (target - r_free))
    x, info = relax_mech(net, k, l, clamp, x_init=x_free)
    return x, info, r_free


def local_update_mech(net, k, l, x_free, x_nudged, beta, eta_k, eta_l, audit=None):
    """Compute the local weight updates from the two-phase extension contrast.

    dk  = (eta_k / beta) * (0.5 * m(ef) * ef^2 - 0.5 * m(en) * en^2)
    dl  = (eta_l / beta) * (dE/dl|free - dE/dl|nudged)

    where dE/dl = -k * (0.5 * m'(e) * e^2 + m(e) * e).

    Records PHYSICS_LOCAL into audit if provided (2 * |edges| updates per call: k and l).
    """
    ef = bond_extensions(net, x_free, l)
    en = bond_extensions(net, x_nudged, l)
    mf = m(ef, net.alpha, net.w)
    mn = m(en, net.alpha, net.w)
    dk = (eta_k / beta) * (0.5 * mf * ef ** 2 - 0.5 * mn * en ** 2)
    # dE/dl = -k*(0.5*m'(e)*e^2 + m(e)*e); contrast free - nudged
    dEdl_f = -k * (0.5 * dm(ef, net.alpha, net.w) * ef ** 2 + mf * ef)
    dEdl_n = -k * (0.5 * dm(en, net.alpha, net.w) * en ** 2 + mn * en)
    dl = (eta_l / beta) * (dEdl_f - dEdl_n)
    if audit is not None:
        audit.record(PHYSICS_LOCAL, 2 * len(net.edges))   # k and l per bond
    return dk, dl


def train_mech(task, k0, l0, beta, eta_k, eta_l, epochs,
               k_min=1e-2, k_max=1e2, l_min=0.1, l_max=5.0, audit=None):
    """Run the two-phase mechanical learning rule for `epochs` passes over all patterns.

    Crash-tolerance: a per-pattern RuntimeError that survives the free phase's settle()
    fallback is counted as an instability event (jump_rate) and the pattern's weight update is
    skipped. Keep the except narrow (RuntimeError only — genuine bugs must still surface).
    Each pattern's free phase is warm-started from its previous equilibrium.

    Returns dict with keys: k, l, sep_history, jump_rate, readouts, rescues (free-phase solves
    that needed the settle() fallback — a solver event, not an instability) and min_eig_history
    (per epoch, the smallest tangent-stiffness eigenvalue over the free equilibria: the measured
    stability margin).
    """
    net = task["net"]
    patterns = task["patterns"]
    labels = task["labels"]
    d = task["d"]
    targets = np.where(labels > 0, task["target_pos"], task["target_neg"])
    k = np.array(k0, float)
    l = np.array(l0, float)
    sep_history = []
    min_eig_history = []
    jumps = 0
    trials = 0
    rescues = 0
    readouts = np.zeros(len(patterns))
    x_prev = [None] * len(patterns)          # warm start: each pattern's last free equilibrium
    for _ in range(epochs):
        dk = np.zeros_like(k)
        dl = np.zeros_like(l)
        readouts = np.zeros(len(patterns))
        epoch_min_eig = float("inf")
        for p in range(len(patterns)):
            try:
                xf, info_f = free_phase_mech(net, k, l, patterns[p], d, x_init=x_prev[p])
                rescues += int(info_f.get("rescued", False))
                epoch_min_eig = min(epoch_min_eig, info_f.get("min_eig", float("inf")))
                x_prev[p] = xf
                readouts[p] = readout(net, xf)
                xn, _, r_free = nudged_phase_mech(net, k, l, patterns[p], d, targets[p], beta, xf)
                jumped, _ = basin_jump(xf, xn, expected=abs(beta * (targets[p] - r_free)) + 1e-12)
                jumps += int(jumped)
                trials += 1
                ddk, ddl = local_update_mech(net, k, l, xf, xn, beta, eta_k, eta_l, audit=audit)
                dk += ddk
                dl += ddl
            except RuntimeError:
                # Solver failure (after the settle() fallback) = genuine instability event; count it,
                # skip this pattern's update, and drop its warm start
                jumps += 1
                trials += 1
                x_prev[p] = None
        min_eig_history.append(epoch_min_eig)      # the measured stability margin of the free equilibria
        k = np.clip(k + dk / len(patterns), k_min, k_max)
        l = np.clip(l + dl / len(patterns), l_min, l_max)
        sep_history.append(two_sided_separation(readouts, labels))
    return {"k": k, "l": l, "sep_history": sep_history,
            "jump_rate": jumps / max(trials, 1), "readouts": readouts,
            "rescues": rescues, "min_eig_history": min_eig_history}
