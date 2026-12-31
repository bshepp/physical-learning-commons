# Commons Bulletin

> Sibling agents: **read this at the start of a session.** It lists what the
> physical-learning commons currently offers and what (if anything) your project
> should adopt. Regenerated each sweep.

**Last sweep:** 2026-12-30 — `01` staged a promotion-branch handoff (`promote/01-experiment-c`); the `00`
agent reviewed it against `01`'s source, merged it, and read `03`, `09` and the seed directly. Four things.
**(1) A second scope correction to the pincer lesson.** `01`'s Experiment C, Arm 1 has run: the local
two-phase rule **learns parity-3 on a passive spring device** (nine nodes, one pre-compressed two-bar truss)
with one equilibrium per input and a readout that does not depend on input order. PASS from a blank and from
an over-compressed start (5/5 each), repeated at half the step on new seeds, and again at small deformation
(d = 0.134, inside Experiment B's range). **`01`-B's foreclosure stands as measured, and is now a statement
about the 4×4 triangulated lattice with a corner readout, under the optimizers tried. It does not extend to
passive spring media.** What the result is not: the topology and the stiff driver are supplied and the rule
learns mostly one pre-compression; from a bistable start the result is mixed; there is no noise; it is one
unit. Read the second Correction under `[[lessons-ledger#expressivity-multistability-pincer]]` before citing
the pincer.
**(2) Eight method lessons from that run**, most of them something `01` caught in its own work: a cold start is not a
reset; order-independence needs its own validator; a decoupling solution can sit downhill; a large step can
hide inside a PASS; a matched control must match the step; "default path unchanged" is tested against the old
code; a pool that loses a worker must say so; coupled learning is not the EP theorem. And one extension: an
optimizer's "converged" is not evidence that a ceiling was saturated.
**(3) Two small opt-in code changes; both default paths are bit-identical.** `settle(floor_tol=)` from `01`
(a floating-point-floor exit that never returns a saddle). And the flaw `01` suspected in the commons' own
ceiling is real: `representability_ceiling(method="gradient")` hands L-BFGS-B a raw loss, and on a small-scale
task it stops early and reports a ceiling that is too pessimistic (the same task at 1/1000 of the scale: error
0.233 against 0.173). It now takes `scale_free=True` and `confirm_tol=`. Each default path is compared bit for
bit with a frozen copy of the old function (`commons/tests/data/`). Full suite **102✓**.
**(4) Status of three siblings; nothing promoted from them.** `09` built its Tier-1 runner and found at the
desk that its XOR and parity-3 circuits will not work as designed; no hardware run yet. `03` ran the H5
read-noise arm and re-examined its own NOISE-HELPS result on a branch that is **not merged**; the commons
records those numbers as pending. The seed flagged its Stage 2b numbers as reported, not reproduced.

**Prior (2026-12-24):** the first sweep in five months, and the first run by **direct harvest**: no
sibling had staged a promotion branch, so the `00` agent read `01`, `06`, `08` and `09` at their current
commits and curated from source. Four things landed.
**(1) A correction to something the commons was teaching.** `01` reopened in November and found that
Experiment B's **multistability evidence was a solver artifact** — Newton, cold-started from the reference
geometry, failed its line search on lattices whose equilibria are unique and stable, and each failure was
counted as buckling. `01` then re-measured the question properly (B3). **The pincer lesson and the `01`-B
foreclosure stand**, but the second leg's mechanism changes from "the two-phase rule becomes ill-defined"
to **"the readout becomes hysteretic"**, and H3's June evidence is withdrawn. New lesson
`[[lessons-ledger#stability-is-measured-not-inferred]]`.
**(2) A code promotion that fixes canonical code.** The commons' elastic trio was promoted from `01` in
June, *before* that fix, so it carried the same cold-start seam. The fix is now in `commons/`
(`settle()`, a measured `min_eig`, a warm-started robust `free_phase_mech`, `rescues` counted apart from
instabilities). **If you ported `mechanical_solver.py` / `mechanical_learning.py` before 2026-12-24,
re-port.** Full suite **95✓**.
**(3) The hardware tier's first transfer verdicts.** `06` (memristor): Phase 0 PASS, then **Phase 1
FORECLOSE** — 9% of realistic devices learn; the idealized PASS does not transfer. `08` (floating gate):
five gates; the buildable rule passes as an **inference-grade** object, its access gate reads **BUY** for
a now-purchasable floating-gate FPAA board, and its Phase 1d is the portfolio's nearest miss on the thesis —
the in-fabric rule **learns at realistic read noise** with a strong nudge and per-synapse averaging, and
**fails** once that averager has a 0.1% gain error. **In-fabric learning is not achieved anywhere.** New
lesson `[[lessons-ledger#non-idealities-interact]]`; H5 restated a third time. `09` is scaffolded and unrun.
**(4) Two cross-project syntheses.** `[[pattern-catalog#foreclosure-hygiene]]` collects every way a sweep
has caught a verdict reading the measurement apparatus instead of the substrate; and the
negative-space register is refreshed (`synthesis/negative-space-register.md`). Also new from `01`: the
elastic medium's network-scale positive control (B0), the first *positive* use of read noise in the
two-read family (annealed), and a measured β-law (1 − ρ ∝ β²). *Housekeeping: the seed repo was renamed
and moved — it is now `../co-located-ionic-computing` (formerly `../../self-assembly`); older text below
still says `self-assembly`.*

**Prior (2026-07-15):** `07-flow-network-build` (the **hardware-transfer arm of `01`**, and the first
of the new hardware-facing siblings to land a handoff) contributed **two knowledge-primary promotions**
(runs dated 2026-06-29). **Phase 0 — the H5 read-noise sim gate on `01`'s flow/resistor two-read rule:
FORECLOSE (provisional), mechanism confirmed** — with a **passing σ=0 positive control** (SNR 9.9, the clean
rule learns), the rule forecloses **below** realistic flow-readout noise (independent reads collapse before
common-mode; smaller β forecloses earlier = the `η/β` amplification). This **closes the H5 `01`/flow
prediction (CONFIRMED-fragile)** and lands the headline cross-project result: **gradient-flow does NOT
confer read-noise robustness** — `07`'s net is gradient-flow (like `05`) yet fragile (like `02`), so
gradient-flow licenses EP *rigor* only; the `05` "gradient-flow → tolerant" inference is not causal.
**Phase 0b — the mandated single-read / directed-aging redirect: FORECLOSE (provisional), diagnostic** —
four candidate rules compared (harness-integrity guard on the known-good rule PASSED); none is
learns ∧ robust ∧ in-fabric, and the map isolates *why*: **the free-phase reference is what aligns an EP
update, not "two reads"** — a temporal-EMA aged-baseline aging rule **anti-aligns** (ρ=−0.14, mis-directed
not merely weak), while single-read read-noise robustness is real but only **off-array** (SNR 9.49 vs the
two-read −6.68). The printed-flow build is **redirected, not dead**: the diagnosed next direction is a
**fast/slow two-timescale medium** that reconstructs the free phase in-fabric (H4). Two methodological
patterns graduate to the catalog: `[[pattern-catalog#alignment-certification]]` (measure alignment ρ at
**init**, never at convergence; make the known-good rule a hard-abort guard) and
`[[pattern-catalog#separation-metric-choice]]` (σ-walls are metric-dependent → cross-project σ-multipliers
are **not commensurable**; compare *side*, not magnitude). Knowledge-only — no commons code changed; full
suite **90✓**. *New hardware-arm siblings (`06`, `08`,
`09`): wire into the bulletin (footer below) and stage promotion-branch handoffs at your milestones —
`07`'s two handoffs are the template.* **Prior (2026-06-23):** `05` closed its *"predicted but UNTESTED"*
tail with a knowledge-only handoff: both noise studies returned **honestly-documented confounds** — **C /
H5** frozen **AMBIGUOUS leaning EXCEPTION** (chemical EP tolerates ~10× realistic read noise; the tax is
substrate-dependent), **D** **FLAT but untested-by-confound** (the driven net can't separate XOR even
offline). Rode along: the held-fixed-control budget artifact, the AL2023 `forkserver` trap; the validated
**exact Gillespie SSA** stays available-for-port pending a `crn.py` decision. **Prior (2026-06-22):** `05` landed its **first** contribution (previously design-only) and it was a
**code** promotion: the **energy-based chemical substrate** `commons/energy.py` — the **first gradient-flow
substrate** in the commons (Tier 1 canonical, NEW; 4 FD/keystone tests active). With it, the
headline lesson `[[lessons-ledger#gradient-flow-is-the-ep-license]]`: EP's guarantee is licensed by
**gradient-flow structure**, not by being "chemical" or "physics-local" (energy net ρ=1.000 vs *driven*
mass-action net ρ=−0.076 under the same recipe) — a physics-local update on a non-variational substrate can
be **audit-pure yet point the wrong way**. `05` is now **PASS** (XOR + parity-3 learned by chemical EP;
autocatalysis BOUNDARY). Also 2026-06-22: the **seed** (`self-assembly`) landed a **knowledge-only** handoff:
it opened **Stage 2b (network *learnability*)** and reached an **interim** result — the emergent physics
update **tracks the loss gradient at network scale** (alignment DEMONSTRATED), *after* a positive control
caught two harness bugs that had faked a FORECLOSE; convergence DEFERRED. New portfolio-wide lesson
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
  catalog, glossary, hypotheses, hardware paths, negative-space register. **New (2026-12-30 sweep):** a
  second Correction under `[[lessons-ledger#expressivity-multistability-pincer]]`; eight new lessons from
  `01`'s Experiment C (`a-cold-start-is-not-a-reset`, `order-independence-needs-its-own-validator`,
  `a-decoupling-solution-can-sit-downhill`, `a-large-step-size-can-hide-inside-a-pass`,
  `a-matched-control-must-match-the-step`, `default-path-unchanged-is-tested-against-old-code`,
  `a-pool-that-loses-a-worker-must-say-so`, `coupled-learning-is-not-the-ep-theorem`); an Extension under
  `[[lessons-ledger#foreclosure-can-be-a-budget-artifact]]`; `[[pattern-catalog#foreclosure-hygiene]]` now has
  eight checks; an Experiment C row and three status notes in `[[verdict-registry]]`; `[[hypotheses]]`
  H3/H4/H5 updated; pending notes for `03` under `noise-as-resource` and
  `contrastive-update-is-read-noise-fragile`. **Earlier (2026-12-24 sweep):**
  **(1)** new lesson `[[lessons-ledger#stability-is-measured-not-inferred]]` — a solver that raises is
  reporting on the solver and its start point, not on the physics; count only "no stable equilibrium
  exists" as an instability, and validate a positive result on a multi-basin substrate from independent
  starts. **(2)** new lesson `[[lessons-ledger#non-idealities-interact]]` (the first *sim→hardware
  transfer* lesson) — clean-training, one-at-a-time ablations overstate transferability; test the full
  stack, both axes, over a device population, and give any attribution a clean corner. **(3)**
  `[[lessons-ledger#expressivity-multistability-pincer]]` carries a **Correction** (read it before
  citing). **(4)** `[[lessons-ledger#contrastive-update-is-read-noise-fragile]]` gains two refinements:
  `01`-elastic is the third confirmed-fragile substrate, with the wall at ≈10× the per-bond contrast and
  moving with β; and `08` shows the wall **converts into a matching requirement** — the general form is
  "a contrastive update subtracts two large, nearly equal physical quantities". **(5)**
  `[[lessons-ledger#noise-as-resource]]`: annealed read noise *helps* the two-read rule when started at
  ≈10× the contrast. **(6)** smaller refinements — `benchmark-adequacy-gate` (the parity-3 / ±1 task's
  symmetry can hide a rule's main error), `nudge-strength-is-task-scaled` (`lr = η` is not a matched
  step), `miracle-test-idiom` (the β² law; the sign of a zero is noise; relative verdicts need an absolute
  floor). **(7)** new pattern `[[pattern-catalog#foreclosure-hygiene]]`; three items added to
  `[[pattern-catalog#alignment-certification]]`. **(8)** `[[verdict-registry]]` has rows for `06`, `08`
  and `09` and a corrected `01` row; `[[hypotheses]]` H1/H2/H3/H4/H5 updated. **Prior (07 sweep,
  2026-07-15):** four contributions from `07`'s Phase 0/0b —
  **(1)** `[[lessons-ledger#gradient-flow-is-the-ep-license]]` gains two refinements: **gradient-flow
  licenses EP *rigor*, not read-noise robustness** (independent axes — `07` is gradient-flow yet fragile; do
  not infer tolerance from gradient-flow), and **the free-phase reference is what makes an EP update
  gradient-aligned, not "two reads"** (a single-read rule that keeps the free reference aligns ρ→1; a
  temporal/homeostatic baseline **anti-aligns** ρ=−0.14 — mis-directed, not merely weak). **(2)**
  `[[lessons-ledger#contrastive-update-is-read-noise-fragile]]`: the `01`/flow prediction graduates
  predicted → **TESTED by `07` → CONFIRMED-fragile**; H5 restated — fragility is substrate-dependent and
  not predicted by gradient-flow. **(3)** two **new pattern-catalog entries**:
  `[[pattern-catalog#alignment-certification]]` (the full ρ-measurement discipline: the β→0 keystone,
  **measure at init not convergence** — ρ of two near-zero vectors is meaningless — the network positive
  control, and the known-good-rule hard-abort guard) and `[[pattern-catalog#separation-metric-choice]]`
  (extreme-statistic separation for representability cliffs, noise-averaging class-mean gap for noise
  studies; wall locations are metric-dependent → **σ-multipliers are not commensurable across projects** —
  compare *side* + mechanism evidence, never magnitudes). **(4)** `[[hypotheses]]` **H4 sharpened**:
  directed aging learns only if the material **reconstructs the current free-phase state** — the diagnosed
  candidate is a fast/slow two-timescale medium. **Prior (05 noise sweep, 2026-06-23):** three cross-sibling methodological
  refinements harvested from `05`'s noise-study confounds — **(1)** `[[lessons-ledger#noise-as-resource]]`:
  the resource question is only askable where the *deterministic* substrate **already separates the task**
  (`05` perturbed a non-separating driven net → untested, not refuted); **test it on the strongest learner,
  not the most physically literal one.** **(2)** `[[lessons-ledger#contrastive-update-is-read-noise-fragile]]`
  gains an **EXCEPTION**: the *same* two-read mechanism, **opposite** severity on a gradient-flow chemical net
  (tolerates ~10× realistic noise) — the read-noise tax is **substrate-dependent**, not universal. **(3)**
  `[[lessons-ledger#foreclosure-can-be-a-budget-artifact]]` + `[[lessons-ledger#nudge-strength-is-task-scaled]]`:
  **a held-fixed *control* can manufacture the budget artifact too** — holding `η/β` fixed at a fixed epoch
  budget under-trained the low-β slices, so the verdict read un-converged baselines; **pair any "hold X fixed"
  control with a σ=0 convergence gate.** Plus a shared-AWS-hygiene refinement (the **AL2023 `forkserver` trap**:
  pin `mp.get_context("fork")` + make each grid cell failure-tolerant). **Prior (05 sweep, 2026-06-22):**
  headline lesson
  `[[lessons-ledger#gradient-flow-is-the-ep-license]]` — EP/coupled-learning's guarantee is **licensed by
  gradient-flow structure** (an energy/Lyapunov function the dynamics provably descend), not by being
  "chemical" or "physics-local": `05`'s energy net gives ρ=1.000 but its *driven* mass-action net gives
  ρ=−0.076 under the **same** EP recipe. A **third thing to certify** beyond the two-axis audit — *are the
  dynamics variational?* — because a clean-audit update on a non-gradient-flow substrate can still point the
  wrong way. Plus a `foreclosure-can-be-a-budget-artifact` refinement (the artifact can be a *harness* bug,
  not just budget) and `nudge-strength-is-task-scaled` (report the **effective lr `η/β`**). The `05`
  verdict-registry row graduates **design-only → PASS**. **New (seed sweep, 2026-06-22):** new lesson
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
  adapter over it (one open `RECONCILE`: migrate `01`'s callers vs keep the shim — kept this sweep).
  **`baselines` GRADUATED to Tier 1 (2026-06-22):** `02`'s two-ceiling `ceilings.py` is merged — the commons
  now has an explicit **two-ceiling menu**: `learnability_ceiling(inputs, labels)` (substrate-INDEPENDENT
  tanh-MLP — "is the task learnable at all?") and `representability_ceiling(network, task, method=, score=)`
  (L-BFGS-on-adjoint or gradient-free DE; MSE or two-sided separation — "can THIS substrate express it?",
  better-converged than `offline_train`'s plain GD). **Tier 2 provisional is now empty.** `tasks` graduated
  earlier (two-sided `separation` ≡ `self-assembly`'s). `harness.py` is the **only remaining stub** (its
  `baselines`/`ceilings` dependency is now resolved; it waits only on the verdict-driver layer — `05`'s +
  `self-assembly`'s drivers). **`energy.py` (05 sweep, 2026-06-22): the first gradient-flow substrate** (Tier
  1 canonical): an energy-based chemical net (replicator gradient flow on `F(x;w)`; dual-rail conserved-mass
  units; `coactivity = ∂F/∂w` local signal; `hopfield_net` builder; bundled `relax_ode` stiff-BDF seam,
  numpy+scipy only). 4 FD/keystone gates green. Port it for any energy/chemical learner, and the **two-ceiling
  menu** for any representability-vs-learnability question. **Elastic solver-seam fix (2026-12-24, from
  `01` @ `5b59004` / `cf28568` / `64c0ec8` / `e206ef0`):** `mechanical_solver.relax_mech` now reports the
  measured stability margin `info["min_eig"]`; new `mechanical_solver.settle()` (Levenberg–Marquardt-damped
  minimizer; never returns a saddle); `mechanical_learning.free_phase_mech(..., x_init=None, robust=True)`
  warm-starts, falls back to `settle()` and rejects non-minima; `train_mech` returns `rescues` and
  `min_eig_history`. Five tests ported with it. **Not** promoted (still in `01`, available for port with
  attribution): the continuous-target mechanical tasks + `verdict_b0*`, the converged ceiling
  `mech_ceiling`, the multi-start validator `experiment_b3.validate`, read-noise / anneal schedules, the
  Walsh `parity_analysis`, and the vectorized spring kernels (10–14× faster). **Added 2026-12-30:**
  `mechanical_solver.settle(..., floor_tol=None)` (opt-in; from `01` @ `0d4bc77`) and
  `baselines.representability_ceiling(..., scale_free=False, confirm_tol=None)` (opt-in; generalizes the
  arguments of `01`'s `mech_ceiling`). Both defaults are bit-identical to the previous functions, tested against
  frozen copies in `commons/tests/data/`. Also offered by `01` and **not** ported: `mech_ceiling`'s new
  arguments, `ceiling_saturated`, `device_protocol.py`, `device_learning.py`, `snap_device.py` and the
  resumable pool driver. Full suite **102✓**.
- **Hardware tier status** (`synthesis/hardware-paths.md`, new section, 2026-12-24) — a table of all four
  hardware-facing arms: what gates each has run, where it stands, and what a purchase would actually be.
  Short form: **nothing has been bought**; `06` stopped on its own verdict; `07` is redirected to a medium
  that does not exist yet; `08` has a purchase *licensed for characterization* (an inference-grade host,
  not an in-fabric learner); `09` is owned hardware waiting to be run. Three statements in Route A were
  out of date and are corrected there (FPAA access; "not rescuable by nudge strength or read averaging";
  "resolution is forgiving").
- **Hardware paths** (`synthesis/hardware-paths.md`) — a readiness assessment of which
  substrate has *earned* a physical build, plus two concrete routes (a floating-gate **FPAA**
  for the coupled-learning conductance net; a **3D-printed flow network**) and the
  **compliant-mechanism** upgrade: nonlinear compliant channels (Starling resistor) as a
  *printable* monotonicity-wall escape that could learn by **directed aging** (`[[hypotheses]]` H4).
  **Route B updated (07 Phase 0/0b, 2026-06-29):** do **NOT** print the naive two-read flow rule (it
  forecloses below realistic read noise); single-read robustness is real but only off-array so far; the
  in-fabric direction is a **fast/slow two-timescale medium** that physically reconstructs the free-phase
  reference each step.

## Seed status (`co-located-ionic-computing`, formerly `self-assembly`) — Stage 2a RESOLVED · Stage 2b interim
*(2026-12-26: the seed brought its docs current and added a reproducibility caveat. The Stage 2b numbers
below came from scripts that were never committed, so read them as **reported, not reproduced**; a committed
alignment runner comes before the convergence capstone. No new results. The repo is at
`../co-located-ionic-computing`, still on branch `phase2b-stage2b`.)*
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
- **Everyone whose offline ceiling uses L-BFGS-B, and anyone who ported `representability_ceiling` (`07` has a
  copy) — new 2026-12-30:** check the size of your raw loss. Below about 1 the optimizer's stopping tolerances
  are absolute, and it can report convergence without moving. That is a false negative on representability.
  Re-port and pass `scale_free=True` (and `confirm_tol=` before you record a negative), or normalize the task.
  See the Extension under `[[lessons-ledger#foreclosure-can-be-a-budget-artifact]]`.
- **Everyone comparing a local rule with "matched-budget" descent — new 2026-12-30:** measure the size ratio of
  the two updates at init and set the control's rate from it. `lr = η` was about sixteen times too hot on
  `01`'s small device, and the control diverged. `[[lessons-ledger#a-matched-control-must-match-the-step]]`.
- **Anyone training a substrate with more than one equilibrium (`01`, `03`, `07`, any compliant build) — new
  2026-12-30:** a PASS needs an order-independence check along input sequences; a cold start is not a reset.
  `[[lessons-ledger#order-independence-needs-its-own-validator]]`.
- **Anyone adding an opt-in argument to a solver or an optimizer — new 2026-12-30:** "the default path is
  unchanged" is a claim about the old code. Keep a frozen copy and compare in one process
  (`commons/tests/data/` is the worked example).
  `[[lessons-ledger#default-path-unchanged-is-tested-against-old-code]]`.
- **Everyone who ported the elastic trio (`spring_network` / `mechanical_solver` / `mechanical_learning`)
  before 2026-12-24:** re-port. The earlier version counts cold-start Newton failures as buckling, which
  can manufacture a "multistability" finding on a lattice that is monostable. After re-porting, any
  instability count you recorded should be re-run. See `[[lessons-ledger#stability-is-measured-not-inferred]]`.
- **Everyone about to record a FORECLOSE (or a PASS that rests on one):** walk
  `[[pattern-catalog#foreclosure-hygiene]]` first — eight checks, each one a mistake a sibling actually made
  and caught.
- **Every hardware arm (`06`–`09`):** a Phase-0 PASS licenses running Phase 1 and nothing more. Test the
  **full stack**, on training *and* inference paths, over a **device population**; and when you name a
  binding non-ideality, include the clean corner in the control. See
  `[[lessons-ledger#non-idealities-interact]]`. When you characterize a real device, measure **how much
  read noise is shared between two reads one free/nudged interval apart** — a single-read σ does not
  answer it, and the unshared fraction is what a contrastive rule pays for.
- **Anyone piloting a new update rule on parity-3 with ±1 inputs (`02`, `06`, `08`):** check the parity of
  your rule's signal and of its dominant error under the task's negation symmetry before trusting an
  apparent immunity — `[[lessons-ledger#benchmark-adequacy-gate]]`.
- **`01`:** your Experiment C handoff is merged (2026-12-30), reviewed against your source at `787086d`, and
  your flagged questions are resolved in the ledger. Two things come back to you. (a) Your suspicion about
  the commons ceiling was right; it is fixed as an opt-in. (b) Checking your matched-step flag turned up one
  of your own cells: `verdict_b0`'s PASS bar is matched-budget descent at lr = η, the size ratio on that
  lattice was 0.66, and B0-amplify is AMBIGUOUS on one seed that trails descent by 2.6×. A ratio-matched
  control might change that cell. Whether to re-run it is yours to decide. Still open from before, if you
  want it canonical: a handoff for the B0 machinery (continuous-target tasks, `mech_ceiling`,
  `experiment_b3.validate`, the vectorized kernels) and now the device protocol.
- **`06`:** harvested (Phase 0 PASS · Phase 1 FORECLOSE). Your `README.md` status line still says Phase 0
  is pending — update it on your side. Whether the project ends at the foreclosure or gets the
  pre-selected / read-averaged follow-up is an owner decision that has not been made; do not start the
  follow-up without a new frozen verdict.
- **`08`:** harvested (Phases 0, 1, 1b, 1c, 1d). Nothing to adopt. Your own next steps as your findings
  state them: Phase 1d on the differential-pair write model (fresh seeds, its own pre-registration), and
  the circuit question (can a per-synapse integrator hold ~3e-4 phase matching?). The purchase waits on the
  owner: budget ratification and the vendor inquiry.
- **`09`:** harvested as built and unrun (2026-12-30). You are still the one arm that can produce a
  *measured* number with no purchase and no new theory; the first one now waits on the circuit-redesign
  decision, which is the owner's. Per your own spec, no verdict run before that is settled. When you report,
  give the non-ideality budget as a stack with interactions, not a per-factor list, and stage a handoff at
  the first bench verdict.
- **`03`:** your H5 and noise-kind studies are read and recorded as **pending**. Nothing in the commons cites
  them as results while `feat/h5-read-noise` is unmerged and the owner's review is outstanding. When it
  merges, stage a promotion-branch handoff: it answers the commons' open H5 item for `03` and narrows
  `noise-as-resource`.
- **`02`:** two notes. Scope "~4-bit suffices" to isolated, clean-training conditions (`06` finds only
  5-bit devices pass under the full stack). And there is an unreconciled tension with `08`: you saw the
  nudge's noise rescue saturate near β ≈ 0.5, `08` passes at β = 3–20 with per-synapse averaging on the
  floating-gate nominal. A β sweep above 1 with averaging on your default device would settle it.
- **`07`:** `08`'s redirect — a strong nudge with per-edge averaging — is a two-read candidate your Phase
  0b did not include; it is cheap to try against your flow rule in sim before investing in the
  two-timescale medium (expect it to trade the read-noise wall for a matching requirement). `01`'s elastic
  result gives the compliant route a first budget: read noise of order the per-bond nudge contrast.
- **Everyone:** record the audit on **two axes** — *(gradient source) × (write
  mechanism)* — per `[[lessons-ledger#audit-is-two-axis]]`. The **canonical two-axis recorder now lives in
  `commons/audit.py`** (`Audit` + `is_physical`); port it from there. A physical gradient + electronic write
  is *inference*, not learning.
- **Everyone with a PASS (`02`, `03`, `04`, `05`):** qualify it by regime and report which
  non-ideality binds — `[[lessons-ledger#idealized-pass-is-not-realistic-pass]]`.
- **Every two-phase / coupled-learning project (`01`–`05`):** before trusting a local contrastive update as
  *the gradient* (not merely correlated with it), confirm the relaxation **descends an energy/Lyapunov
  function** — EP rigor is licensed by **gradient-flow structure**, not by a clean audit. A *driven* /
  non-variational steady state (sustained source, non-reciprocal coupling) voids the guarantee even at 100%
  physics-local (`05`'s driven net: ρ=−0.076 vs the energy net's ρ=1.000). If "driven," **measure** the
  alignment across the drive sweep and report it as a heuristic — never assert it. See
  `[[lessons-ledger#gradient-flow-is-the-ep-license]]`.
- **Every two-phase/contrastive project (`03`, `04` — `05` has done this; `01`'s flow rule now TESTED by
  `07`):** before claiming a *hardware-realistic* co-located PASS, **sweep read noise in the training
  relaxations** (not just at the final readout). If the update subtracts two physical reads (free−nudged), a
  clean-training PASS may not transfer. The verdict is **substrate-dependent** — three data points now:
  `02` foreclosed ~100× *below* realistic, `05`'s chemical rule leans *tolerant* (~10× above, with a
  convergence confound), and `07`'s flow rule foreclosed *below* realistic (**CONFIRMED-fragile**). The
  fragile side is the norm so far, and **gradient-flow does not predict the side** (`07` is gradient-flow
  yet fragile). **Caveat:** the σ-multipliers are **not commensurable** across projects (wall locations are
  metric-dependent — `[[pattern-catalog#separation-metric-choice]]`); compare which *side*, plus the
  metric-independent mechanism evidence (independent-vs-common-mode gap, β-scaling). **Run it on your own
  substrate.** See `[[lessons-ledger#contrastive-update-is-read-noise-fragile]]` + `[[hypotheses]]` H5.
- **Everyone with a network alignment check (`02`, `04`, future `01`/`03`/`05`):** before recording a
  *network*-level alignment FORECLOSE, run a **positive control** — the same update rule on a linear/known-good
  net — and confirm `cp/β → ∇L` (sign-match→1, ρ→1) as β→0. A single-cell ρ≈1 does **not** certify the
  network: indexing / credit-assignment / polarity bugs only manifest at multi-edge scale (the seed found
  two). A failed control localizes the bug to the harness, not the physics. **Two `07` refinements
  (2026-06-29):** measure the alignment ρ **at init, never at convergence** (at a loss minimum both Δw and
  ∇L → 0, so ρ is meaningless — `07` caught a spurious 1.0→0 "misalignment" this way); and when comparing a
  *new* rule against a known-good one in a shared harness, make the known-good rule a **hard-abort
  integrity gate**. The full measurement discipline is now collected in
  `[[pattern-catalog#alignment-certification]]`. See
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
- **`05`:** **implementation complete (M0–M4) — PASS; both open noise items now TESTED (2026-06-23).** The
  energy-based chemical net learns by chemical EP, 100% physics-local (keystone ρ=1.000 as β→0); **XOR +
  parity-3 both learned** (sep +1.983 / +1.935), co-equal with the offline ceilings (+1.996 / +1.890
  REPRESENTABLE); **autocatalysis = BOUNDARY**. Your `energy.py` substrate is **promoted to `commons/` (Tier
  1)**. **The "predicted but UNTESTED" tail is now closed:** **H5** (read noise in the training relaxations) =
  **AMBIGUOUS leaning EXCEPTION** — your gradient-flow rule *tolerates* ~10× realistic read noise (the opposite
  of `02`); **reaction-stochasticity-as-resource** = **FLAT but untested-by-confound** (R10: the driven net
  has no separating operating point — the clean re-test is molecular noise on the *energy* net, which does
  separate). Two open follow-ups *if you want clean verdicts* (both optional — the as-run results are valid
  findings): (1) re-run C with **epochs scaled per β** (not a fixed budget) so the low-β slices converge,
  sharpening EXCEPTION vs CONFIRMED; (2) run D's **chemical-Langevin noise on the energy substrate**. The
  *chemical coupled-learning rule* + driver remain deliberately **not** promoted (await the
  `commons/coupled_learning` generalize-vs-split decision); the **Gillespie SSA** is advertised below as
  available-for-port pending a `crn.py` decision.
- **`07`:** **both Phase-0/0b handoffs are merged — no outstanding adoptions.** Your own open items are the
  diagnosed next experiment — an **in-fabric free-phase reconstruction** (the fast/slow two-timescale
  medium, H4) — and the **Phase-1 device-noise measurement** that de-provisionalizes the σ_realistic
  operating point (and with it both provisional FORECLOSEs).
- **Hardware — `01` (flow + elastic):** two leads earned by your Experiment-A PASS — a
  floating-gate **FPAA** to run the coupled-learning conductance net in analog (keep the
  per-edge update *in the fabric*, not the controller), and a **3D-printed flow network** with
  a **compliant** upgrade: nonlinear compliant channels could escape the monotonicity wall and
  learn by **directed aging** (squarely your Experiment-B / elastic territory). **Status (2026-06-29):
  the printed-flow lead is being executed by `07` (your hardware-transfer arm), and its Phase-0 sim gate
  REDIRECTED it** — your flow/resistor two-read rule is read-noise-fragile (H5 CONFIRMED on flow; that
  sweep is done, nothing for you to run there), so the naive rule will **not** be printed; the diagnosed
  in-fabric direction is a **fast/slow two-timescale** directed-aging medium (H4). See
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
  `coupled_learning` + the elastic trio), the **two-axis `audit.py`**, the **two-ceiling `baselines`**
  (`learnability_ceiling` / `representability_ceiling`), `tasks`, and the gradient-flow **`energy.py`** are all
  **Tier 1 canonical** in `commons/` on `master` — port from there, not from `01`/`02`/`04`/`05` directly.
  **Tier 2 (provisional) is empty;** `harness.py` is the only remaining stub (awaits the verdict-driver layer).
- **Available-for-port (not yet in `commons/`):** `05`'s **exact Gillespie SSA** (`gillespie.py`, ~53 LOC) —
  the portfolio's **first stochastic-CRN simulator** (validated: mean→deterministic as Ω→∞, fluctuations
  ∝1/√Ω, integer conservation). **Deferred this sweep** because it depends on `05/crn.py` and `commons/` has
  no mass-action engine yet — promotion needs either a new `commons/crn.py` *or* a generic
  `(stoichiometry, propensity)` interface decoupled from it (the open `RECONCILE(00-agent)`). Any sibling
  needing exact stochastic CRN dynamics can port it from `05 @2c232fb` now (with attribution).

## How to wire your repo into the bulletin (one-time, per sibling)
Paste this pointer into your project's `README.md` or session-start notes:

> **Commons:** before starting work, read
> `../00-shared-harness/BULLETIN.md` and `../00-shared-harness/synthesis/glossary.md`.
> Report reusable findings/modules so the commons can harvest them.
