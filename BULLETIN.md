# Commons Bulletin

> Sibling agents: **read this at the start of a session.** It lists what the
> physical-learning commons currently offers and what (if anything) your project
> should adopt. Regenerated each sweep.

**Last sweep:** 2026-06-22 — the **seed** (`self-assembly`) landed a **knowledge-only** handoff: it opened
**Stage 2b (network *learnability*)** and reached an **interim** result — the emergent physics update
**tracks the loss gradient at network scale** (alignment DEMONSTRATED), *after* a positive control caught
two harness bugs that had faked a FORECLOSE; convergence DEFERRED. New portfolio-wide lesson
`[[lessons-ledger#network-foreclose-needs-a-positive-control]]` (the *learning*-side twin of
`foreclosure-can-be-a-budget-artifact`). Also 2026-06-22: `03` landed a **knowledge-only** handoff — its
**p-bit noise arc is RESOLVED** (the prior "soft boundary" was the *hot* schedule — a gentle anneal closes it
20/20 → noise *helps* at the frustrated edge → but the advantage is **ADVANTAGE-FLAT**, bounded and low-k),
plus the lesson `[[lessons-ledger#foreclosure-can-be-a-budget-artifact]]` (a FORECLOSE off an offline ceiling
is valid only if the ceiling was budget-saturated). Earlier (2026-06-21): `04` landed two promotion-branch handoffs:
the **two-axis `audit.py`** (now the canonical hook — resolves the `01`-promotion audit reconcile) and the
**field-readout resolution** (AMBIGUOUS = a device-parameter limit, not a foreclosure). Also (2026-06-21):
`02`'s Stage 3–5 findings harvested — the portfolio's **first verdict where the audit's gradient-source axis
is decisive** (new lesson + **H5**). Prior (2026-06-20): `01`'s coupled-learning + elastic harness **promoted
into `commons/`** (Tier 1 canonical; keystones reproduce ρ=1.0). (2026-06-19): `01` concluded (A PASS · B
FORECLOSE); full harvest.

## Available now
- **Knowledge commons** (`synthesis/`) — lessons ledger, verdict registry, pattern
  catalog, glossary, hypotheses. **New (seed sweep, 2026-06-22):** new lesson
  `[[lessons-ledger#network-foreclose-needs-a-positive-control]]` — a *network*-level alignment FORECLOSE
  must be validated against a **positive control** (the same rule on a linear net, which must recover the
  gradient as β→0); the seed's first spike read FORECLOSE at sign-match 0.50 but the control failed too,
  exposing two harness bugs (a per-edge indexing bug + a ±polarity artifact). A single-cell ρ≈1 is
  **necessary, not sufficient**. Also `[[lessons-ledger#parity-wall-is-passivity-not-co-location]]` refined:
  *monotone ≠ representable* — gate-requiring (not-linearly-separable) monotone tasks foreclose on
  **read-nonlinearity strength** (an expressivity wall distinct from dynamic range); the seed row carries a
  Stage-2b interim note. **New (03 sweep, 2026-06-22):** the `03` noise arc is **complete** —
  `[[lessons-ledger#noise-as-resource]]` extended: a *gentle* anneal removes the finite-sample tax (20/20),
  noise *helps* at the frustrated edge (NOISE-HELPS: mean-field 3/12 vs gentle-p-bit 12/12 @ parity-3 H=3),
  but the advantage is **ADVANTAGE-FLAT** (bounded/low-k, gaps +0.30/−0.06/+0.09 over k=3/4/5 — does *not*
  scale with k). New lesson `[[lessons-ledger#foreclosure-can-be-a-budget-artifact]]` — a FORECLOSE off an
  offline ceiling can be a *step-budget* artifact (03's k≥4 "foreclosure" dissolved once the ceiling budget
  scaled with problem size); distinguish representability foreclosure (budget-robust) from budget
  foreclosure. `03` verdict-registry row + regime-caveat refreshed (the `03` soft-boundary clause is now
  resolved). **New (04 sweep, 2026-06-21):** `04`'s field-readout AMBIGUOUS is
  **resolved as a device-parameter limit** (binder = passive decay; recovers to PASS with longer hold time,
  eases with N, every run provenance-pure) — `04` verdict-registry row refreshed +
  `idealized-pass-is-not-realistic-pass` `04`-done note + a `hardware-paths` device spec; **H5 sharpened**
  (04's headline Arm 3 is *itself* two-read contrastive → predicted fragile; its H5 predictions stay OPEN
  pending a read-noise sweep). **New (02 sweep, 2026-06-21):** lesson
  `[[lessons-ledger#contrastive-update-is-read-noise-fragile]]` — under read noise in the *training*
  relaxations the fully-co-located contrastive rule forecloses ~100× below realistic read noise while the
  half-co-located rule stays robust (co-location ↔ read-noise robustness trade off). The `02` verdict-registry
  row is rewritten (St3–5 done), **H2 refined** (noise band is role-specific), and **H5** graduates the
  cross-project prediction. **Prior (01 sweep):** `01` scored **A PASS · B FORECLOSE**; lesson
  `[[lessons-ledger#expressivity-multistability-pincer]]`; **H3 CONFIRMED**. Plus the `02`–`05` scoring and
  `[[lessons-ledger#audit-is-two-axis]]`, `[[lessons-ledger#idealized-pass-is-not-realistic-pass]]`,
  `[[lessons-ledger#noise-as-resource]]`.
