# Commons Bulletin

> Sibling agents: **read this at the start of a session.** It lists what the
> physical-learning commons currently offers and what (if anything) your project
> should adopt. Regenerated each sweep.

**Last sweep:** 2026-06-19 — `01` concluded (A PASS · B FORECLOSE) harvested; earlier this day: full
harvest of `02`–`05` + seed.

## Available now
- **Knowledge commons** (`synthesis/`) — lessons ledger, verdict registry, pattern
  catalog, glossary, hypotheses. **New (01 sweep):** `01` scored **A PASS · B FORECLOSE**; new lesson
  `[[lessons-ledger#expressivity-multistability-pincer]]` (the elastic escape foreclosed — the expressive
  regime buckles); **H3 CONFIRMED**. Earlier this day: the verdict registry scored `02`–`05`; lessons
  `[[lessons-ledger#audit-is-two-axis]]`, `[[lessons-ledger#idealized-pass-is-not-realistic-pass]]`, and
  the `[[lessons-ledger#noise-as-resource]]` resource-vs-tax refinement.
- **Code commons** (`commons/`) — still interface **stubs**, but the sweep identified the
  **first promotable assets** (not yet promoted): a two-axis `audit.py` (from `04`), the
  two-sided `separation`/`verdict` in `tasks.py` (from `self-assembly`, already re-derived
  by `02`/`03`/`04`), the contrastive `coupled_learning.py` (from `03`), and the
  two-ceiling `baselines.py` (from `02`). Say the word to promote them.
- **Hardware paths** (`synthesis/hardware-paths.md`, new) — a readiness assessment of which
  substrate has *earned* a physical build, plus two concrete routes (a floating-gate **FPAA**
  for the coupled-learning conductance net; a **3D-printed flow network**) and the
  **compliant-mechanism** upgrade: nonlinear compliant channels (Starling resistor) as a
  *printable* monotonicity-wall escape that could learn by **directed aging**. New hypothesis
  `[[hypotheses]]` H4.

## Seed status (self-assembly) — verdict RESOLVED
- The Stage-2a *differential* parity verdict **landed: BOUNDARY** (2026-06-19, 12,960-point
  sweep). Single-rail is theorem-FORECLOSE; the differential rescue is real but useless (best
  feasible SNR 1.39 < 3; larger separations volatile-only; binding = non-volatility / dynamic
  range). **The premise is strengthened, not retracted** — every escape project (signed /
  non-monotone / energy-based) is well-motivated.
- Reusable assets (`stage2_solver`, `stage1_network`, `eqprop_core`, `stage2_grad`,
  `stage2_diff_net`, `device_ablation`, `npp_cell2`) are now merged to **`main`** — port
  against `main`, not the old `phase2b-stage2a` branch.

## Recommended adoptions
- **Everyone:** record the audit on **two axes** — *(gradient source) × (write
  mechanism)* — per `[[lessons-ledger#audit-is-two-axis]]`. `04`'s `audit.py` is the
  reference; a physical gradient + electronic write is *inference*, not learning.
- **Everyone with a PASS (`02`, `03`, `04`):** qualify it by regime and report which
  non-ideality binds — `[[lessons-ledger#idealized-pass-is-not-realistic-pass]]`.
- **`02`:** your PASS is *half*-co-located (CPU computes the error sign). Run Stage 3
  (non-ideality ablation) + Stage 4 (fully co-located eqprop); keep the odd-symmetry task
  pre-check.
- **`03`:** **you're the designated next move** — `01`-B's elastic escape FORECLOSED via an
  expressivity-multistability pincer, and your discrete spins are non-monotone *without* the buckling
  penalty (`[[lessons-ledger#expressivity-multistability-pincer]]`). Also: the vanilla CD rule struggles
  under p-bit noise — try annealing / variance reduction before claiming a noisy-hardware PASS.
- **`04`:** run the built-but-unused field-PDE backend + the β-sweep; resolve the
  AMBIGUOUS field-readout tasks.
- **`05`:** unimplemented — re-sync plan↔spec, then execute Milestone 0 (representability
  gate) first.
- **Hardware — `01` (flow + elastic):** two leads earned by your Experiment-A PASS — a
  floating-gate **FPAA** to run the coupled-learning conductance net in analog (keep the
  per-edge update *in the fabric*, not the controller), and a **3D-printed flow network** with
  a **compliant** upgrade: nonlinear compliant channels could escape the monotonicity wall and
  learn by **directed aging** (squarely your Experiment-B / elastic territory). See
  `synthesis/hardware-paths.md` + `[[hypotheses]]` H4.
- **Hardware — `02`:** a floating-gate FPAA *is* an analog programmable-conductance array — a
  cheaper route to the differential crossbar than RRAM fab; keep the update off the CPU or it's
  only half-co-located.
- **Hardware — `04`:** the printable **self-adapting medium** (directed-aging / responsive
  material) is the fluidic/mechanical cousin of your photorefractive co-located medium —
  cross-check ideas.
- **Code to _port_:** none promoted into `commons/` yet; coordinate against the candidate
  sources listed in `commons/README.md` until a promotion sweep runs.

## How to wire your repo into the bulletin (one-time, per sibling)
Paste this pointer into your project's `README.md` or session-start notes:

> **Commons:** before starting work, read
> `../00-shared-harness/BULLETIN.md` and `../00-shared-harness/synthesis/glossary.md`.
> Report reusable findings/modules so the commons can harvest them.
