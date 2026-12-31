# Verdict Registry

The portfolio scoreboard. Each project pre-registers PASS / BOUNDARY / FORECLOSE
conditions; this table tracks them and their resolution. Status is one of
`initializing` / `in-progress` / `design-only` / `PENDING` / `PASS` / `AMBIGUOUS` /
`BOUNDARY` / `FORECLOSE` (a verdict may be *theorem*-backed or *empirical*, and is
qualified by the non-ideality regime it holds in).

| Project | Task | PASS condition | BOUNDARY / FORECLOSE condition | Status |
|---|---|---|---|---|
| **seed · self-assembly** (co-located ionic) | parity-3 (dual-role ionic net) | a passive dual-role network learns parity-3 | passive monotone single-rail forecloses (maximum-principle *theorem*); signed/differential rescue sat at a cusp, 6× dynamic range inert | **FORECLOSE** single-rail (theorem) · differential **BOUNDARY** (12,960-pt sweep: best feasible SNR 1.39 < 3; larger separations volatile-only; binding = non-volatility) · **+ Stage 2b** network *learnability*: alignment **DEMONSTRATED** (the emergent rule tracks ∇L at *network* scale; two artifacts faked a foreclosure), convergence **DEFERRED** — see the 2026-06-22 note. *The Stage 2b numbers are **reported, not reproduced** (the seed's own caveat, 2026-12-26) — see the 2026-12-30 note* |
| 01 coupled-learning-networks | A: allostery + regression · B: parity-3 (elastic) | local rule ≤ baseline AND grad-alignment → true gradient as β→0 | B: signed elastic state can't separate parity / multistability breaks the two-phase rule | **A: PASS** (resistor coupled-learning, 100% physics-local, ρ→1 as β→0). **A2 (2026-11-06):** the β-law measured, 1 − ρ ∝ β^2.00 over six decades; the Hagen–Poiseuille (flow) form **PASS** on both tasks. **B: FORECLOSE-REPRESENTABILITY at d ≤ 0.2 · MULTISTABLE-HYSTERETIC at d ≥ 0.3** (elastic parity-3; **corrected 2026-11-06** — the June "multistability" evidence was a solver artifact. **B2** confirms the representability leg is not a budget/objective artifact: negative separation in all 42 offline optima. **B3** measures the second leg: where the parity channel is large the lattice is multi-welled and the rule's separation is basin selection, not a lattice property. No deformation yields PASS-ROBUST; mechanism sound, substrate can't host parity → escalate to `03`. *Scope narrowed 2026-12-26: "substrate" here is the 4×4 triangulated lattice with a corner readout, under the optimizers tried, not spring media in general — see the Experiment C row*). **B0 (2026-11-06): attenuate PASS · amplify AMBIGUOUS · invert PASS** — mechanical allostery learned at network scale, 100% physics-local; the elastic medium's positive control. **B0-noise: H5-MECHANISM-CONFIRMED** (independent-read wall at σ = 1e-3 / 1e-2 for β = 0.05 / 0.2; common-mode none). **B0-anneal (2026-11-08): NOISE-HELPS at β = 0.05 · NOISE-HURTS at β = 0.2.** See the 2026-12-24 note below |
| 01 coupled-learning-networks — Experiment C, Arm 1 (*staged by `01` 2026-12-26; reviewed and merged 2026-12-30*) | parity-3 on a 9-node snap-truss spring device, d = 0.6, three starting families, seeds 0–4; XOR secondary | per start: every seed has an order-independent two-sided separation ≥ 3× the 1e-3 readout floor, and the audit is physical | two or more INVALID seeds give AMBIGUOUS; FORECLOSE-RULE / UNREACHED-BY-DESCENT need every valid seed NONE | **parity-3, one device, inputs in sequence (headline): PASS from the blank start (5/5) · PASS from the over-compressed start (5/5)**, separation +0.030 to +0.034, 100% physics-local · **AMBIGUOUS** from the bistable soft-driver start (3 PASS, 1 NONE, 1 INVALID). One private copy per input (comparison): PASS · PASS · AMBIGUOUS (4 PASS, 1 NONE). XOR (secondary): PASS (5/5) · PASS (5/5) · AMBIGUOUS (1 PASS, 4 NONE). **The owner signed off the design and verdict tables as run on 2026-12-26, after the results were known.** **Stage 4 (2026-12-26, run once, 5 new seeds, half the step): PASS · PASS (5/5 each), no error transient in 20 runs. Stages 5–7 (2026-12-26, run once, 5 new seeds): the same task at small deformation, d = 0.134: PASS from the blank start (5/5) · PASS from the over-compressed start (5/5), separation +0.0058 to +0.0078.** See the `01` Experiment C note below |
| 02 memristive-crossbar | parity-3 | differential crossbar + in-situ rule learns above device floor | only with unrealizable device range/linearity | **PASS** (St2 *half*-co-located Manhattan: sep 0.126, 10/10, SNR 24.5×; St4 / **V#3** *fully* co-located eqprop also PASS, sep 0.092, clean training). Binder = **conductance quantization** (St3 / V#2); refined: **ν→0 pulse co-design relaxes the wall ~6-bit→~4-bit**, hard placement floor ~3-bit (St3.x). **V#4 / St5 — DIVERGENCE:** under *noisy training* the fully-co-located rule **FORECLOSES** ~100× below realistic read noise (the contrastive *two-read* update is read-noise-fragile); the half-co-located rule stays robust — first case where the audit's gradient-source axis flips the verdict |
| 03 energy-based-ising | parity-3 | relaxation solves parity AND a physical rule learns couplings | computes (hand-set J) but no physical rule learns them | **PASS** (mean-field, fully physics-local CD: 8/8, matches offline, 100% physics-local). **p-bit noise arc RESOLVED (2026-06-22):** the prior "soft boundary" was the *hot* schedule — a **gentle** anneal closes it (**20/20**); at the **frustrated edge** noise *helps* (mean-field 3/12 vs gentle-p-bit 12/12 @ parity-3 H=3 = **NOISE-HELPS**); but the advantage is **ADVANTAGE-FLAT** — it does **not** grow with k (edge gaps +0.30/−0.06/+0.09 over k=3/4/5; at k=4 mean-field wins). Every learner run 100% physics-local. See [[lessons-ledger#noise-as-resource]], [[lessons-ledger#foreclosure-can-be-a-budget-artifact]]. *Pending on an unmerged branch (2026-12-25): an H5 read-noise sweep and a re-examination of NOISE-HELPS — see the 2026-12-30 note* |
| 04 photonic-mzi-mesh | unitary-fit / regression / parity2 | in-situ/medium-driven rule trains; update on-chip-realizable | computes well but training needs CPU gradients | **PASS** (parity2, co-located medium) · **AMBIGUOUS** (field-readout tasks) · in-situ-adjoint arm = **BOUNDARY** (inference, not learner). **(2026-06-21 refinement, cross-N {4,6,8} AWS sweep):** the field-readout AMBIGUOUS is a **device-parameter limit, not fundamental** — the binding non-ideality is **passive decay** (`TAU_DECAY`), increasingly so as N grows; an honest relief (longer hold time, + index headroom at small N) recovers both field tasks to PASS through the *frozen* `verdict.classify`, every run `(optical, physical-medium)`-pure. By N=8 *decay relief alone* (`TAU_DECAY ≳ 1e4`) suffices. parity2's PASS is **near-boundary** at larger N (AMBIGUOUS at N=6). See [[lessons-ledger#idealized-pass-is-not-realistic-pass]] |
| 05 chemical-reaction-network | parity-3 / friendlier | CRN dynamics compute AND a chemical rule adapts rates | computes (hand-set rates) but no chemical rule learns / unreachable dynamics | **PASS (2026-06-22, energy-based CRN)** — implementation complete (M0–M4); the **gradient-flow** energy net learns by chemical EP, 100% physics-local: keystone ρ=1.000 as β→0, **XOR + parity-3 both learned** (sep +1.983 / +1.935) co-equal with the offline ceilings (**+1.996 / +1.890 REPRESENTABLE**); **autocatalysis = BOUNDARY** (no hidden-layer credit assignment). Key contrast: the *driven* (non-gradient-flow) mass-action net gives **ρ=−0.076** under the same EP recipe — EP rigor is **licensed by gradient-flow structure**, not by being chemical/physics-local (see [[lessons-ledger#gradient-flow-is-the-ep-license]]). Substrate promoted to `commons/energy.py` (Tier 1). **Noise studies TESTED 2026-06-23 (both documented confounds, not clean verdicts — see the dated note below):** read-noise tax **C = AMBIGUOUS, leaning EXCEPTION** (chemical EP *tolerates* realistic read noise); molecular-stochasticity **D = FLAT, but untested-by-confound** (no operating point on the driven net) |
| 07 flow-network-build (hardware-transfer arm of 01) | Phase 0: H5 read-noise sim gate on 01's flow/resistor rule | the two-read flow rule holds **SNR ≥ 3** at realistic flow-readout noise (safe to print the naive rule) | forecloses at/below realistic read noise → **redirect** to a single-read / directed-aging update before printing | **Phase 0: FORECLOSE (provisional)** (2026-06-29) — 01's flow/resistor two-read contrastive rule `Δg ∝ (ΔV_free)²−(ΔV_nudged)²` is **read-noise-fragile**: the σ=0 positive control **PASSES** (SNR 9.9 — the clean rule learns the task), then it forecloses **below** realistic noise (16 seeds; mechanism confirmed — independent collapses before common-mode, smaller β earlier = Effect A). **Closes the H5 `01`/flow prediction** and **decouples gradient-flow from read-noise robustness** (07's flow net is gradient-flow like 05 yet fragile unlike 05 → gradient-flow licenses EP *rigor*, not noise robustness). Provisional until Phase-1 device noise is measured; metric = noise-robust class-mean gap (σ-multiplier **not commensurable** with 02/05 — compare *side*). See [[lessons-ledger#contrastive-update-is-read-noise-fragile]], [[lessons-ledger#gradient-flow-is-the-ep-license]], [[hypotheses]] H5. **+ Phase 0b (2026-06-29): redirect tested → FORECLOSE (provisional), diagnostic.** Four single-read / directed-aging candidates compared (harness-integrity guard on the known-good two-read rule PASSED: SNR 9.90, ρ 1.00). No rule is learns ∧ robust ∧ in-fabric. **Diagnostic map:** the in-fabric aged-baseline directed-aging rule **anti-aligns** (ρ=−0.14 — a temporal-EMA baseline is *not* the free-phase reference); a cached-free variant aligns (ρ=1.00, keeps the reference) but caching it destabilizes learning; a single-read **off-array** Manhattan rule **is read-noise-robust** (realistic SNR 9.49 vs the two-read −6.68) but half-co-located + sign-rule ρ 0.77 < 0.8. Headline lesson: **the free-phase reference is what aligns an EP update, not "two reads"** ([[lessons-ledger#gradient-flow-is-the-ep-license]] Phase-0b refinement; ρ measured at init per [[lessons-ledger#miracle-test-idiom]]). Next: reconstruct the free reference in-fabric via a fast/slow two-timescale medium. See `07` `docs/superpowers/findings/2026-06-29-phase0b-redirect.md` |
| 06 crossbar-build (hardware-transfer arm of 02; discrete memristor) | parity-3 — Phase 0: H5 device gate · Phase 1: transfer verdict | Phase 0: the buildable half-co-located rule holds **SNR ≥ 3** at device read noise. Phase 1: yield ≥ 0.80 **and** median SNR ≥ 3.0 over a realistic device population | Phase 0: SNR < 1 at device read noise → stop before buying. Phase 1: yield < 0.50 **or** median SNR < 1.0 | **Phase 0: PASS** (2026-06-25) — SNR 11–16 across the literature read-noise band (σ_dev ≤ 5% of span), evaluation held clean; forecloses at 10%; the two-read rule reads 0.00 at every nonzero σ (consistency check; 9.68 at σ=0). **Phase 1: FORECLOSE** (2026-06-25) — full stack of six non-idealities, device read noise on training *and* inference, 100 devices sampled from a frozen literature device card: **yield 0.09, median SNR 0.00, retention −0.21**. All 9 passers are 5-bit; `n_levels` is the strongest correlate (+0.384). `02`'s idealized PASS does **not** transfer to "take a random device and train it once". σ_dev is literature-sourced, not bench-measured; nothing was bought. See [[lessons-ledger#non-idealities-interact]] and the 2026-12-24 note |
| 08 floating-gate (floating-gate arm of 02; provisional device parameters throughout) | parity-3 — Phase 0: H5 gate · Phase 1: transfer at FG-realistic write parameters · 1b: device access · 1c: injection-only differential pair · 1d: in-fabric redirect | Phases 0/1/1c: the buildable half-co-located rule holds SNR ≥ 3. 1b: BUY iff floating gate ∧ FG programming user-exposed ∧ price ≤ a pre-registered budget. 1d: the in-fabric rule passes the ideal tier **and** the realistic tier (0.1% averager gain error) | forecloses at the gate; 1b: no accessible array at acceptable cost; 1d: passes the ideal tier only | **Phase 0: PASS** (2026-06-24; half 15.45 vs two-read 0.00 at provisional `σ_fg` = 0.01). **Phase 1: PASS, inference-grade** (2026-06-25; half 10.9 at a closed-loop operating point; binder = update **nonlinearity**, not precision or retention; the in-fabric rule forecloses — on **read noise**, attribution corrected 2026-12-16). **Phase 1b: BUY** (2026-11-05; Okika OTC2902K, the Georgia Tech SoC FPAA, $2,499 list against a $5,000 budget awaiting ratification; audit ceiling `(cpu, physical)`, in-fabric path = custom cell; facts secondary-sourced; **nothing bought**). **Phase 1c: PASS, inference-grade** (2026-11-08; differential pair at raw ν = 3: 7.86 vs single-cell 0.20; cliff moves to ν ≈ 5). **Phase 1d: PASS, idealized only — `in_fabric_achieved = False`** (2026-12-18; β = 10 with 10⁴-pair per-synapse averaging: 5.70, 19/20 held-out seeds; with a 0.1% averager gain error: 2.50, 7/20). **In-fabric learning is not achieved.** See [[lessons-ledger#contrastive-update-is-read-noise-fragile]] (the `08` refinement) and the 2026-12-24 note |
| 09 fpaa-characterization (owned-hardware inference anchor: Anadigm AN231E04, switched-capacitor) | Tier 1: XOR / parity-3 / one friendly linear task, trained host-in-the-loop | TRANSFER-PASS: every point classified correctly on hardware **and** hardware separation within 15% of the sim ceiling | FORECLOSE: hardware separation ≤ 0 (no signal through the substrate); BUDGET otherwise | **built, unrun** (scaffolded 2026-06-25; **2026-12-25:** the Tier-1 protocol, runner, digital twin, SPSA trainer, hardware adapter and readout calibration are written and pass against a simulated chip and fakes of the board. **No hardware run has been made.** A desk review found that the exported XOR and parity-3 circuits will not work as designed; a redesign waits on the owner — see the 2026-12-30 note). **Inference, not learning, by construction** — the frozen verdict returns `learning=False` on every result (electronic write) |

**The recurring distinction:** an offline optimizer finding good weights is
*representability*; a physics-native rule finding them is *learning*. The registry
makes that distinction the portfolio's shared memory.

**Regime caveat (2026-06-19 sweep).** *(Superseded for `02`, `03`, and `04` — see the dated notes below:
`02`'s Stage 3 is done (binder = quantization) and its fully-co-located rule PASSes under clean training;
`03`'s p-bit "soft boundary" is resolved (the binder was the *hot* schedule — a gentle anneal closes it; see
the 2026-06-22 note); `04`'s field-readout AMBIGUOUS is a device-parameter limit (binder = passive decay),
not a foreclosure. The residual in every case is *bounded scope*, not an open binder.)* Several PASSes hold
in the *ideal or mild* non-ideality regime; the binding non-ideality is often deferred or unresolved — `02`'s
Stage-3 ablation is unrun, `03` degrades under realistic p-bit noise, `04`'s field-readout
tasks land AMBIGUOUS. An idealized PASS is not yet a hardware PASS — see
[[lessons-ledger#idealized-pass-is-not-realistic-pass]]. And `02`'s PASS is only *half*
co-located (the CPU still computes the error sign) — see
[[lessons-ledger#audit-is-two-axis]].

**`04` field-readout refined (2026-06-21).** *(Supersedes the "`04`'s field-readout tasks land AMBIGUOUS"
clause above as an *open* item.)* `04` ran the field-task non-ideality sweep (`sweep.py`: per-factor OAT +
leave-one-out + recovery, then a cross-N {4,6,8} AWS run). The field-readout AMBIGUOUS is **resolved as a
device-parameter limit, not a foreclosure**: the bundle's ideal-vs-nonideal gap is exactly **three knobs**
(noise, passive decay, index-headroom), the **binding** one is passive decay and *increasingly so as N
grows*, and a physically honest relief recovers both field tasks (re-classified through the frozen
thresholds, every run `(optical, physical-medium)`-pure). The recovery requirement *relaxes with scale*:
N=4 needs **joint** decay+headroom relief (m≥4; decay→∞ alone still fails); by N=8 **decay relief alone**
(`TAU_DECAY ≳ 1e4`, ~a decade past device) recovers both. Index-headroom relief *alone* never recovers.
Caveat: the intensity-readout control (parity2) is near-boundary at larger N (AMBIGUOUS at N=6). Source: `04`
@ `75d2748`, `docs/findings/2026-06-19-headroom-recovery-and-scaling.md` (+ precursor
`2026-06-19-nonideality-sensitivity.md`).

**`05` noise studies (2026-06-23 — closes the "predicted but UNTESTED" tail on the `05` row above).** `05`
ran the two open noise questions the energy-substrate promotion (PROMOTION-05) had flagged as untested. Both
came back **honestly-documented confounds, not forced verdicts** (TDD, per-task + whole-branch reviewed;
machinery validated and reusable). **C — read-noise tax (H5):** Gaussian read noise injected into the
free−nudged relaxation reads on the chemical-EP rule, with an independent-vs-common-mode control. Frozen
`classify_c` = **AMBIGUOUS**, but as a **convergence confound** — holding eff-lr `η/β` fixed across the
β-sweep at fixed epochs left the low-β baselines un-converged *even at σ=0*, so the most-exposed point had no
converged baseline (see [[lessons-ledger#nudge-strength-is-task-scaled]]). The one converged slice (β=0.3)
**leans EXCEPTION**: XOR forecloses only at ≈10× realistic read noise and common-mode cancels — so `05`'s
gradient-flow chemical EP is **more** read-noise robust than `02`'s fully-co-located rule (which foreclosed
~100× *below* realistic), the opposite of the [[lessons-ledger#contrastive-update-is-read-noise-fragile]]
prediction. **D — molecular stochasticity:** an exact **Gillespie SSA** (validated) on the *driven* net,
sweeping copy number Ω. Frozen `classify_d` = **FLAT**, but the precondition R10 fired — the driven net
**can't separate XOR even offline** (sep_det = +0.000), so noise perturbed a non-separating operating point:
noise-as-resource is **untested, not refuted** ([[lessons-ledger#noise-as-resource]]). The clean route
(molecular noise on the *energy* substrate, which does separate the tasks) stays open. Source: `05` @ `main`
(`2c232fb`); `docs/superpowers/findings/2026-06-22-noise-studies.md`; PROMOTION-05-noise-studies.

**The seed anchor.** `self-assembly` (the parent line) is the one node with a concluded
result: it established *why* every escape project exists — the parity wall is a property
of **passive, monotone** substrates, not of co-located learning. Passive siblings (`01`
flow/resistor, `02` single-rail) inherit it; `03`/`04`/`05` escape by construction. See
[[lessons-ledger#parity-wall-is-passivity-not-co-location]].

**Resolved (2026-06-19).** `self-assembly`'s Stage-2a *differential* verdict **landed:
BOUNDARY** — which **strengthens** the premise (not the feared retraction). The
12,960-point sweep found the differential rescue real but useless: `full_diff` is the only
escape from monotonicity, but the best *feasible* point is a cusp (separation 1.19e-5,
SNR 1.39 < k=3) and larger separations are volatile-only; the binding constraint is
**non-volatility / dynamic range**. The seed's reusable assets are now merged to **`main`**
(no longer on the `phase2b-stage2a` branch). See `self-assembly/stage2_sweep_summary.json`
and `docs/PORTFOLIO_SEED_MANIFEST.md` §3.

**Seed Stage 2b — network *learnability* (interim, 2026-06-22).** The seed line turned from parity-3
*representability* (resolved Stage 2a) to network-level *learnability*: **does the emergent physics update
track the loss gradient at the _network_ level?** (Phase 2a showed it for one cell, ρ=1.000.)
**DEMONSTRATED** — the EqProp contrastive signal tracks ∇L to **ρ→+1.0000** (a *linear-net positive
control*) and the emergent `relax2` rule tracks the gradient **direction** (sign-match **0.90–1.00**,
positive-polarity weights). The headline is methodological: the first spike read as a **FORECLOSE**, but
the *positive control* (EqProp on a network where it is *proven*) **also failed** — exposing **two
implementation artifacts** (a per-edge indexing bug; a ±polarity artifact). The foreclosure was fake,
twice; see [[lessons-ledger#network-foreclose-needs-a-positive-control]]. Magnitude alignment stayed weak
and **end-to-end convergence is DEFERRED**: a representability pre-check found majority *richly*
representable (SNR ~2000) but a gate-requiring monotone task **FORECLOSE at every box width** — an
*expressivity* wall (read-nonlinearity ~1.6%), distinct from dynamic range
([[lessons-ledger#parity-wall-is-passivity-not-co-location]] refinement); and the weight step needs a tiny
`lr` + an `n_s` positivity constraint. Verdict held **interim**. Source: `self-assembly` @ `9f9e06c`
(branch `phase2b-stage2b`), `docs/superpowers/specs/2026-06-22-phase2b-stage2b-findings.md`.

**The wall is deeper than passivity (01-B, 2026-06-19).** `01`'s Experiment B took the
signed/non-monotone **elastic** escape — and it **FORECLOSED**, via a *pincer*: the stable regime can't
*represent* parity, and the regime non-monotone enough to maybe-represent it is where the lattice buckles
(multistable), breaking the two-phase rule. Signed state alone is not the escape; the next move is `03`
(discrete spins — non-monotone with no buckling penalty). The coupled-learning *mechanism* is confirmed
sound here too (ρ→1 as β→0 on a nonlinear elastic substrate). See
[[lessons-ledger#expressivity-multistability-pincer]].
*(Corrected — see the 2026-12-24 note at the end: the "lattice buckles … breaking the two-phase rule"
evidence was a solver artifact. The pincer and the escalation to `03` stand; the second leg is now
"the readout is hysteretic", measured.)*
*(Scope narrowed 2026-12-26, merged 2026-12-30 — see the Experiment C notes at the end: "the stable regime can't
represent parity" is a statement about `01`-B's 4×4 triangulated lattice with a corner readout, under the
optimizers tried. A 9-node spring device with one pre-compressed truss represents parity-3 with one equilibrium
per input at the same deformation scale, and the local rule learns it. "Deeper than passivity" is therefore
not established for passive spring media. The heading is kept as dated history.)*

**`02` resolved + the audit's first verdict-flipping axis (2026-06-21 — supersedes the 2026-06-19 `02`
caveat).** `02`'s deferred work is done and the half-co-located caveat is now *bracketed*: the **fully**
co-located eqprop rule also PASSes parity-3 under **clean** training (Verdict #3, sep 0.092 vs Manhattan
0.083), and the flip `off_array_cpu`→`on_array_local` is **free across the whole clean-training non-ideality
budget** (Stage 4.x). The binder is **conductance quantization** (Stage 3 / V#2); ν→0 pulse co-design
relaxes it from ~6-bit to ~4-bit, hard placement floor ~3-bit (Stage 3.x). **But under *noisy training
relaxations* (Stage 5/5.x) the two rules DIVERGE:** the fully-co-located contrastive rule — update = a
*difference of two independent physical reads* — forecloses at **~100× below realistic read noise**
(`σ_read≈1%`), while the half-co-located off-array-gradient-sign rule (one read) stays robust (and small
training noise even mildly *helps* it). So the 2026-06-19 line ("`02`'s Stage-3 ablation is unrun; PASS only
half co-located") is superseded on every clause, and `02` now carries the portfolio's **first verdict where
the gradient-source audit axis is decisive**. See [[lessons-ledger#contrastive-update-is-read-noise-fragile]]
and [[lessons-ledger#audit-is-two-axis]].

**`03` noise arc resolved (2026-06-22 — supersedes the "`03` degrades under realistic p-bit noise" caveat as
an *open* item).** `03` ran three pre-registered follow-ups (gentle-temp, noise-as-resource ladder, scaling
ladder; all on AWS, every learner trajectory 100% physics-local). Result: the realistic-p-bit "soft
boundary" is **not fundamental**. (1) A **gentle** anneal (T 1.0→0.5, no hot start) closes it — 20/20 seeds
at 8/8; the earlier hot-schedule stall was the binder. (2) At the **capacity-constrained / frustrated edge**
(parity-3 H=3) the noise *helps*: deterministic mean-field solves 3/12, stochastic gentle-p-bit solves 12/12
under the **identical** schedule (the sampler is the only variable) → **NOISE-HELPS**. (3) The scaling ladder
asked whether that advantage **grows with k** — it does **not**: with the offline ceiling made informative at
every rung (`offline_steps(k)=3000·(k−2)`; the prior k≥4 "foreclosure" was a *budget artifact* —
[[lessons-ledger#foreclosure-can-be-a-budget-artifact]]), the frustrated-edge gap is non-monotone
(+0.30/−0.06/+0.09) → **ADVANTAGE-FLAT**. The `03` clause in the 2026-06-19 regime caveat is thereby
*resolved* (the soft boundary is removable; the residual is that noise-as-resource is a **bounded,
low-k/frustration-edge** effect, not one that scales). Source: `03` `feat/noise-scaling-ladder` merged to
`main` @ `3468f33`; findings `docs/superpowers/findings/2026-06-21-noise-scaling-ladder-findings.md` (+ the
2026-06-19/20 noise-tax/resource findings). See [[lessons-ledger#noise-as-resource]].

**`01` corrected and extended (2026-11-05 → 2026-11-08; harvested 2026-12-24).** `01` reopened after its
June conclusion and ran seven further experiments (B2, B0, B0-noise, B0-anneal, B3, A2, and a first probe for
a proposed Experiment C). The correction: Experiment B's **multistability leg was a solver artifact** — the
free-phase Newton solve, cold-started from the reference geometry, failed its line search on pre-stressed
lattices whose equilibria are unique and stable, and each failure was counted as a buckling event. Under the
corrected seam every jump rate is 0.00 and B at d = 0.1 is FORECLOSE-REPRESENTABILITY alone. B2 confirmed
that leg against the budget-artifact lesson (scale-free objective, saturation trace, second optimizer class:
negative separation in all 42 offline optima). B3 then re-established the second leg **by measurement**
(multi-start minimization): at d ≥ 0.3 most patterns have 2–5 minima and the rule's own readouts separate
parity-3, but the separation vanishes at each pattern's lowest-energy minimum — hysteretic basin selection,
not a lattice property. So **the `01`-B foreclosure and the escalation to `03` stand; the mechanism of the
second leg changes from "the rule is ill-defined" to "the readout is hysteretic".** The extensions: **B0**
is the elastic medium's network-scale positive control (attenuate PASS, amplify AMBIGUOUS, invert PASS —
the portfolio's first mechanical network-scale PASS); **B0-noise** confirms the two-read read-noise
mechanism on a third substrate with the β-scaling resolved; **B0-anneal** is the first positive use of read
noise in the two-read family (helps at β = 0.05, hurts at β = 0.2); **A2** measures the β-law and passes the
Poiseuille form. The solver fix is promoted into `commons/` (this sweep). Source: `01` @ `eb642de`,
`docs/superpowers/specs/2026-11-0*-findings.md` and the 2026-11-06 addendum to the Experiment B findings. See
[[lessons-ledger#stability-is-measured-not-inferred]], [[lessons-ledger#expressivity-multistability-pincer]],
[[hypotheses]] H3.

**The hardware tier's first transfer verdicts (`06`, `08`; harvested 2026-12-24).** Both arms of `02` ran
their pre-registered sim gates before any purchase, and the pattern is the same in both. **The buildable
one-read rule clears the read-noise gate easily** (`06` SNR 11–16, `08` 15.45) — and that says only that
read noise is not *its* wall. **`06` then foreclosed at Phase 1**: with every non-ideality on at once, read
noise on the inference path too, and a population of 100 literature-sampled memristors, 9% learn parity-3
and the median device does not separate at all; conductance resolution binds (only 5-bit devices pass),
although `02`'s isolated ablation had cleared 4-bit. `06` records this as a money-saving stop; a follow-up
with device pre-selection, read averaging and pulse co-design would be a new pre-registered verdict.
**`08` passed Phase 1 as an inference-grade object only** — a floating-gate array with a host-computed
gradient — and its access gate now reads BUY because the Georgia Tech floating-gate SoC FPAA became
commercially available (the board is a characterization instrument and inference-grade host; the published
design does not expose a run-mode local write). On the question the portfolio cares about, `08`'s Phase 1d
is the nearest miss so far: the genuinely in-fabric two-read rule **does** learn at realistic read noise
given a strong nudge and per-synapse averaging, and **does not** once that averager carries a 0.1% gain
error. Every `08` number is provisional (`params_confirmed = False`) until a real array is measured, and
Phase 1d has not been run on the differential-pair write model. **`09`** (the owned switched-capacitor FPAA)
is scaffolded and unrun; it is the inference anchor these arms are meant to be compared against. Sources:
`06` @ `40b69cb`, `08` @ `d8a6110`, `09` @ `882e62a`, each under `docs/superpowers/findings/`. See
[[lessons-ledger#non-idealities-interact]], [[lessons-ledger#contrastive-update-is-read-noise-fragile]],
[[hardware-paths]].

**`01` Experiment C, Arm 1 (2026-12-25; staged by `01` 2026-12-26, reviewed and merged 2026-12-30).**
*Curation (`00`, 2026-12-30).* Kept as its own row: it is a different device, task set-up and verdict function
from the `01` A/B row, and one merged row would hide that B's verdict stands as measured. The `01` row and the
"wall is deeper than passivity" paragraph now carry dated scope notes. *Review before the merge:* the verdict
counts and separation ranges in the row were checked against `01`'s stage 2, 3, 4 and 7 result tables at `01` @
`787086d`; the commits it cites are on `01`'s `master`; and `01`'s tests for the hand-built reference devices
were run (25 passed).
*Observed.* The local two-phase rule (coupled learning) starts from devices whose separation is negative and, from
the blank and over-compressed starts, ends at devices with one state per input and the target's sign on every
input, on 5 of 5 seeds each. The two starts share their stiffness draws: they are two starts of five devices, not
ten independent devices. From the bistable start the result is mixed. *Standing of the pre-registration:* the owner
chose the PASS bar, the substrate and the probe-first route before the run; the written design and verdict tables
were committed before any learning run (design `9279d93`, verdict code `f68de9c`, frozen configuration `559d548`)
but were **signed off only on 2026-12-26, after the results were known**. Amendments after the headline (A9–A11)
changed no verdict. *Interpretation.* A PASS on learnability for this device, `01`'s first on a parity task. It is
not evidence that the rule discovers structure (topology and stiff driver are supplied; what is learned is mostly
the bar pre-compression), not a claim of novelty, not hardware readiness (no noise, friction or contact; a 10%
parameter error breaks nearly all passing devices), and nothing about a lattice of such units. Learning at small
deformation was untested when this was first staged; see the update that follows. Source: `01` @ `0d4bc77`,
`docs/superpowers/specs/2026-12-25-experiment-c-arm1-findings.md`; design section 18.

**`01` Experiment C — update, later on 2026-12-26 (staged by `01`; merged 2026-12-30).** Two more stages, each pre-registered as a
dated amendment, approved by the owner before launch, and run once on seeds nothing had trained on.
*Stage 4 (A12):* the frozen configuration at half the step (η = 1.0), seeds 5, 6, 8, 9, 10: PASS from the blank and
the over-compressed start, 5 of 5 each, separation +0.031 to +0.035; the task error never exceeds its starting
value in any of 20 runs. *Stages 5–7 (A13):* the same device and task scaled to d = 0.134 (bar pre-compression
0.5 %, targets ±0.00384, PASS bar unchanged), tuning on seeds 120–122, headline on seeds 20–24: PASS from both
starts, 5 of 5 each, separation +0.0058 to +0.0078 (reference 0.0077), one state per input, 100% physics-local.
*Interpretation (fixed by `01` before the run).* The local rule learns parity-3 with one equilibrium per input
inside B's deformation range; neither the amplitude nor the rule is what stood in the way on B's lattice.
*Limits.* Still one supplied topology and stiff driver, one pre-compression learned, five devices seen from two
starts, no noise; a 0.3% error in the learned parameters loses the PASS in about half of the trials; no
bistable start exists at this scale. The pre-registered matched-descent control diverged at the small scale
because lr = η was not a matched step there ([[lessons-ledger#a-matched-control-must-match-the-step]]); it is
not evidence that the rule beats descent. Source: `01` @ `86ada15`, same findings file (two addenda); design
section 18, amendments A12–A14.

**2026-12-30 sweep — what else moved (direct read of `03`, `09` and the seed; nothing promoted from them).**
*`03` — pending, not a registry verdict yet.* Branch `feat/h5-read-noise` @ `a7d7600`: pushed, stacked on
`feat/two-axis-audit`, **not merged to `main`**. Three pre-registered studies were designed, registered and run
by `03`'s agent on 2026-12-25 while the owner was away; the findings say so and call the choices re-registrable.
As reported: **`H5-TOLERANT`** (zero-mean read noise in both training phases: 24/24 seeds through σ = 0.3, 23/24
at 1.0, 9/24 at 3.0, in correlation units) and **`BIAS-BINDS-FIRST`** (a static offset between the two read
paths: held through 0.03, 15/24 at 0.1, 4/24 at 0.3); **`CORRECT-STATISTICS`** (at the frustrated edge a
noiseless learner with exact Boltzmann statistics matches the p-bit sampler, 24/24, and added noise does not
help mean-field) and **`EITHER-SUFFICES`** (the gentle anneal's benefit, 60/60 against 48/60, is reproduced by a
coupling-scale schedule alone or by a constant larger step). The last two re-read `03`'s own NOISE-HELPS and
gap-closed results in the row above. That row is unchanged until the owner reviews and merges. The numbers are
recorded as pending under [[lessons-ledger#noise-as-resource]] and
[[lessons-ledger#contrastive-update-is-read-noise-fragile]]. Source: `03` @ `a7d7600`,
`docs/superpowers/findings/2026-12-25-h5-read-noise-findings.md` and
`2026-12-25-noise-kind-and-anneal-decomposition-findings.md`.
*`09` — built, unrun.* `09` @ `1ed88ad`: the Tier-1 run protocol and its runner, the digital twin, the SPSA
trainer, chip identification, the hardware adapter and the readout calibration are written, and the suite
passes against a simulated chip and fakes of the board (375 passed when run for this sweep). **No hardware run
has been made.** A desk review of the vendor tool's block documentation found that the exported `xor2` and
`parity3_net` circuits will not work as designed: each rectifier block samples its input on the half-cycle
when that input is at signal ground; a weight's sign option also moves its sampling phase; and parity-3
crosses chips with nothing aligning their clock phases. The linear task and the calibration circuit are not
affected. This was found by review and has not been measured on a chip. A redesign is proposed and waits on
the owner, together with four added rules and three protocol choices; `09` refuses a bench verdict run on the
two tasks until then. Source: `09` @ `1ed88ad`,
`docs/superpowers/specs/2026-12-25-tier1-protocol-and-runner-design.md` §11.
*Seed — a caveat on an existing row.* The seed's own docs (@ `de80945`, 2026-12-26) now say that the Stage 2b
alignment, positive-control, representability and convergence numbers came from throwaway scripts that were
never committed, and that no runner in the repo reproduces them. The committed tests cover the mechanics and
the `_edge_dV` indexing fix. **Read the Stage 2b numbers in this registry and in the 2026-06-22 note as
*reported*, not *reproduced*.** The lesson [[lessons-ledger#network-foreclose-needs-a-positive-control]] rests
on the bug being real, which its committed regression test shows, and not on the post-fix values.
