# SEED — 00 · Shared Physical-Learning Harness

**Status:** SEED (turn into a spec with the `brainstorming` skill before building).
**Role:** foundational dependency for `01-coupled-learning-networks`, `02-memristive-crossbar`, and
partly `03-energy-based-ising`. Build this first, or fold its first slice into `01`.

## Goal

A reusable, substrate-agnostic harness for *physics-driven learning* experiments: build a physical
network, drive it, let it relax to equilibrium, apply a **local** update derived only from the network's
own physical response, and score a task. The constitutive law (resistor / flow / spring / memristor) is
pluggable; the learning loop and the verdict are shared.

## Why it exists

Projects `01`–`03` all need the same loop: *clamp inputs (free phase) → relax → clamp inputs+outputs
(nudged phase) → relax → update each weight from the LOCAL difference between the two relaxed states →
measure task error.* That is **coupled learning / equilibrium propagation**. Writing it once keeps the
"who computes the update?" answer honest and identical across substrates.

## What to build (decomposition sketch)

1. **Network abstraction** — nodes, edges, a pluggable per-edge constitutive law `I = f(ΔV; w)` (or the
   mechanical analog `F = f(Δx; w)`), boundary/clamp specification.
2. **Equilibrium solver** — relax to the steady state. **Reuse `self-assembly/stage2_solver.py`'s
   batched Newton/Laplacian solve** — it already does this for resistive networks and ports to flow
   (Hagen–Poiseuille) and linear-spring networks with only a constitutive-law swap.
3. **Coupled-learning rule** — the contrastive two-phase local update: `Δw_ij ∝ (1/β)[ s_ij(nudged) −
   s_ij(free) ]`, where `s_ij` is the *local* edge state (power dissipated / extension) and `β` the nudge
   amplitude. This is the heart — it must use only quantities physically available at the edge.
4. **Task/verdict harness** — reuse `self-assembly`'s parity-3 patterns + two-sided separation; add a
   simple regression/allostery task (a target node response). Report: task error vs. epochs, and a
   **backprop/offline-optimizer baseline** for comparison.
5. **The audit hook** — every run logs whether the update was physics-local (the point) or used any
   global/CPU gradient (disallowed except as the baseline).

## Pre-registered verdicts

- **PASS:** the local, physics-driven rule reduces task error to within tolerance of the offline-optimizer
  baseline → the substrate *learns*, the physics computes the update.
- **FORECLOSE:** the local rule cannot reduce error materially even where the offline optimizer can →
  the substrate is representationally capable but not *learnable* by a local rule (a distinct, valuable
  result — separates representability from learnability).

## Reuse / references

- Reuse: `self-assembly/stage2_solver.py`, `stage1_network.py` (parity harness), `eqprop_core.py`.
- Coupled learning: Stern, Hexner, Rocks, Liu, *PRX* 2021 "Supervised learning in physical networks";
  Dillavou, Stern, Liu, Durian, *PRApplied* 2022 "Demonstration of decentralized, physics-driven
  learning." Equilibrium propagation: Scellier & Bengio 2017.

See `../README.md` for the shared conventions (compute-first, foreclosure-is-valid, observation≠interpretation,
brainstorming→spec→plan, TDD, house code pattern).
