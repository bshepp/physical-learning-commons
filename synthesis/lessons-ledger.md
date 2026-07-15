# Lessons Ledger

Each entry records one cross-project lesson. Keep **Observed** (raw finding) apart
from **Interpretation** (what it means). **Adaptations** translate the lesson into
the other substrates.

---

## parity-wall-is-passivity-not-co-location

- **Source:** `self-assembly` — phase-2b stage-1 findings (the theorem) and
  `docs/PORTFOLIO_SEED_MANIFEST.md` §2.
- **Observed:** parity-3 forecloses on a passive, monotone dual-role network — strictly
  positive conductances obey a maximum principle, so the output is monotone in every
  input and parity (which flips on every bit) interleaves the classes. The
  signed/differential ("two-cells-per-weight") rescue sat at a **cusp**; widening the
  weight box 6× (dynamic range) was inert.
- **Interpretation:** the wall is **passivity / monotonicity**, *not* co-located learning
  itself. (Single-rail is theorem-backed; the differential verdict **resolved BOUNDARY** on
  2026-06-19 — the signed rescue is real but pinned to the noise floor by non-volatility —
  which *strengthens* the wall. See [[verdict-registry]].)
- **Refinement (seed Stage 2b, 2026-06-22):** "monotone task" ≠ "representable" — the wall has a *second*
  limit that binds different tasks. The Stage-2b representability pre-check found **linearly-separable**
  monotone tasks (majority) *richly* representable on the passive single-rail net (separation 0.125, SNR
  **~2000**, even in the 2% non-volatile box), but a monotone-but-**not-linearly-separable** task
  ((x1∧x2)∨(x3∧x4)) **FORECLOSES at every box width** — the weak read nonlinearity (~1.6%) cannot build the
  hidden-layer AND-gates it requires. So for *gate-requiring* tasks the binder is **read-nonlinearity
  strength** (an expressivity wall), distinct from the non-volatility/dynamic-range wall that pinned the
  parity differential rescue. Widening the weight box does not help an expressivity foreclosure.
- **Adaptations:**
  - `01 coupled-learning-networks` — flow/resistor is passive → inherits the wall; hence
    Experiment A targets *friendly, representable* tasks, not parity.
  - `02 memristive-crossbar` — single-rail inherits the wall; escapes via the
    **differential pair** + the device's own nonlinearity.
  - `03`/`04`/`05` — escape **by construction** (signed / non-monotone state: spins,
    optical amplitudes, mass-action kinetics).
