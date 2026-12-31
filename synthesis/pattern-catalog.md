# Pattern Catalog

Recurring mechanisms abstracted across substrates.

## the-audit-question
*Who computes the update?* Every project must state, per weight change, whether the
substrate's own physics produced it (`physics-local`) or a CPU optimizer did
(`offline-gradient`, allowed only as a baseline). See [[glossary]].
**Two axes (2026-06-19 sweep):** record *(gradient/error source) × (weight-write
mechanism)* separately — a physical gradient with an electronic write is *inference*,
not co-located learning. See [[lessons-ledger#audit-is-two-axis]].
**The axis can flip the verdict (`02`, 2026-06-21):** the gradient-source axis is not just bookkeeping —
under realistic *training* read noise `02`'s fully-co-located (on-array contrast) rule **FORECLOSES** while
the half-co-located (off-array gradient sign) rule **PASSes** the same task; co-location and read-noise
robustness trade off. See [[lessons-ledger#contrastive-update-is-read-noise-fragile]].
**A third thing to certify (`05`, 2026-06-22):** audit-purity is *necessary, not sufficient* for gradient
*correctness*. A 100%-physics-local update on a **non-gradient-flow** substrate (a *driven* / non-variational
steady state) can be perfectly audit-pure yet point the wrong way (`05`'s driven net: ρ=−0.076 vs the energy
net's ρ=1.000). Beyond *(error-source) × (write-mechanism)*, ask: **do the dynamics descend a Lyapunov
function?** See [[lessons-ledger#gradient-flow-is-the-ep-license]].

## two-phase-contrastive-family
One family underlies the learning rules: clamp/observe a free state, perturb toward
a target, update from the *local difference*. Instances: coupled learning (01),
contrastive divergence (03), in-situ adjoint (02/04), chemical feedback (05). All
are equilibrium-propagation-flavored and local.
**Confirmed (sweep):** running in `03` (CD, with an exact-gradient keystone test), `04`
(medium-contrastive + in-situ adjoint), and `02` (Manhattan; eqprop planned). `03`/`04`
enforce *physical subtraction* — the free−nudged contrast is netted by the physics, never
formed on the CPU. `01` confirms the rule **equals the true gradient** as β→0 on *both* a linear resistor
(Exp A) and a **nonlinear elastic** substrate (Exp B) — the equilibrium-propagation limit holds across
media, independent of whether the task is learnable there.
**Network-scale + the positive-control discipline (seed Stage 2b, 2026-06-22):** the seed's dual-role ionic
rule confirms the EqProp limit at *network* scale too — the contrastive signal tracks ∇L to **ρ→+1.0000**
on a *linear-net positive control*, and the emergent `relax2` rule tracks its direction (sign-match
0.90–1.00). The scaling showed a single-cell ρ=1.000 is **necessary, not sufficient**: a network alignment
FORECLOSE must be checked against that positive control (the same rule on a linear net) — two harness bugs
faked a foreclosure until the control exposed them. See [[lessons-ledger#network-foreclose-needs-a-positive-control]].
**Mechanical, at network scale (`01` B0, 2026-11-06):** the elastic rule now has its own positive control —
it learns mechanical allostery (attenuate / amplify / invert) on a 4×4 lattice, 100% physics-local,
including a sign inversion that needs pre-stress. The family's instances with a network-scale learning
result are now resistor/flow (`01`-A), elastic (`01`-B0), spins (`03`), optical medium (`04`), chemical
energy net (`05`), and memristive (`02`, clean training).
**What every instance shares, stated once (`08`, 2026-12-18):** the update subtracts two large, nearly
equal physical quantities. It fails on whatever does not cancel between them — independent read noise, or
a gain/offset mismatch between the two phases. See [[lessons-ledger#contrastive-update-is-read-noise-fragile]].

## alignment-certification
How to certify that a local rule's update *is* the gradient — the measurement discipline
behind every keystone/`miracle-test` claim, assembled from four sweeps' worth of caught
artifacts:
1. **The core test** — ρ(Δw_rule, −∂L/∂w) → 1 as β→0 against an exact/adjoint gradient
   ([[lessons-ledger#miracle-test-idiom]]). Necessary context: the guarantee is *licensed by
   gradient-flow structure* — on a driven/non-variational substrate, measure, never assert
   ([[lessons-ledger#gradient-flow-is-the-ep-license]]).
2. **Measure ρ at INIT, not at convergence (`07` Phase 0b, 2026-06-29).** At a loss minimum
   *both* Δw and ∂L/∂w → 0, so Pearson ρ of two near-zero vectors is meaningless (it can read
   anything in [−1,1] — `07` saw a known-good rule's ρ decay 1.0 → 0 with training, a spurious
   "misalignment"). Evaluate the rule's first clean update at the init weights (or any state
   with a substantial gradient), restoring state so Δw and ∂L/∂w are taken at the same point.
   Alignment is a *rule-direction* property — measure it where the signal is large.
3. **At network scale, add a positive control (seed Stage 2b, 2026-06-22).** A single-cell
   ρ≈1 is necessary, not sufficient — run the same rule on a linear/known-good net and require
   ρ→1 there before believing any network-level FORECLOSE
   ([[lessons-ledger#network-foreclose-needs-a-positive-control]]).
4. **When comparing rules in a shared harness, gate on the known-good rule (`07` Phase 0b).**
   Re-run the established PASS rule first and **hard-abort** the whole comparison if it fails
   its σ=0 learning+alignment gate — a vendoring/port bug must not masquerade as a foreclosure
   of the new rule (the positive control applied to the negative control).
5. **Check the slope, not just the value (`01` A2, 2026-11-06).** On a linear net the deviation
   follows **1 − ρ ∝ β²** (measured β^2.00 over six decades). A keystone that reports the exponent is a
   stronger certificate than one that reports "ρ ≈ 1" at a single β.
6. **Score sign-match only where there is a gradient (`01` A2).** Components whose true gradient is
   exactly zero (symmetric lattices have them) get a sign from second-order terms — noise. Use a
   significant-component sign-match (|grad| above a small fraction of the maximum) beside the all-edge one.
7. **Report the step ratio beside any local-vs-GD comparison (`01`, 2026-11-08).** `|Δθ_local| / |η∇L|`
   at init is substrate-dependent (≈1.7–2.0 on the resistor net, 0.66 on the elastic lattice); "lr = η" is
   not a matched step ([[lessons-ledger#nudge-strength-is-task-scaled]]). On `01`'s snap device at small
   deformation the ratio is 0.06, and the nominal-rate control diverged while descent at the matched rate
   learned as well as the rule ([[lessons-ledger#a-matched-control-must-match-the-step]]).
What the certification buys: `07`'s four-rule redirect could attribute an anti-alignment
(ρ=−0.14) to the *rule's missing free-phase reference* — not to the harness, the task, or
convergence — because 2–4 excluded every other suspect.

## maximum-principle-wall
Passive, monotone substrates obey a maximum principle → output monotone in every
input → cannot do parity. **Escape routes:** signed/non-monotone by construction
(03 spins, 04 amplitudes, 05 kinetics); differential pair (02); or demonstrate the
mechanism on a friendly, representable task instead (01).
**Sweep refinement (`02`):** a differential pair with an *even* read-nonlinearity makes
the readout an **odd** function of the input → only **negation-antisymmetric** tasks
(parity qualifies) are separable — a provable, topology-level pre-check before any
training. Every escape project that ran (`02`/`03`/`04`) cleared representability.
**`01`-B refinement (elastic escape FORECLOSED; mechanism corrected 2026-11-06):** the signed/non-monotone
*elastic* network did **not** clear the wall — an expressivity-vs-multistability **pincer**: the stable
regime can't represent parity (confirmed budget-robust), and where the parity channel is large the
landscape is multi-welled, so the rule's separation is hysteretic basin selection rather than a property of
the lattice (measured by multi-start minimization; the original "the lattice buckles and the rule breaks"
evidence was a solver artifact). Signed state alone is insufficient; the escape must be non-monotone
*without* a multistability penalty (→ `03` spins). See [[lessons-ledger#expressivity-multistability-pincer]].
**Scope narrowed (`01` Experiment C, 2026-12-26; merged 2026-12-30):** "the elastic network did not clear the
wall" is a statement about `01`-B's 4×4 triangulated lattice with a corner readout, under the optimizers tried.
A 9-node spring device with one pre-compressed truss is passive, has one equilibrium per input, and separates
parity-3; the local rule learns it, including inside B's deformation range. So an elastic escape exists when
the non-monotone element is built in. Not shown: a lattice finding such an element, or learning without a
supplied topology. See the second Correction under [[lessons-ledger#expressivity-multistability-pincer]].
**Seed refinement (Stage 2b, 2026-06-22):** even a *monotone* task is not automatically representable —
linearly-separable ones are (majority, SNR ~2000) but *gate-requiring* (not-linearly-separable) monotone
tasks foreclose on **read-nonlinearity strength** (an expressivity limit distinct from the dynamic-range
wall; widening the weight box doesn't help). See [[lessons-ledger#parity-wall-is-passivity-not-co-location]].

## noise-as-resource
Stochasticity can aid learning — but the role matters: a *resource for computation* can
be a *tax on the learning signal* (`03` sweep). **Located in `02` (2026-06-21):** write noise *helps*
(a dither), readout noise is tolerated, but read noise inside a **two-read contrastive** training relaxation
is a catastrophic tax — it forecloses the fully-co-located rule ~100× below realistic levels while the
half-co-located (one-read) rule is unharmed. **Resolved in `03` (2026-06-22):** the learning-signal tax is the
*hot* schedule (a gentle anneal removes it — 20/20); at the frustrated / low-capacity edge the **same** sampler
*helps* (deterministic mean-field 3/12 vs stochastic gentle-p-bit 12/12 = **NOISE-HELPS**); but the advantage
is **bounded — it does not scale with k** (**ADVANTAGE-FLAT**; frustrated-edge gaps +0.30/−0.06/+0.09 over
k=3/4/5). Noise-as-resource is real but a *frustration-edge* effect, not a difficulty-scaling lever.
**In the two-read update itself (`01`, 2026-11-08):** annealed *read* noise started at ≈10× the per-bond
contrast ends 4–8× below the clean run on an elastic lattice; started at ≈27× it hurts, and held constant it
is a tax. The scale that matters is the noise relative to the **contrast**. So the same three regimes `03`
found — tax, removable by schedule, resource — now appear in a second substrate and a second noise role. See
[[lessons-ledger#noise-as-resource]], [[lessons-ledger#foreclosure-can-be-a-budget-artifact]],
[[lessons-ledger#contrastive-update-is-read-noise-fragile]].

## separation-metric-choice
The portfolio's standard task score — **two-sided separation** (an *extreme* statistic:
worst-case margin between the two classes, `commons/tasks.py`) — is the right cliff-detector
for *representability* questions. But under **measurement noise the extreme statistic is
itself noise-sensitive**: one bad draw drags the min/max, so a noise study scored by it
conflates the substrate's fragility with the metric's. `07` (2026-06-29) hit this exactly —
its pre-registered extreme-statistic task *failed its own σ=0 positive control*, and was
refined to a noise-averaging **class-mean gap** (mean class difference / noise floor), which
cleared the gate and carried the verdict. The pattern:
- **Representability / expressivity cliffs** → extreme-statistic separation (a worst-case
  guarantee is the point).
- **Noise studies / SNR-vs-σ walls** → a noise-averaging statistic (class-mean gap), or
  report both.
- **Consequence — wall locations are metric-dependent, so cross-project σ-multipliers are
  NOT commensurable** (`02` ~100× below realistic, `05` ~10× above, `07` ~5× below — three
  different metrics). Compare *which side* of realistic each substrate lands on, plus
  metric-independent mechanism evidence (independent-vs-common-mode gap, β-scaling), never
  the raw multipliers. See [[lessons-ledger#contrastive-update-is-read-noise-fragile]],
  [[hypotheses]] H5.

## foreclosure-hygiene
"Foreclosure is a valid outcome" is only true of a foreclosure that was reading the substrate. The sweeps
so far have repeatedly caught a verdict reading the **measurement apparatus** instead — each time on a
different part of it.
Before recording a FORECLOSE (or a PASS that rests on one), walk the list:
1. **The offline ceiling was budget-saturated.** Scale its budget with problem size and show the plateau;
   report a graded metric beside the strict cliff (`03`; [[lessons-ledger#foreclosure-can-be-a-budget-artifact]]).
   An optimizer's "converged" message is not the plateau: compare the raw loss with the optimizer's absolute
   tolerances and restart from the best point until a restart stops helping (`01` Experiment C; the commons
   ceiling takes `scale_free=` and `confirm_tol=` since 2026-12-30).
2. **The ceiling and its scoring are failure-tolerant end to end**, and the relaxation horizon matches
   the slowest mode (`05`; same lesson).
3. **Any "hold X fixed" control has a convergence gate** — the σ = 0 / noise-free baseline must clear the
   bar at every swept point (`05`; [[lessons-ledger#nudge-strength-is-task-scaled]]).
4. **The learning apparatus passes a positive control** — the same rule on a known-good net, and the
   known-good rule as a hard-abort gate in any comparison (seed, `07`;
   [[lessons-ledger#network-foreclose-needs-a-positive-control]]). Run it before the hard task (`01` ran
   its elastic control five months after foreclosing parity).
5. **A solver failure is not an instability.** Warm-start, fall back to a damped minimizer, count rescues
   separately, and measure the stability margin; validate a positive result on a multi-basin substrate
   from independent starts (`01`; [[lessons-ledger#stability-is-measured-not-inferred]]). For a PASS on such a
   substrate, also drive the device along input sequences: a cold start is not a reset, and
   order-independence needs its own validator (`01` Experiment C;
   [[lessons-ledger#a-cold-start-is-not-a-reset]], [[lessons-ledger#order-independence-needs-its-own-validator]]).
6. **The attribution has a clean corner.** Naming the binding non-ideality needs a factorial control that
   includes σ = 0; and a *transfer* verdict needs the full stack, both axes, over a device population
   (`06`, `08`; [[lessons-ledger#non-idealities-interact]]).
7. **The metric suits the question** — extreme-statistic separation for representability cliffs, a
   noise-averaging statistic for noise studies ([[pattern-catalog#separation-metric-choice]]) — **and the
   task does not hide the rule's main error by symmetry** (`08`;
   [[lessons-ledger#benchmark-adequacy-gate]]).
8. **A matched control matches the step, not the nominal rate.** Measure the size ratio of the local update
   to the gradient at init and set the descent control's rate from it. A control that fails at lr = η reads
   as "the rule beats descent" and may only mean the control was run too hot, by a factor of about sixteen on `01`'s small device (`01`
   Experiment C;
   [[lessons-ledger#a-matched-control-must-match-the-step]]).
The pattern behind the list: every one of these was found because a result looked wrong *and someone ran
the control anyway*. Two of them (`01`'s solver seam, `08`'s attribution) were corrected by the sibling
that made the error, in its own findings, with the original kept on record.

## port-dont-import
Each project is an independent repo; shared code is copied + adapted with
attribution, never cross-repo-imported. Keeps every project self-contained.
