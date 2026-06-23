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

## maximum-principle-wall
Passive, monotone substrates obey a maximum principle → output monotone in every
input → cannot do parity. **Escape routes:** signed/non-monotone by construction
(03 spins, 04 amplitudes, 05 kinetics); differential pair (02); or demonstrate the
mechanism on a friendly, representable task instead (01).
**Sweep refinement (`02`):** a differential pair with an *even* read-nonlinearity makes
the readout an **odd** function of the input → only **negation-antisymmetric** tasks
(parity qualifies) are separable — a provable, topology-level pre-check before any
training. Every escape project that ran (`02`/`03`/`04`) cleared representability.
**`01`-B refinement (elastic escape FORECLOSED):** the signed/non-monotone *elastic* network did **not**
clear the wall — an expressivity-vs-multistability **pincer** (the expressive regime buckles; the stable
regime can't represent parity). Signed state alone is insufficient; the escape must be non-monotone
*without* a multistability penalty (→ `03` spins). See [[lessons-ledger#expressivity-multistability-pincer]].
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
k=3/4/5). Noise-as-resource is real but a *frustration-edge* effect, not a difficulty-scaling lever. See
[[lessons-ledger#noise-as-resource]], [[lessons-ledger#foreclosure-can-be-a-budget-artifact]],
[[lessons-ledger#contrastive-update-is-read-noise-fragile]].

## port-dont-import
Each project is an independent repo; shared code is copied + adapted with
attribution, never cross-repo-imported. Keeps every project self-contained.