- **Links:** [[pattern-catalog#maximum-principle-wall]], [[verdict-registry]]

---

## noise-as-resource

- **Source:** `self-assembly` — device-ablation analysis (`device_ablation.py`,
  phase-2 findings).
- **Observed:** read/measurement noise did not monotonically degrade the dual-role
  network; within a band it improved generalization (regularized).
- **Interpretation:** stochasticity can be a *resource* for learning, not only a
  defect to be minimized.
- **Adaptations:**
  - `03 energy-based-ising` — noise is first-class: p-bits and Boltzmann sampling
    *use* it; anneal schedules trade exploration for exploitation.
  - `02 memristive-crossbar` — test whether read noise helps or binds the in-situ
    update before treating it purely as a non-ideality.
  - `05 chemical-reaction-network` — open question: does reaction stochasticity
    (low copy number) play the same regularizing role? **TESTED 2026-06-23 (noise study D)
    → UNTESTED-by-confound, see the refinement below: the literal route (Gillespie SSA on the
    *driven* net) has no operating point to perturb.**
- **Refinement (03 sweep, 2026-06-19):** the resource is *role-specific*. In `03`, noise
  was a **resource for computation** (Boltzmann sampling explores the energy landscape)
  but a **tax on the learning signal** (finite-sample contrastive-divergence bias made the
  vanilla rule slow/unreliable — 3× samples didn't rescue the hard seeds). The seed's
  regularizing noise was at *readout*; it does **not** automatically transfer to the
  *weight-update* signal. Distinguish the two roles per substrate.
- **Refinement (`02` sweep, 2026-06-21):** the same role-split, now on the memristive crossbar — and the
  tax is located precisely. **Write** noise is a *resource* (a stochastic dither that *helps*, peak sep
  ≈0.15); read noise at the final **readout** is tolerated; but read noise injected into the *training
  relaxations* of the **contrastive** rule is a *catastrophic tax* — it forecloses the fully-co-located rule
  ~100× below realistic levels, while the half-co-located rule (one read) is unharmed. The tax lives in the
  **two-read contrast**, not in measurement per se. See [[lessons-ledger#contrastive-update-is-read-noise-fragile]].
- **Refinement (03 arc complete, 2026-06-22):** the `03` tax is **removable, then flips to a resource, but
  the resource does not scale.** Three pre-registered follow-ups closed the arc. (1) **The tax was the *hot*
  schedule, not fundamental** — a *gentle* temperature anneal (T geometric 1.0→0.5, **no** hot start) makes
  the noisy finite-sample CD rule learn parity-3 reliably (**20/20** seeds at 8/8, GAP-CLOSED), where the
  vanilla and hot-anneal procedures had stalled. (2) **At the frustrated (capacity-constrained, low-k) edge
  the tax flips to a genuine resource (NOISE-HELPS):** at parity-3 H=3 a solution provably exists (exact
  ceiling 12/12) yet the *deterministic* mean-field learner solves only **3/12** while the *stochastic*
  gentle-p-bit learner solves **12/12** under the **identical** schedule — the sole independent variable is
  the sampler, so stochasticity itself is the resource. (3) **But the resource is a low-k / frustration-edge
  effect — it does NOT grow with problem size.** A 9-cell scaling ladder (k∈{3,4,5}×H∈{k,k+2,k+4}, graded
  mean-accuracy, the offline ceiling made informative at *every* rung — see
  [[lessons-ledger#foreclosure-can-be-a-budget-artifact]]) found the frustrated-edge advantage
  **non-monotone**: gap (gentle-pbit − mean_field) = **+0.30 (k=3) / −0.06 (k=4, mean-field *wins*) / +0.09
  (k=5)** → pre-registered verdict **ADVANTAGE-FLAT**. The decisive (strict all-2ᵏ) advantage is confined to
  parity-3; at k≥4 neither learner crosses the strict cliff and graded-vs-strict can even disagree in sign.
  **Net for the portfolio:** noise-as-resource is *real but bounded* — it lives at the frustration edge and
  is not a lever that strengthens as the task gets harder; don't extrapolate a low-k noise win to high k.
- **Adaptations (03 arc complete):**
  - `02 memristive-crossbar` / `05 chemical-reaction-network` — both have a two-phase/contrastive rule with a
    *schedule*; before reporting a finite-sample noise *tax* as intrinsic, test a **gentle** anneal (it was
    the hot schedule that bound `03`), and probe a **capacity-constrained** cell where a deterministic solver
    fails — that is where stochastic sampling can become a resource. But scope the claim to that edge; `03`
    shows it does not scale with problem size.
  - general — separate three noise roles, not two: tax-on-the-signal, removable-by-schedule, and
    resource-at-the-frustrated-edge are distinct regimes of the *same* sampler.
- **Refinement (`05 chemical-reaction-network`, 2026-06-23) — noise-as-resource needs an operating
  point first.** `05` ran the literal version of the resource question: an **exact Gillespie SSA**
  (`gillespie.py`, validated — mean → deterministic as Ω→∞, fluctuations ∝ 1/√Ω, integer conservation)
  on the *driven* mass-action net, sweeping copy number Ω∈{10…1000} to ask whether finite-molecule noise
  regularizes. Frozen verdict **FLAT** — but the pre-registered precondition (R10) fired: the driven net
  **can't separate XOR even offline** (deterministic fit sep = +0.000), so the Ω-sweep was perturbing a
  **non-separating** operating point. Noise neither helps nor taxes a baseline already at zero separation;
  the question is **untested, not answered.** The lesson generalizes the `03` "pick the frustrated *edge*"
  guidance with a prior gate: **noise-as-resource is only askable where the *deterministic* substrate
  already has a separating operating point** (σ=0 / Ω→∞ must clear the bar) — otherwise the Ω/temperature
  sweep confounds *the resource* with *the substrate's own deterministic failure*. Corollary: test the
  resource on the **strongest** learner for the substrate, not the most physically literal one — `05`'s
  clean route (a chemical-Langevin diffusion on the *energy*-based net, which **does** separate the tasks)
  remains the open test. The SSA machinery is reusable for any literal CRN (advertised in PROMOTION-05-noise-studies).
- **Links:** [[pattern-catalog#noise-as-resource]], [[lessons-ledger#foreclosure-can-be-a-budget-artifact]],
  [[lessons-ledger#contrastive-update-is-read-noise-fragile]], [[verdict-registry]]

---

## audit-is-two-axis

- **Source:** 2026-06-19 cross-project sweep — `02` (Manhattan), `03` (CD), `04` (MZI mesh).
- **Observed:** "who computes the update?" resolved into gradations across substrates:
  fully physics-local (`03` — update from the sampler's own correlations); fully
  co-located (`04` Arm 3 — the medium's index self-adapts, the contrast netted by physics);
  **half** co-located (`02` — physical read + physical weight pulse, but the **CPU**
  computes the error sign via the Jacobian); and optical-gradient-but-electronic-write
  (`04` Arm 2, in-situ adjoint). `04` Arm 1 and Arm 2 produce **identical gradient
  numbers** yet earn different verdicts — the only difference is the write mechanism.
- **Interpretation:** record the audit as **two axes** — *(error/gradient source) ×
  (weight-write mechanism)* — not a single `physics-local`/`offline` flag. A physical
  gradient with an electronic write is a fast **inference** substrate, not a co-located
  **learner** (BOUNDARY). A PASS requires physics on *both* axes.
- **Adaptations:**
  - `commons/audit.py` — promote `04`'s two-axis recorder (it generalizes `02`'s
    `error_site`/`increment_site` and `03`'s 3-way provenance) as the canonical hook.
    - **(2026-06-21) DONE** — promoted from `04` (PROMOTION-04) and **merged to `master`**: two-axis
      `Audit` (open axis-vocabulary; `is_physical` = the both-axes PASS gate) is now the canonical hook;
      `01`'s one-axis `Auditor` is kept as a thin adapter over it (Tier-1 callers green). One curation call
      remains (flagged `RECONCILE(00-agent)` in `commons/audit.py`): migrate `01`'s three callers to the
      two-axis API and retire the adapter, or keep the shim — **decision this sweep: keep the shim.**
  - every project — tag both axes; the headline run asserts physics on both.
  - `02` (2026-06-21) — **the first case where the gradient-source axis is *decisive for a verdict*.** Under
    *clean* training the half- (`off_array_cpu`) and fully- (`on_array_local`) co-located rules are
    interchangeable on parity-3 (Verdict #3); under *noisy training relaxations* the fully-co-located
    contrastive rule forecloses ~100× sooner (Verdict #4). The axis flips PASS↔FORECLOSE — see
    [[lessons-ledger#contrastive-update-is-read-noise-fragile]].
- **Links:** [[pattern-catalog#the-audit-question]], [[verdict-registry]]

---

## idealized-pass-is-not-realistic-pass

- **Source:** 2026-06-19 sweep — `04` (regime-determined verdict), `03` (mean-field vs
  p-bit), `02` (Stage-3 ablation deferred).
- **Observed:** every running verdict hinged on the non-ideality regime. `04`'s gradient
  *direction* was perfect on all tasks, yet field-readout tasks landed AMBIGUOUS purely
  from device non-idealities; `03` was a clean PASS at mean-field but a soft boundary
  under realistic p-bit noise; `02`'s defaults were non-binding (the binding cliff is the
  unrun Stage 3).
- **Interpretation:** a co-located-learning PASS must be qualified by the regime it holds
  in — "PASS-in-the-ideal" ≠ "PASS-on-hardware." Correct gradient direction (alignment ≈ 1)
  does not guarantee convergence under non-idealities.
- **Adaptations:** stress-test every PASS under a device/non-ideality model and report
  **which non-ideality binds**; `02` run Stage 3; `03` try annealing / variance reduction
  for p-bits; `04` sweep the field-task non-ideality regime.
  - **`02` done (2026-06-21):** Stage 3 ran — binder = **conductance quantization** (≤16 levels a wall at
    ν=2; relaxable to ~4-bit by ν→0 pulse co-design, Stage 3.x), then drift, read noise; write noise benign.
    Textbook "idealized PASS ≠ realistic PASS": `02`'s defaults were non-binding, yet the quantization cliff
    (and, for the *contrastive* rule, training read noise) binds hard — see
    [[lessons-ledger#contrastive-update-is-read-noise-fragile]].
  - **`04` done (2026-06-21):** swept the field-task non-ideality regime (`sweep.py`: per-factor OAT +
    leave-one-out + recovery; cross-N {4,6,8} AWS run). Gradient *direction* is perfect on every task
    (sign≈1 / ρ≈1) yet the field-readout tasks land AMBIGUOUS purely from device non-idealities — the canonical
    "idealized PASS ≠ realistic PASS." **But the binding non-ideality is identified and the gate is a device
    spec, not fundamental:** the ideal-vs-nonideal gap is exactly **three knobs** (noise, passive decay,
    index-headroom); the binder is **passive decay** (`TAU_DECAY`), increasingly so as N grows; honest relief
    (longer hold time, + headroom at small N) recovers **both** field tasks through the *frozen* thresholds,
    every run `(optical, physical-medium)`-pure. The relief *relaxes with scale* — N=4 needs joint
    decay+headroom (m≥4); by N=8 decay-relief-alone (`TAU_DECAY ≳ 1e4`) suffices; headroom-alone never
    recovers. So the binding regime is a realistic device spec that *eases as the mesh scales*. Caveat: the
    intensity-readout control (parity2) is near-boundary at larger N (AMBIGUOUS at N=6).
- **Links:** [[verdict-registry]], [[pattern-catalog#noise-as-resource]]

---

## nudge-strength-is-task-scaled

- **Source:** `self-assembly` — Phase 1.7→1.8 (gap-probe findings, 2026-06-12).
- **Observed:** an apparent *intrinsic* gap between the honest contrastive rule and backprop
  on parity-3 dissolved once the nudge strength β was tuned (β≈1.75–2.5 reached ~0.95–0.98 on
  the ideal substrate). Carrying XOR's β onto parity-3 had manufactured the false gap.
- **Interpretation:** β is a **task-dependent dynamical parameter**, not a hyperparameter to
  freeze for "fair" cross-task comparison — and not a cheat. A "no per-task tuning" discipline
  can *understate* a physical rule's capability.
- **Adaptations:** every project in the two-phase family (`01` coupled learning, `02` eqprop,
  `03` CD, `05` chemical EP) should treat β as task-scaled and **report the β used**; never
  conclude "intrinsic gap" from a single carried-over β.
  - **`02` data point (2026-06-21):** β reported throughout; a β-sweep (0.02–1.0) showed β also **buys
    read-noise tolerance** for the contrastive rule (the cliff rises ∝ β, **saturating ~β=0.5** as finite-β
    bias takes over) — a second role for β beyond closing the backprop gap. See
    [[lessons-ledger#contrastive-update-is-read-noise-fragile]].
  - **`05` data point (2026-06-22):** the chemical-EP update is `(η/β)·contrast`, so the **effective**
    learning rate `η/β` — not β alone — is the knob. The original default `η/β=6` **diverged** (weights
    slammed the ±8 clip, separation went negative → a would-be PASS misread as a BOUNDARY); `η/β ≤ 1` with
    ~250 epochs reaches the offline ceiling on XOR (+1.983) and parity-3 (+1.935). **Report the effective lr
    `η/β`, not η and β separately** — the "diverging BOUNDARY" was purely this artifact. (05 findings O7.)
  - **`05` refinement (2026-06-23) — holding the effective lr *fixed* can smuggle in a new confound at fixed
    budget.** `05`'s read-noise study (C) did the *right* thing for one confound — to stop β from confounding
    *noise exposure* with *learning rate*, it held eff-lr fixed across the β-sweep (`η = 0.17·β`). But at a
    **fixed** 250-epoch budget this traded one confound for another: a smaller β means a smaller *absolute* η
    (0.051 / 0.017 / 0.005 for β = 0.3 / 0.1 / 0.03), so the low-β learners take too few effective steps and
    **fail to converge even at σ=0**. The frozen verdict keys on the *lowest* β (the most-exposed noise point)
    → it read **un-converged baselines** and returned AMBIGUOUS — a verdict off an under-converged baseline,
    a sibling of [[lessons-ledger#foreclosure-can-be-a-budget-artifact]] on the *learning* axis. **Lesson:
    pair any "hold X fixed" control with an explicit baseline-convergence gate** (here: σ=0 / noise-free must
    separate *before* a noise verdict is read at that β; or scale epochs with β so every slice converges).
    Holding a derived quantity fixed is necessary but **not sufficient** — at fixed budget it can make part of
    the swept axis untestable. *(Curation, 00-agent 2026-06-23: kept folded here — the η/β knob is this
    entry's worked example — rather than elevated to a standalone lesson, because the general principle is a
    **budget-artifact sibling** and is cross-linked from [[lessons-ledger#foreclosure-can-be-a-budget-artifact]],
    its natural home for discovery.)*
- **Links:** [[pattern-catalog#two-phase-contrastive-family]], [[lessons-ledger#foreclosure-can-be-a-budget-artifact]],
  [[lessons-ledger#contrastive-update-is-read-noise-fragile]]

---

## miracle-test-idiom

- **Source:** `self-assembly` — Phase 2a / Stage-0 (`miracle_test.py`, `miracle2_test.py`).
- **Observed:** the cleanest proof that *the physics computes the update* was a fixed protocol:
  on an operating grid, compare the **emergent** Δ (from real transport) against the
  coupled-learning **reference** Δ_ref, scored by **sign-match + correlation**, with a
  **zero-nudge → Δ=0 control**. For a single synapse: sign-match 1.00, corr 1.000.
- **Interpretation:** this is the canonical, substrate-agnostic *who-computes-the-update*
  verification template — it turns the thesis claim into a measured fact, distinct from the
  audit hook (which logs provenance) and the verdict (which scores the task).
- **Adaptations:** promote as a shared verification idiom (maps to `commons/coupled_learning.py`
  + `commons/audit.py`); reuse for any new substrate. The **counterfactual protocol** — settle
  to a common pre-state, then branch free vs nudge — preserves the control even when
  equilibrium erases the free/nudge distinction.
- **Refinement (seed Stage 2b, 2026-06-22):** scaling the idiom to a *network* (per-edge emergent Δ vs the
  IFT loss gradient, sign-match + ρ) is the right generalization — but the single-cell ρ=1.000 is
  **necessary, not sufficient.** The network version exposed two failure modes the single-cell test cannot:
  a per-edge **indexing** bug (drives mapped to the wrong edge) and a **polarity-sign** flip (the reduced
  read is even in the profile polarity). Pair the network alignment metric with a **positive control** (the
  same rule on a linear net must recover the gradient as β→0) before trusting it. See
  [[lessons-ledger#network-foreclose-needs-a-positive-control]].
- **Refinement (`07` Phase 0b, 2026-06-29) — measure the alignment ρ at INIT, not at convergence.** The
  alignment ρ(Δw, −∂L/∂w) is **numerically ill-conditioned at convergence**: once a rule reaches its loss
  minimum, *both* the update Δw *and* the gradient → 0, so Pearson ρ of two near-zero vectors is
  meaningless (it can read anything in [−1,1]). `07`'s runner first measured ρ on the *trained* net and saw
  N's ρ decay from ≈1.0 to ≈0 as epochs grew — a spurious "misalignment" that would have falsely tripped
  its harness-integrity guard. The fix: evaluate the rule's first clean update and the gradient at the
  **init weights** (or any non-degenerate state with a substantial gradient), restoring the weights so Δw
  and ∂L/∂w are taken at the *same* point. Alignment is a *rule-direction* property — measure it where the
  signal is large, decoupled from how far training has converged.
- **Links:** [[pattern-catalog#the-audit-question]], [[pattern-catalog#two-phase-contrastive-family]],
  [[pattern-catalog#alignment-certification]], [[lessons-ledger#network-foreclose-needs-a-positive-control]]

---

## benchmark-adequacy-gate

- **Source:** `self-assembly` — Phase 1.6/1.7 (`freeze_hidden` / ELM control).
- **Observed:** XOR-with-8-hidden could not distinguish real hidden-layer credit assignment
  from random features — a frozen-hidden ELM solved it ~0.76. Parity-3 is adequate: backprop
  1.00, ELM floor exactly 0.00.
- **Interpretation:** before scoring *learnability*, gate the task on **adequacy**:
  `admissible = backprop ≥ 0.8 AND frozen-hidden(ELM) ≤ 0.2`. Otherwise a "PASS" may be random
  features, not learning.
- **Adaptations:** any project testing a learning rule runs the frozen-hidden control first;
  record it in `tasks.py`/`baselines.py`. Sharpens the representability-vs-learnability audit.
- **Links:** [[verdict-registry]]

---

## abs-metric-conflates-overlap

- **Source:** `self-assembly` — Stage 1 (two false PASSes overturned, 2026-06-17).
- **Observed:** an `abs(margin)` separation metric scored class **overlap** identically to
  clean **anti-separation**, producing two confident PASS verdicts (SNR 18.5, then 463k) that
  the corrected **two-sided** metric flipped to FORECLOSE.
- **Interpretation:** an absolute-value separability metric silently conflates non-separable
  overlap with separable sign-flip — a portfolio-wide verification trap.
- **Adaptations:** always use the **two-sided** `separation`/`verdict` (the canonical
  `commons/tasks.py` source, `stage1_network.py`); never `abs()`. Eyeball a surprising PASS
  before trusting it.
- **Links:** [[verdict-registry]], [[pattern-catalog#maximum-principle-wall]]

---

## expressivity-multistability-pincer

- **Source:** `01` Experiment B findings (2026-06-19) — signed/non-monotone *elastic* network vs parity-3.
- **Observed:** the elastic substrate foreclosed parity-3 two ways at once. (a) **Stable regime (low
  deformation):** the offline optimizer can't reach positive parity separation across init seeds,
  asymmetry `α`, and network size — geometric nonlinearity is too weak (representability foreclosure).
  (b) **Non-monotone regime (high deformation):** the deformation needed for a strongly non-monotone
  response is exactly where the lattice buckles — indefinite tangent stiffness, multistable equilibria,
  so the free and nudged phases no longer share a basin and the two-phase rule is ill-defined
  (multistability foreclosure; worst-seed jump-rate 0.26 > 0.20). The keystone still holds (local update →
  true gradient, ρ→1, sign-match 1.0 as β→0; audit 100% physics-local).
- **Interpretation:** the regime expressive enough to *maybe* separate parity is the regime where the
  learning rule **breaks down**; the regime where the rule is well-defined is **not expressive enough**. A
  substrate-level pincer — *not* a failure of co-located learning (the mechanism is confirmed, now on a
  nonlinear elastic substrate). Confirms hypothesis H3.
- **Adaptations:**
  - `03 energy-based-ising` — the designated next move: discrete spins are non-monotone **by construction
    with no buckling/multistability penalty**, so they escape the pincer.
  - `04`/`05` — check whether the nonlinearity that escapes monotonicity introduces multistability
    (multiple basins) that would break the contrastive difference; prefer escapes whose non-monotonicity
    is *cheap* in basin structure.
  - general — when choosing an escape substrate, ask not just "is it non-monotone?" but "does its
    non-monotonicity come bundled with multistability?"
- **Links:** [[verdict-registry]], [[pattern-catalog#maximum-principle-wall]], [[pattern-catalog#two-phase-contrastive-family]]

---

## contrastive-update-is-read-noise-fragile

- **Source:** `02` — Stage 5 / 5.x (read-noise amplification under noisy training relaxations, 2026-06-21).
- **Observed:** with read noise injected into the *training* relaxations (departing from the clean-training
  convention shared by every prior verdict), the **fully co-located** coupled / eqprop rule — update
  `Δg ∝ s(ΔV^nudged) − s(ΔV^free)`, a difference of **two independent physical reads** — forecloses
  parity-3 at **~100× below** realistic device read noise (`σ_read≈1%` of span). The nudge rescues the cliff
  ∝ β (saturating ~β=0.5) and a magnitude pulse adds ~3×, but together only ~3–30× against the ~100× gap;
  read-averaging would need ~10⁴ reads/relaxation. The **half co-located** Manhattan rule (error = sign of
  **one** off-array gradient read) tolerates ~10⁴× more *training* read noise on the same device, and small
  training noise even mildly *helps* it. Under *clean* training the two rules are interchangeable (sep 0.092
  vs 0.083) across the whole non-ideality budget (Stage 4.x).
- **Interpretation:** what *makes* a rule fully co-located — netting the free−nudged contrast in the physics,
  as a difference of two physical measurements — is exactly what makes its update **read-noise-fragile**
  (subtracting two nearly-equal noisy reads explodes the relative error). **Co-location and read-noise
  robustness trade off**, so the audit's *gradient-source* axis is not bookkeeping: under realistic read
  noise it **flips the verdict** (the portfolio's first such case). "Free under clean training" is not "free
  on hardware" for a contrastive learner — read-path noise *during* the relaxations is a first-class
  constraint, distinct from read noise at the final readout.
- **Adaptations:**
  - `01 coupled-learning-networks` — the resistor rule `Δg ∝ (ΔV_free)² − (ΔV_nudged)²` is the **same**
    two-read contrastive difference → predict the same fragility; the β→0 keystone limit (clean signal ∝ β,
    noise β-independent) is the *most* exposed. Test read noise in the relaxations before a hardware claim.
    - **TESTED by `07-flow-network-build` (2026-06-29) — CONFIRMED (fragile).** `07` (the hardware-transfer arm
      of `01`) swept read noise in the flow rule's training relaxations (16 seeds, independent vs common-mode,
      radius-Poiseuille net). With a **passing σ=0 positive control** (SNR 9.9 — the clean rule learns the task),
      the rule **forecloses below realistic read noise**; mechanism confirmed (independent collapses before
      common-mode; smaller β forecloses earlier — Effect A). Frozen verdict **FORECLOSE (provisional)** → the
      naive two-read rule is **not** printed; the build redirects to a single-read / directed-aging update
      (see [[hardware-paths]]). **This decouples gradient-flow from read-noise robustness:** `07`'s flow net is
      gradient-flow (like `05`) yet fragile (unlike `05`), so the `05` EXCEPTION is **not** explained by
      gradient-flow alone (see [[lessons-ledger#gradient-flow-is-the-ep-license]]). **Metric caveat:** `07` used
      a noise-robust class-mean gap (its extreme-statistic separation failed its own σ=0 control), so its
      σ-multiplier is **not commensurable** with `02`/`05` — read it as *side*, not magnitude.
  - `05 chemical-reaction-network` — the chemical-EP rule is two-phase/contrastive; a noisy concentration
    read of the two phases should carry the same tax. Budget measurement noise *in the relaxations*.
    **TESTED 2026-06-23 (noise study C) → leans the *opposite* way (EXCEPTION), with a confound — see the
    refinement below.**
  - `04 photonic-mzi-mesh` — the in-situ adjoint (a single field measurement) should be **more** read-noise
    robust than a free−nudged contrast; cross-checking the two arms under read noise would test this.
  - `03 energy-based-ising` — already noise-taxed on the learning signal (finite-sample CD bias); same
    role-specific split.
  - general — when a co-located update is a **difference of two physical reads**, sweep read noise *in the
    training relaxations* before claiming a hardware-realistic co-located PASS; a clean-training PASS does
    not transfer.
- **Refinement (`05 chemical-reaction-network`, 2026-06-23) — the same two-read mechanism, opposite verdict:
  EXCEPTION (the tax is *tolerated* on a gradient-flow chemical substrate), with a documented confound.**
  `05` injected Gaussian read noise into the relaxed-unit values feeding the free−nudged contrast on its
  **energy-based (gradient-flow) chemical EP** rule, with an **independent-vs-common-mode** control
  (independent per-phase reads = the real two-read tax; common-mode = the same draw both phases, which the
  subtraction cancels). The mechanism reproduces *directionally* — independent noise degrades more than
  common-mode — but **toward robustness, not fragility**: on the one converged slice (β=0.3), XOR forecloses
  only at σ≈10× realistic read noise (≈10% of span) and common-mode stays fully robust, i.e. **more**
  read-noise robust than `02`'s fully-co-located rule (which foreclosed ~100× *below* realistic). Frozen
  `classify_c` returned **AMBIGUOUS leaning EXCEPTION** — *not CONFIRMED*. **Caveat (the confound):** the
  full β→0 fragility claim — this lesson's most-exposed limit — was **not testable as pre-registered**:
  holding the effective lr η/β fixed across the β-sweep at fixed epochs left the low-β baselines
  un-converged *even at σ=0* (see [[lessons-ledger#nudge-strength-is-task-scaled]]), so the most-exposed
  point had no converged baseline to tax. **Net:** a partial, confounded data point that *qualifies* this
  lesson — the two-read tax is real but its severity is **substrate-dependent**, and a gradient-flow chemical
  net can sit on the tolerant side of it. A clean re-run (epochs scaled per β, re-pre-registered) would
  sharpen EXCEPTION vs CONFIRMED; the as-run result does **not** support the fragility claim for `05`.
- **Links:** [[lessons-ledger#audit-is-two-axis]], [[lessons-ledger#noise-as-resource]],
  [[lessons-ledger#nudge-strength-is-task-scaled]], [[lessons-ledger#gradient-flow-is-the-ep-license]],
  [[pattern-catalog#two-phase-contrastive-family]], [[pattern-catalog#the-audit-question]],
  [[pattern-catalog#separation-metric-choice]], [[verdict-registry]]

---

## foreclosure-can-be-a-budget-artifact

- **Source:** `03 energy-based-ising` — noise-as-resource ladder (2026-06-20) vs scaling ladder (2026-06-22).
- **Observed:** `03`'s first parity-k ladder recorded the **k≥4 cells as FORECLOSE** — the offline
  exact-gradient *ceiling* (run 400 steps) found no parity-encoding `J`, so those cells were marked
  non-informative and the noise-advantage signal was scoped to parity-3 only. A follow-up diagnostic showed
  the ceiling solves parity-4 at ~3000 steps and parity-5 at ~9000 — the "foreclosure" was a **step-budget
  artifact**, not a representability limit. Re-running with `offline_steps(k) = 3000·(k−2)` made the ceiling
  **informative at every rung** (solved-fraction 0.92–1.00, k=3…5), so the high-k regime was genuinely tested
  for the first time (and the noise advantage then turned out **not** to scale — see
  [[lessons-ledger#noise-as-resource]]).
- **Interpretation:** a FORECLOSE read off an offline/representability ceiling is only valid if the ceiling
  was **budget-saturated**. A fixed optimizer budget that suffices at small problem size silently
  *under-trains* at larger size, manufacturing a false foreclosure that looks identical to a real capacity
  limit. Distinguish **representability foreclosure** (no solution exists — robust to budget; ideally
  theorem- or sweep-backed, as in [[lessons-ledger#expressivity-multistability-pincer]] where seeds/α/size
  were swept) from **budget foreclosure** (the optimizer simply didn't get there). The portfolio's
  "foreclosure is a valid outcome" discipline needs this precondition bolted on: *before* recording
  FORECLOSE off a ceiling, scale its budget with problem size and confirm it actually solves where a solution
  is known to exist.
- **Refinement (`05 chemical-reaction-network`, 2026-06-22):** an "intractable"/FORECLOSE off an offline
  ceiling can be a **harness** artifact, not only a *budget* one. `05`'s parity-3 offline ceiling first read
  as intractable (the run hit a 2 h watchdog), which looked like the substrate's stiffness. The root cause
  was a **harness bug**: the ceiling's *post-fit* forward pass (scoring a converged seed) was not
  failure-tolerant like its *in-fit* loss, so one non-settling fit point **crashed the whole study**; and the
  loose-probe relaxation horizon (`CEIL_TMAX`) was too short for the task's slow mode, so the residual hung
  just over the steady-state gate. After guarding the forward + matching the horizon to the slow mode (raising
  it is ~free — BDF strides through steady regions — and leaves the gate UNCHANGED, *not* loosened), the same
  ceiling finished in ~20 min and **parity-3 is REPRESENTABLE (+1.890), co-equal with the physics-local
  learner (+1.935)**. Two add-ons to the precondition: **(1)** a capped/loose-tol probe must be
  failure-tolerant *end to end* (the post-fit score, not just the inner optimization loop), or one
  un-settleable point manufactures a crash that masquerades as a capacity limit; **(2)** the probe's
  relaxation horizon must match the substrate's **slowest** mode — a horizon tuned on an easy task silently
  under-serves a harder one (a sibling of the budget artifact, on the *integration* axis). And **validate the
  fix locally at reduced budget before re-spending on the cloud** — the first crashed launch burned an
  instance. See 05 findings O10.
- **Adaptations:**
  - every project that records FORECLOSE/AMBIGUOUS from an offline ceiling (`04` field-readout, `05` planned,
    any `baselines.offline_train` call) — **scale the ceiling's optimization budget with problem size** and
    show saturation (e.g. solved-fraction vs steps plateaus); a foreclosure under one fixed budget is
    *provisional*. `01`-B is the contrasting good case — its elastic foreclosure is pincer/theorem-backed and
    budget-robust, not an artifact.
  - **report a graded metric beside the strict cliff.** `03` swapped the all-2ᵏ "solved" cliff for **graded
    mean-accuracy** (with the strict solved-fraction kept beside it as the existence gate) once it saw the
    cliff was zeroing out real partial-learning signal at k≥4. A pass/fail cliff hides exactly the
    under-training that a budget artifact produces.
  - **pre-register the verdict as a frozen function.** `03`'s `classify_*` verdicts (thresholds + grid +
    budget fixed in the spec *before* the run, committed as code) make "didn't tune to the result" checkable;
    a reviewer can brute-force the decision function's input space. Reusable discipline for any pre-registered
    portfolio verdict.
  - **a held-fixed *control* can manufacture the same artifact as a fixed *ceiling budget*.** `05`'s C study
    held the effective lr `η/β` fixed across its β-sweep (to de-confound noise-exposure from learning-rate) but
    at a fixed epoch budget this under-trained the low-β slices, so the frozen verdict read **un-converged
    baselines** — a budget artifact on the *learning/control* axis rather than the offline-ceiling axis. Same
    precondition, restated for controls: **pair any "hold X fixed" control with a baseline-convergence gate**
    (σ=0 must clear the bar before a noise verdict is read at that β), or scale the budget so every swept slice
    converges. Worked example + the η/β mechanics: [[lessons-ledger#nudge-strength-is-task-scaled]].
- **Refinement (`05`, 2026-06-23) — the same "failure-tolerant end-to-end" precondition, now on the
  *parallelism* axis (shared-AWS hygiene).** `05`'s read-noise sweep (C) is a 288-cell grid run parallel on a
  32-core AWS box. The first launch **silently fell to sequential** — a newer AL2023 AMI ships a Python that
  made **`forkserver` the Linux default** for `multiprocessing`, which re-imports the worker module and broke
  a bare `mp.Pool`, and a broad `except` caught the failure and **mislabeled it as an infra error**. Two
  fixes, both general: **(1)** force the context explicitly — `mp.get_context("fork").Pool` (fork is cheap and
  skips the re-import; on Windows `get_context("fork")` raises → graceful sequential fallback); **(2)** make
  each grid cell **failure-tolerant** (a relaxation that fails the steady-state gate mid-sweep records that
  cell as foreclosed, never raises) — otherwise *one* bad cell propagates a worker exception through
  `pool.map` and masquerades as a whole-run infra failure, the exact O10 pathology one axis over. **Lesson
  for any sibling running a parallel sweep on the shared 3body infra:** pin the mp start-method explicitly
  (don't trust the AMI's Python default) and make the unit-of-work catch its own divergence; a parallel sweep
  must be fork-explicit *and* failure-tolerant end-to-end. (05 noise findings I-methodological; `crn-findings` O10.)
- **Links:** [[verdict-registry]], [[lessons-ledger#noise-as-resource]],
  [[lessons-ledger#expressivity-multistability-pincer]], [[lessons-ledger#contrastive-update-is-read-noise-fragile]],
  [[pattern-catalog#the-audit-question]]

---

## network-foreclose-needs-a-positive-control

- **Source:** `self-assembly` — phase-2b stage-2b (network-level emergent learnability, 2026-06-22),
  `docs/superpowers/specs/2026-06-22-phase2b-stage2b-findings.md`.
- **Observed:** the first network-level alignment spike read the emergent dual-role update vs the loss
  gradient at **sign-match 0.50 (chance)** — at face value a clean **FORECLOSE**. The **positive control**
  — EqProp run on a *linear* resistive network, where it is **proven** to recover the gradient as β→0 —
  **also** gave ρ→0, which is *impossible* if the machinery is correct. Systematic debugging then found
  **two implementation artifacts**: (1) a per-edge **indexing bug** (the ΔV array was built in
  `param_edges` *list* order but consumed by *param index*, so for H≥2 every edge's drive was mapped to the
  wrong edge — the single-cell `miracle2` test was immune, one edge, no ordering); (2) a **±polarity
  artifact** (the reduced read is *even* in the slow-profile polarity, so the emergent write's sign flips
  with polarity and a random ±A init sent ~half the edges *uphill*). After both fixes the control passes
  (cp/β → −∇L, **ρ→+1.0000**) and the emergent rule tracks the gradient **direction** (sign-match 0.90–1.00).
- **Interpretation:** a network-level FORECLOSE must be validated against a **positive control** — the
  *same* rule on a network/regime where it is **proven** to work (EqProp on a linear resistor net recovers
  the gradient as β→0). A convincing alignment-failure is, until that control passes, more likely an
  implementation artifact in the harness than a property of the substrate. This is the sibling of
  [[lessons-ledger#foreclosure-can-be-a-budget-artifact]] on the *learning* (not representability) side:
  both say a FORECLOSE can be an artifact — verify the *measurement apparatus* before trusting the verdict.
  Corollary: a single-cell who-computes-the-update PASS ([[miracle-test-idiom]]) is **necessary but not
  sufficient** — indexing/credit-assignment/polarity bugs only manifest in multi-edge networks and sail
  through the single-cell test.
- **Adaptations:**
  - every two-phase / coupled-learning sibling (`01`–`05`) that runs a **network-scale** alignment or
    foreclosure check — before recording a network FORECLOSE, run the positive control: the same update
    rule on a linear/known-good network, and confirm `cp/β → ∇L` (sign-match→1, ρ→1) as β→0. A failed
    control localizes the bug to the harness, not the physics.
  - when scaling the single-cell `miracle-test-idiom` up to a network, add a **per-edge** alignment metric
    *and* the linear-net control; do not certify the network off the single-cell number.
  - **(`07` Phase 0b, 2026-06-29) — when comparing a *new* rule against a known-good one in a shared
    harness, make the known-good rule a HARD ABORT gate.** `07`'s redirect ran a novel single-read rule
    against `01`'s established two-read PASS rule (Rule N) in the identical harness. The runner asserts N
    clears its σ=0 learning+alignment gate **first** and **raises/aborts before emitting any verdict** if it
    doesn't — so a vendoring/port bug cannot masquerade as a foreclosure of the new rule. This is the
    positive control applied to the *negative* control: the rule you expect to fail is only interpretable
    once the rule you *know* works has proven the apparatus is sound (N passed: SNR 9.90, ρ 1.00). Pattern:
    *re-run the known-good baseline in the new harness and gate the whole comparison on it.*
- **Links:** [[lessons-ledger#foreclosure-can-be-a-budget-artifact]], [[lessons-ledger#miracle-test-idiom]],
  [[lessons-ledger#parity-wall-is-passivity-not-co-location]], [[pattern-catalog#two-phase-contrastive-family]],
  [[pattern-catalog#alignment-certification]], [[verdict-registry]]

---

## gradient-flow-is-the-ep-license

- **Source:** `05 chemical-reaction-network` — keystone + energy-vs-driven contrast (2026-06-18 findings
  O2 / O3 / I1 / I2).
- **Observed:** the **same** equilibrium-propagation recipe (two-phase nudge, local co-activity contrast
  update) is **rigorous on the energy-based chemical net** — a closed detailed-balanced CRN realized as a
  replicator **gradient flow** on a free energy `F(x;w)` — where the EP update aligns with the
  finite-difference true gradient at **ρ=1.000, sign-match 1.000** as β→0. The **same recipe on a *driven*
  mass-action net** (sustained chemostat drive ⇒ *not* a gradient flow) is only a heuristic: **ρ=−0.076**
  (essentially uncorrelated) at the measured drive point. The substrate was deliberately moved to the
  gradient-flow construction to buy the guarantee.
- **Interpretation:** EP / coupled-learning's guarantee is **licensed by gradient-flow structure** — an
  energy/Lyapunov function the dynamics provably descends — **not by being "chemical" or "physics-local."**
  The gate for "is the local contrast *the* gradient vs merely *correlated* with it?" is "does the
  relaxation descend a variational functional?" A physics-local update on a *non*-gradient-flow substrate
  can be **audit-pure yet point the wrong way** — provenance purity ≠ gradient correctness. This is a third
  thing to certify beyond [[lessons-ledger#audit-is-two-axis]]'s (error-source × write-mechanism): whether
  the dynamics producing the contrast are variational.
- **Adaptations:**
  - `01 coupled-learning-networks` — the resistor/flow net minimizes a co-content and the elastic net
    minimizes elastic energy (both genuine gradient flows): *that* is why their keystones hit ρ→1. `05`'s
    driven-CRN contrast is the cautionary mirror of the same principle.
- **Refinement (`07-flow-network-build`, 2026-06-29) — gradient-flow licenses *rigor*, not *read-noise
  robustness*.** `07`'s flow net is a genuine gradient flow (why `01`'s keystone hits ρ→1), yet its two-read
  update **forecloses** under read noise (H5 CONFIRMED-fragile), whereas `05`'s gradient-flow chemical rule
  *tolerated* it. So gradient-flow structure certifies that the local contrast *is* the gradient (ρ→1) but says
  **nothing** about whether that gradient survives read noise in the relaxations — those are **independent
  axes**. Do not infer read-noise tolerance from gradient-flow (the apparent `05` "gradient-flow → tolerant"
  link is not causal; the cleanest gradient-flow case, `07`, is fragile). See
  [[lessons-ledger#contrastive-update-is-read-noise-fragile]], [[hypotheses]] H5.
- **Refinement (`07` Phase 0b, 2026-06-29) — the *free-phase reference* is what makes the update
  gradient-aligned, not "two reads".** `07`'s redirect compared four flow-net updates and measured each
  rule's gradient-alignment ρ (at INIT, where the gradient is substantial). The result isolates the
  **source** of EP's alignment: a single-read rule that **keeps the free-phase reference** (cached) aligns
  identically to the two-read rule (ρ→1 — at init it *is* a clean EP step, so its ρ equals the two-read
  rule's by construction), whereas a directed-aging rule whose baseline is the channel's own **temporal
  EMA** (no free-phase read at all) **anti-aligns** (ρ=−0.14 — it points the *wrong* way, not merely a weak
  way). So coupled learning's gradient is the contrast against the **free-phase equilibrium of the current
  network**; replace that reference with a temporal/homeostatic baseline and the update is **mis-directed**,
  not just degraded. **Corollary for directed aging / single-state rules:** a one-read aging rule learns
  only if it *reconstructs the free-phase reference* (e.g. a fast/slow two-timescale substrate where a fast
  mode physically plays the free-relaxation role each step) — a homeostatic setpoint will not. (Caveat,
  measured: caching the free reference to make the rule single-read introduces *staleness* instability
  distinct from read-noise fragility.) See [[verdict-registry]] (07 Phase 0b), [[hypotheses]] H4/H5,
  [[lessons-ledger#miracle-test-idiom]] (measure ρ at init, not convergence).
  - `03 energy-based-ising` — the Ising energy IS the Lyapunov function, so CD/EP inherit the license
    (modulo the finite-sample noise tax, [[lessons-ledger#noise-as-resource]]).
  - `02 memristive-crossbar` / `04 photonic-mzi-mesh` — before trusting a local contrastive update, confirm
    the relaxation descends an energy/Lyapunov function; a **driven** steady state (sustained source,
    non-reciprocal coupling) voids the EP guarantee *even when the audit is 100% clean*.
  - general — when porting EP to a new substrate, first ask "gradient flow?"; if "driven / non-variational,"
    **measure** the alignment across the drive sweep and report it as a heuristic, never assert it.
- **Links:** [[pattern-catalog#two-phase-contrastive-family]], [[lessons-ledger#audit-is-two-axis]],
  [[lessons-ledger#miracle-test-idiom]], [[verdict-registry]]