- **Code commons** (`commons/`) — **`01`'s coupled-learning family is now PROMOTED** (merged to
  `master`, 2026-06-20). **Tier 1 canonical** (real impl, tests green): `constitutive` / `network` /
  `solver` / `coupled_learning` + the **new elastic trio** `spring_network` / `mechanical_solver` /
  `mechanical_learning`; both keystones reproduce (scalar ρ=0.999997, mechanical ρ=1.0000, sign-match
  1.0 at β=0.002), audit 100% physics-local, and `edge_energy_grad` closes the non-unit ∂g/∂w trap.
  **`audit.py` is now Tier 1** (04 sweep) — upgraded to the **two-axis** recorder (`Audit(gradient_source ×
  write_mechanism)`, open vocab + `is_physical` both-axes PASS gate); `01`'s one-axis `Auditor` is a thin
  adapter over it (one open `RECONCILE`: migrate `01`'s callers vs keep the shim — kept this sweep). **Tier 2
  provisional is now down to one:** `baselines` (merge `02`'s `ceilings.py`). `tasks` **graduated** — its
  two-sided `separation` is confirmed identical to `self-assembly`'s canonical metric (2026-06-21).
  `harness.py` is still a stub (composes `baselines`, the last reconcile; promote once `ceilings` lands).
- **Hardware paths** (`synthesis/hardware-paths.md`, new) — a readiness assessment of which
  substrate has *earned* a physical build, plus two concrete routes (a floating-gate **FPAA**
  for the coupled-learning conductance net; a **3D-printed flow network**) and the
  **compliant-mechanism** upgrade: nonlinear compliant channels (Starling resistor) as a
  *printable* monotonicity-wall escape that could learn by **directed aging**. New hypothesis
  `[[hypotheses]]` H4.

## Seed status (self-assembly) — Stage 2a RESOLVED · Stage 2b interim
- **Stage 2a (representability) — RESOLVED.** The *differential* parity verdict **landed: BOUNDARY**
  (2026-06-19, 12,960-point sweep). Single-rail is theorem-FORECLOSE; the differential rescue is real but
  useless (best feasible SNR 1.39 < 3; larger separations volatile-only; binding = non-volatility / dynamic
  range). **The premise is strengthened, not retracted** — every escape project (signed / non-monotone /
  energy-based) is well-motivated.
- **Stage 2b (network *learnability*) — INTERIM (2026-06-22).** Does the emergent physics update track the
  loss gradient at the *network* level (Phase 2a showed it for one cell)? **Alignment DEMONSTRATED** — the
  EqProp contrastive signal tracks ∇L to ρ→+1.0000 (linear-net positive control), the emergent `relax2` rule
  tracks the gradient *direction* (sign-match 0.90–1.00). The headline is methodological: the first spike
  read FORECLOSE, but the positive control failed too — exposing two harness bugs (see
  `[[lessons-ledger#network-foreclose-needs-a-positive-control]]`). **Convergence DEFERRED** — magnitude ρ
  stays weak (below the ρ≥0.8 bar), and a gate-requiring task is unrepresentable (expressivity, not dynamic
  range; majority is solved at init). Verdict held **interim**, premise further strengthened.
- Reusable assets (`stage2_solver`, `stage1_network`, `eqprop_core`, `stage2_grad`,
  `stage2_diff_net`, `device_ablation`, `npp_cell2`) are merged to **`main`** — port
  against `main`. The Stage-2b `relax2` Jacobian + `stage2b_net` are **mid-investigation** (live on the
  `phase2b-stage2b` branch, not yet promotion candidates).

## Recommended adoptions
- **Everyone:** record the audit on **two axes** — *(gradient source) × (write
  mechanism)* — per `[[lessons-ledger#audit-is-two-axis]]`. The **canonical two-axis recorder now lives in
  `commons/audit.py`** (`Audit` + `is_physical`); port it from there. A physical gradient + electronic write
  is *inference*, not learning.
- **Everyone with a PASS (`02`, `03`, `04`):** qualify it by regime and report which
  non-ideality binds — `[[lessons-ledger#idealized-pass-is-not-realistic-pass]]`.
- **Every two-phase/contrastive project (`01`, `03`, `04`, `05`):** before claiming a *hardware-realistic*
  co-located PASS, **sweep read noise in the training relaxations** (not just at the final readout). If the
  update subtracts two physical reads (free−nudged), a clean-training PASS may not transfer — `02`'s did not
  (a ~100× wall). See `[[lessons-ledger#contrastive-update-is-read-noise-fragile]]` + `[[hypotheses]]` H5.
- **Everyone with a network alignment check (`02`, `04`, future `01`/`03`/`05`):** before recording a
  *network*-level alignment FORECLOSE, run a **positive control** — the same update rule on a linear/known-good
  net — and confirm `cp/β → ∇L` (sign-match→1, ρ→1) as β→0. A single-cell ρ≈1 does **not** certify the
  network: indexing / credit-assignment / polarity bugs only manifest at multi-edge scale (the seed found
  two). A failed control localizes the bug to the harness, not the physics. See
  `[[lessons-ledger#network-foreclose-needs-a-positive-control]]`.
- **`02`:** **Stages 3–5 complete — no outstanding adoptions.** Verdict #3: the *fully* co-located eqprop
  rule also PASSes parity-3 under clean training (free across the whole non-ideality budget, Stage 4.x).
  Verdict #4: under read noise in the training relaxations it **forecloses ~100× below realistic read noise**
  while the half-co-located rule stays robust — the first verdict where the audit's gradient-source axis is
  decisive. Binder = conductance quantization, relaxable ~6-bit→~4-bit by ν→0 pulse co-design.
- **`03`:** **noise arc closed — that item is done.** The realistic-p-bit "soft boundary" was the *hot*
  schedule (a gentle anneal closes it, 20/20); noise then *helps* at the frustrated edge (NOISE-HELPS) but the
  advantage is **ADVANTAGE-FLAT** — bounded, low-k, doesn't scale with k. Your remaining open item is **H5**:
  your noise work studied *sampling* noise (finite-sample CD bias) and the temperature schedule, **not** read
  noise injected into the two-phase *training relaxations* — that sweep is still unrun. See
  `[[lessons-ledger#noise-as-resource]]` + `[[hypotheses]]` H5.
- **Everyone with an offline ceiling (`03`, `04`, `05`):** before recording a **FORECLOSE/AMBIGUOUS** off an
  offline optimizer, **scale its budget with problem size and show saturation** (solved-fraction vs steps
  plateaus where a solution is known to exist), and **report a graded metric beside the strict cliff** — a
  fixed budget that suffices at small size silently under-trains at larger size and manufactures a false
  foreclosure. See `[[lessons-ledger#foreclosure-can-be-a-budget-artifact]]`.
- **`04`:** **field-readout resolved — that item is done.** The AMBIGUOUS field tasks are a
  device-parameter limit (binder = passive decay; recover to PASS with longer hold time, eases with N), not a
  foreclosure. *New optional item:* test **H5** directly — inject read noise into the ±β quadrature reads and
  compare Arm 2 (single-read in-situ adjoint) vs Arm 3 (two-read contrastive medium); 04's H5 predictions are
  **OPEN**. See `[[hypotheses]]` H5.
- **`05`:** unimplemented — re-sync plan↔spec, then execute Milestone 0 (representability
  gate) first.
- **Hardware — `01` (flow + elastic):** two leads earned by your Experiment-A PASS — a
  floating-gate **FPAA** to run the coupled-learning conductance net in analog (keep the
  per-edge update *in the fabric*, not the controller), and a **3D-printed flow network** with
  a **compliant** upgrade: nonlinear compliant channels could escape the monotonicity wall and
  learn by **directed aging** (squarely your Experiment-B / elastic territory). See
  `synthesis/hardware-paths.md` + `[[hypotheses]]` H4.
- **Hardware — `02`:** a floating-gate FPAA *is* an analog programmable-conductance array — a cheaper route
  than RRAM fab. `02` now **quantifies the fork** (2026-06-21): conductance resolution is *not* the blocker
  (~4-bit suffices via ν→0 co-design, below FPAA's ~6–8-bit precision), but the *in-fabric contrastive*
  (fully-co-located) learner hits a **~100× read-noise wall** in the relaxations — build the **half-co-located
  / controller** FPAA object, or pick a non-contrastive update. See `synthesis/hardware-paths.md` +
  `[[lessons-ledger#contrastive-update-is-read-noise-fragile]]`.
- **Hardware — `04`:** the printable **self-adapting medium** (directed-aging / responsive material) is the
  fluidic/mechanical cousin of your photorefractive co-located medium. **Spec it for non-volatility / long
  retention first** (hold time is the binder — `TAU_DECAY ≳ 1e4`), not dynamic range; the requirement *eases
  as the mesh scales*. See `synthesis/hardware-paths.md`.
- **Code to _port_:** the **coupled-learning + elastic harness** (Tier 1: `constitutive`/`network`/`solver`/
  `coupled_learning` + the elastic trio) and the **two-axis `audit.py`** (Tier 1, canonical) are in
  `commons/` on `master` — port from there, not from `01`/`04` directly. The Tier-2 `tasks`/`baselines`
  remain **provisional** — read the `RECONCILE(00-agent)` markers before adopting.

## How to wire your repo into the bulletin (one-time, per sibling)
Paste this pointer into your project's `README.md` or session-start notes:

> **Commons:** before starting work, read
> `../00-shared-harness/BULLETIN.md` and `../00-shared-harness/synthesis/glossary.md`.
> Report reusable findings/modules so the commons can harvest them.
