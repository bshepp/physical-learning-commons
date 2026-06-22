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
    (low copy number) play the same regularizing role?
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
- **Links:** [[pattern-catalog#noise-as-resource]]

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
- **Links:** [[pattern-catalog#two-phase-contrastive-family]]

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
- **Links:** [[pattern-catalog#the-audit-question]], [[pattern-catalog#two-phase-contrastive-family]]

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
  - `05 chemical-reaction-network` — the chemical-EP rule is two-phase/contrastive; a noisy concentration
    read of the two phases should carry the same tax. Budget measurement noise *in the relaxations*.
  - `04 photonic-mzi-mesh` — the in-situ adjoint (a single field measurement) should be **more** read-noise
    robust than a free−nudged contrast; cross-checking the two arms under read noise would test this.
  - `03 energy-based-ising` — already noise-taxed on the learning signal (finite-sample CD bias); same
    role-specific split.
  - general — when a co-located update is a **difference of two physical reads**, sweep read noise *in the
    training relaxations* before claiming a hardware-realistic co-located PASS; a clean-training PASS does
    not transfer.
- **Links:** [[lessons-ledger#audit-is-two-axis]], [[lessons-ledger#noise-as-resource]],
  [[pattern-catalog#two-phase-contrastive-family]], [[pattern-catalog#the-audit-question]], [[verdict-registry]]
