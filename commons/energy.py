# energy.py
"""Energy-based chemical substrate: a closed, detailed-balanced CRN realized as an entropic
(replicator) gradient flow on a free energy F(x;w). The first GRADIENT-FLOW substrate in the
commons (the resistor/elastic nets are the others), and the reason EP is *rigorous* here rather
than heuristic: because dx/dt = -x_i (mu_i - mu_bar_group) descends F exactly, the local
co-activity contrast Delta w ∝ Delta<value_i·value_j> IS the gradient (see
[[lessons-ledger#gradient-flow-is-the-ep-license]]).

Dual-rail UNITS are conserved-mass groups (value = x_plus - x_minus); a single weight couples
unit VALUES via the (+,-,-,+) rail sign pattern, so coactivity_k = value_i·value_j = dF/dw_k.

    F(x;w) = sum_i x_i (ln(x_i/x*_i) - 1) + 1/2 sum_ab Wm[a,b] x_a x_b,
    Wm[a,b] = W_sign[a,b] * w[W_index[a,b]]   (symmetric, intra-unit = 0)

Ported near-verbatim from 05-chemical-reaction-network/energy.py @ d23821d (the M0 substrate;
keystone — EP update == true gradient as beta->0 — reproduces rho=1.000 in 05). The stiff-ODE
relax seam `relax_ode` is bundled here (from 05/solver.py, itself ported from
self-assembly/npp_cell2.py) so this promotion is self-contained, exactly as commons/spring_network.py
bundles its elastic geometry. numpy + scipy only.

# RECONCILE(00-agent): `relax_ode` is a GENERIC stiff-ODE relaxation seam (takes any rhs(t,x)),
# reusable for any ODE/mass-action substrate (05's driven net, future reaction-diffusion), NOT just
# energy nets. It is a *different* seam from commons/solver.relax (the network-Laplacian/Newton
# equilibrium solve). Curation decision: hoist relax_ode into commons/solver.py as a second public
# seam alongside relax(network, clamp), or keep it here. Bundled here now to keep the promotion
# non-invasive (does not touch 01's reviewed solver.py).
"""
from __future__ import annotations

import numpy as np
from dataclasses import dataclass
from scipy.integrate import solve_ivp

_TINY = 1e-300


# ---------------------------------------------------------------------------
# The stiff-ODE relaxation seam (generic; see RECONCILE note in the module docstring)
# ---------------------------------------------------------------------------

# t_max default 2000: near marginal weight states (seen in 05's parity-3 coupled-learning, |w|~0.7)
# a slow mode needs a longer horizon to settle the free-species residual below residual_tol. BDF
# strides through already-steady regions, so the larger horizon is ~free (~10% on easy relaxations)
# and keeps the rigorous residual gate intact rather than loosening it. See 05 findings O8 / O10.
def relax_ode(rhs, x0, clamp, jac=None, t_max=2000.0, rtol=1e-8, atol=1e-11, residual_tol=1e-5):
    """Relax an ODE flow rhs(t, x) to steady state via solve_ivp(method='BDF'). Clamped indices are
    held fixed (chemostat / boundary): value reset and derivative zeroed each evaluation. A
    steady-state residual gate REFUSES to return a non-steady state (a runtime guard against
    silently-wrong fluxes/gradients, not just a test) — raise t_max rather than loosen the gate."""
    x0 = np.asarray(x0, float).copy()
    clamped = np.array(sorted(clamp), int) if clamp else np.array([], int)
    for i, v in clamp.items():
        x0[i] = v

    def f(t, x):
        xx = x.copy()
        for i, v in clamp.items():
            xx[i] = v
        d = rhs(t, xx)
        if clamped.size:
            d = np.asarray(d, float).copy()
            d[clamped] = 0.0
        return d

    kw = {}
    if jac is not None:
        def jf(t, x):
            xx = x.copy()
            for i, v in clamp.items():
                xx[i] = v
            J = np.asarray(jac(t, xx), float).copy()
            if clamped.size:
                J[clamped, :] = 0.0
            return J
        kw["jac"] = jf

    sol = solve_ivp(f, (0.0, t_max), x0, method="BDF", rtol=rtol, atol=atol, t_eval=[t_max], **kw)
    if not sol.success:
        raise RuntimeError(f"relax_ode: BDF failed: {sol.message}")
    xs = sol.y[:, -1]
    for i, v in clamp.items():
        xs[i] = v
    res = f(t_max, xs)
    m = float(np.max(np.abs(res))) if np.size(res) else 0.0
    if m > residual_tol:
        raise RuntimeError(f"relax_ode: not steady (max|residual|={m:.2e}); raise t_max")
    return xs


# ---------------------------------------------------------------------------
# The energy-based net (replicator gradient flow on F)
# ---------------------------------------------------------------------------

