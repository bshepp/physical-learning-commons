# Physical-Learning Harness

A reusable, **substrate-agnostic** harness for *physics-driven learning* experiments. Build a physical
network, drive it, let it relax to equilibrium, apply a **local** update derived only from the network's
own physical response, and score a task. The constitutive law (resistor / flow / spring / memristor) is
**pluggable**; the learning loop, the audit hook, and the verdict are **shared**.

This is project `00` (infrastructure) of the **physical-learning-substrates** portfolio, which branches
from the co-located ionic computing line. It underpins `01-coupled-learning-networks`,
`02-memristive-crossbar`, and partly `03-energy-based-ising`.

## The audit question this harness keeps honest

**_Who computes the update?_** If a CPU optimizer produces the weight change, the substrate is a
peripheral, not the learner. The goal is a rule where every weight change is derivable from quantities
**physically local** to each element — the substrate's own physics performs the update. The harness logs
this as a checkable fact (`audit.py`), not a prose claim.

## The shared loop

Projects `01`–`03` all need the same contrastive, two-phase loop — *coupled learning* /
*equilibrium propagation*. Writing it once keeps the "who computes the update?" answer identical across
substrates:

```
build network (topology, I/O nodes)  →  init weights w
  └─ for epoch in epochs:
       free_phase(inputs)            → relax → V^F          # inputs clamped, outputs float
       nudged_phase(inputs, target)  → relax → V^N          # outputs nudged a small step β toward target
       Δw = local_update(V^F, V^N)   ;  w ← clip(w + Δw)    # per-edge, edge-LOCAL quantities only
       record task_error(epoch)
  →  compare to offline-optimizer baseline  →  pre-registered verdict + JSON
```

The per-edge update uses only the state difference across that edge in the two phases (edge power /
extension) — no global error signal touches a weight. That locality **is** the thesis.

## Relationship to `01` (important)

`01-coupled-learning-networks` prototyped this harness **inline** (its spec folds `00` in, "extracted
later only if `02`/`03` need it"). This repo is that **extraction target**: the substrate-agnostic core
that `02`/`03` reuse. Per portfolio convention each project is an independent git repo, so reuse is by
**port (copy + adapt, with attribution)**, *not* cross-repo import — keeping every project self-contained
and independently runnable.

## Structure

| File | Responsibility | Status |
|---|---|---|
| `constitutive.py` | The pluggable per-edge law `I = f(ΔV; w)` (resistor, Hagen–Poiseuille, linear spring) — the substrate seam | stub |
| `network.py` | Substrate description: nodes, edges, weights, clamp/boundary spec; topology builders | stub |
| `solver.py` | The `relax(substrate, clamps) → node_state` seam — batched Newton/Laplacian solve | stub |
| `coupled_learning.py` | **The heart**: `free_phase`, `nudged_phase`, `local_update` — the two-phase contrastive rule | stub |
| `tasks.py` | Allostery + regression tasks, error metric, pre-registered verdict | stub |
| `baselines.py` | Offline adjoint-gradient + gradient-descent baseline; gradient-alignment statistics | stub |
| `audit.py` | The "who computes the update?" provenance hook | stub |
| `harness.py` | Generic driver: wire a substrate to a task, train, compare to baseline, emit verdict + JSON | stub |
| `docs/superpowers/` | Design spec (`specs/`) and implementation plan (`plans/`) | empty |

## Status: SCAFFOLD

The modules above are **interface stubs** (they raise `NotImplementedError`) and the test suite is
**skipped pending implementation**. Per `SEED.md` and portfolio convention, the build follows
`brainstorming` (seed → spec) → `writing-plans` (spec → plan) → TDD implementation. Start there; do not
fill in the stubs ad hoc.

## Pre-registered verdicts

- **PASS** — the local, physics-driven rule reduces task error to within tolerance of the offline-optimizer
  baseline, and the local update aligns with the true loss gradient as the nudge `β → 0` → *the physics
  computes the update*.
- **FORECLOSE** — the local rule cannot materially reduce error even where the offline optimizer can →
  *representable but not locally learnable* (a distinct, valuable result — separates representability from
  learnability).

## Running

```bash
pip install -r requirements.txt
python -m pytest -q          # the test suite (skipped until modules are implemented)
python harness.py            # once implemented: reproduce the headline verdict (prints a table + writes JSON)
```

**Stack:** Python, numpy, scipy, pytest. The true gradient is a hand-written adjoint (no deep-learning
framework), cross-checked against finite differences.

## Method discipline

Compute/simulation first; foreclosure is a valid, cheap outcome; observation is kept separate from
interpretation; the offline-optimizer baseline is reported every time; pass/fail criteria are
pre-registered. See `../README.md` for the full portfolio conventions and `SEED.md` for this project's
brief.

## References

- Stern, Hexner, Rocks, Liu — *PRX* 11, 021045 (2021), "Supervised learning in physical networks" (the
  coupled-learning rule).
- Dillavou, Stern, Liu, Durian — *Phys. Rev. Applied* 18, 014040 (2022), "Demonstration of decentralized,
  physics-driven learning."
- Stern & Murugan — *Annu. Rev. Condens. Matter Phys.* 14 (2023), "Learning without neurons" (review).
- Scellier & Bengio (2017), "Equilibrium propagation" (the `β → 0` gradient limit).
- Reuse: `self-assembly/stage2_solver.py` (batched Kirchhoff/Laplacian solve),
  `stage1_network.py` (task harness, separation/verdict idioms).