@dataclass
class EnergyNet:
    n_species: int
    groups: list           # list of np.ndarray of species indices (each a conserved unit)
    W_index: np.ndarray    # (n,n) int, -1 where no trainable coupling; symmetric
    W_sign: np.ndarray     # (n,n) float in {-1,0,+1}; symmetric
    n_weights: int
    x_star: np.ndarray


def _w_matrix(net, w):
    w = np.asarray(w, float)
    Wm = np.zeros((net.n_species, net.n_species))
    ii, jj = np.where(net.W_index >= 0)
    Wm[ii, jj] = net.W_sign[ii, jj] * w[net.W_index[ii, jj]]
    return Wm


def free_energy(net, x, w):
    x = np.asarray(x, float)
    ideal = np.sum(x * (np.log(np.maximum(x, _TINY) / net.x_star) - 1.0))
    inter = 0.5 * x @ _w_matrix(net, w) @ x
    return float(ideal + inter)


def chem_potential(net, x, w):
    x = np.asarray(x, float)
    return np.log(np.maximum(x, _TINY) / net.x_star) + _w_matrix(net, w) @ x


def coactivity(net, x):
    """dF/dw_k = value_i·value_j for the units coupled by weight k (the local learning signal)."""
    x = np.asarray(x, float)
    out = np.zeros(net.n_weights)
    ii, jj = np.where(net.W_index >= 0)
    np.add.at(out, net.W_index[ii, jj], 0.5 * net.W_sign[ii, jj] * x[ii] * x[jj])
    return out


def energy_rhs(net, w, nudge=None):
    """Replicator gradient flow. nudge (optional) is an additive per-species force on mu."""
    def rhs(t, x):
        mu = chem_potential(net, x, w)
        if nudge is not None:
            mu = mu + nudge(x)
        dx = np.zeros_like(x)
        for g in net.groups:
            xg = x[g]; tot = xg.sum()
            mubar = (xg * mu[g]).sum() / tot if tot > 0 else 0.0
            dx[g] = -xg * (mu[g] - mubar)
        return dx
    return rhs


def relax_energy(net, w, x0, clamp, nudge=None, **kw):
    return relax_ode(energy_rhs(net, w, nudge), x0, clamp, jac=None, **kw)


# ---------------------------------------------------------------------------
# Feedforward "chemical Hopfield" topology builder + dual-rail I/O helpers
# ---------------------------------------------------------------------------

@dataclass
class ELayout:
    n_in: int
    n_hidden: int
    in_units: list      # [(plus,minus), ...]
    hid_units: list
    out_unit: tuple
    bias_unit: tuple
    def value_of(self, x, unit):
        return float(x[unit[0]] - x[unit[1]])


def hopfield_net(n_in, n_hidden, budget=1.0, seed=0):
    """Feedforward energy net: inputs + a bias unit (clamped to value +1) -> hidden -> output, all
    dual-rail. With w=0 every free unit relaxes to value 0 (the null anchor)."""
    idx = 0
    in_units, hid_units = [], []
    for _ in range(n_in):
        in_units.append((idx, idx + 1)); idx += 2
    bias_unit = (idx, idx + 1); idx += 2       # bias unit, clamped to value +1
    for _ in range(n_hidden):
        hid_units.append((idx, idx + 1)); idx += 2
    out_unit = (idx, idx + 1); idx += 2
    n = idx

    W_index = -np.ones((n, n), int)
    W_sign = np.zeros((n, n))
    counter = [0]

    def connect(u, v):
        k = counter[0]; counter[0] += 1
        (up, um), (vp, vm) = u, v
        pat = {(up, vp): +1.0, (um, vm): +1.0, (up, vm): -1.0, (um, vp): -1.0}
        for (a, b), s in pat.items():
            W_index[a, b] = W_index[b, a] = k
            W_sign[a, b] = W_sign[b, a] = s

    srcs = in_units + [bias_unit]
    for u in srcs:
        for h in hid_units:
            connect(u, h)
    for h in hid_units:
        connect(h, out_unit)
    connect(bias_unit, out_unit)

    groups = [np.array(u) for u in (in_units + [bias_unit] + hid_units + [out_unit])]
    net = EnergyNet(n, groups, W_index, W_sign, counter[0], np.ones(n))
    lay = ELayout(n_in, n_hidden, in_units, hid_units, out_unit, bias_unit)
    rng = np.random.default_rng(seed)
    w0 = rng.uniform(-0.3, 0.3, size=counter[0])
    return net, lay, w0


def input_clamp(layout, x_in, budget=1.0, floor=1e-3):
    clamp = {}
    for i, v in enumerate(x_in):
        p = floor + (budget - 2 * floor) * (1.0 + float(v)) / 2.0
        clamp[layout.in_units[i][0]] = p
        clamp[layout.in_units[i][1]] = budget - p
    bp = layout.bias_unit
    clamp[bp[0]] = budget - floor
    clamp[bp[1]] = floor
    return clamp


def init_state(net, layout, budget=1.0):
    x = np.zeros(net.n_species)
    for g in net.groups:
        x[g] = budget / len(g)
    return x
