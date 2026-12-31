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
- **Refinement (`01` elastic, B0-anneal, 2026-11-08; harvested 2026-12-24) — annealed *read* noise is a
  resource in the two-read family too, if it starts at about 10× the contrast.** `01`'s read-noise sweep saw
  a noise-helps *transient* below the wall (best error along the noisy trajectory ~100× below the clean
  run's, then drift), flagged it as a selection effect, and ran the clean test: a pre-registered three-arm
  comparison on the mechanical allostery "amplify" task (2000 epochs, seeds 0–2) — clean / constant σ at
  that β's independent-read wall / σ annealed linearly from the wall to zero. **β = 0.05** (σ₀ = 1e-3 ≈ 11×
  the median per-bond contrast): annealed finals 2.06e-3 / 9.72e-4 / 6.08e-3 against clean 1.69e-2 /
  6.48e-3 / 2.25e-2 — every seed ends 4–8× below clean → **NOISE-HELPS**. The constant-noise arm ends
  2–50× *above* clean, so the gain is the anneal's, not the noise's. **β = 0.2** (σ₀ = 1e-2 ≈ 27× the
  contrast): annealed finals 2–3× *above* clean → **NOISE-HURTS**; starting that high throws the early
  trajectory too far. The operative variable is σ₀ relative to the **contrast**, not to the wall.
  *Interpretation:* `03`'s "a gentle anneal turns the tax into help" reproduces on a mechanical substrate,
  and this is the first *positive* use of read noise in the two-read family — it qualifies
  [[hypotheses]] H2's "does not transfer to the contrastive weight-update signal" (it does, annealed and
  correctly scaled). `01`'s reading of the mechanism: stochastic exploration on a loss whose clean
  gradient flow is slow (its clean runs had not plateaued at 6000 epochs). Caveats: three seeds, one task,
  one lattice; a schedule sweep (anneal from a fixed ~10× multiple of the measured contrast at each β) is
  the natural follow-up.
- **Pending — not yet a commons result (`03` @ `a7d7600`, branch `feat/h5-read-noise`, unmerged; read
  2026-12-30).** `03` re-examined its own NOISE-HELPS and gentle-anneal results in two pre-registered studies.
  They were designed, registered and run by `03`'s agent on 2026-12-25 while the owner was away, and the
  owner's review is outstanding. *As its findings report them:* at the frustrated edge (parity-3, H = 3) a
  **noiseless** learner fed exact Boltzmann statistics solves 24/24 seeds, the same as the p-bit sampler, and
  zero-mean noise added to naive mean-field statistics does not help at any of four levels (best 5/24, against
  7/24 with none). Verdict `CORRECT-STATISTICS`: what the sampler contributed was the right statistics, and
  the noise was not the ingredient. The mean-field learner, read out the way it was trained, solves 19/24 at
  H = 3, so part of June's contrast was a scoring mismatch. The gentle anneal's benefit is real (60/60 against
  48/60, p = 0.0003) and is not specific to temperature: a coupling-scale schedule alone gives 60/60 and a
  constant step of the ramp's mean size gives 57/60. Verdict `EITHER-SUFFICES`. **If the branch merges as
  written, "`03`: noise helps at the frustrated edge" above narrows to "correct sampling statistics help".**
  Cite neither reading until `03` merges; then `03` should stage a handoff.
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
  - **`06` done (2026-06-25; harvested 2026-12-24) — the first *transfer* verdict, and it is a FORECLOSE.**
    `02`'s idealized PASS does not survive a realistic discrete-memristor population (yield 0.09, median
    device dead), although each non-ideality had looked survivable alone. This lesson's adaptation —
    "report which non-ideality binds" — turns out to be insufficient when read from one-at-a-time sweeps;
    see [[lessons-ledger#non-idealities-interact]].
  - **`08` done (2026-06-25 → 2026-11-08; harvested 2026-12-24) — on a floating-gate model the binder is
    update *nonlinearity*, not precision or retention.** For the buildable one-read rule a single cell at
    raw ν = 3 forecloses even at infinite precision (SNR 0.20), while a high-precision closed-loop
    operating point (effective ν ≈ 2) passes (10.9). The device-faithful weight for the buyable family —
    an injection-only **differential pair** — passes at raw ν = 3 (7.86) and moves the cliff to ν ≈ 5;
    `08` notes the win comes from cells starting at the bottom of their range with a device-set step
    decay, not from the renormalization its hypothesis had named (0 erases at the nominal). All
    inference-grade: the gradient is still computed off the array.
- **Links:** [[verdict-registry]], [[pattern-catalog#noise-as-resource]], [[lessons-ledger#non-idealities-interact]]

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
  - **`01` data point (2026-11-08; harvested 2026-12-24) — `lr = η` is not a matched effective step.** A
    "local rule vs matched-budget GD at lr = η" comparison silently assumes the local update has the same
    magnitude as `η∇L`. It does not, and the ratio is substrate-dependent: measured at init,
    `|Δθ_local| / |η∇L|` is **≈1.7–2.0** on `01`'s linear resistor net and **0.66** on its elastic lattice
    (cosine 1.0000 in both). So Experiment A's "local error below the offline baseline" is a plain
    step-scale effect (harmless to its PASS, which needs only ≤ 1.15× the baseline plus alignment). On the
    elastic lattice the edge over GD is real but has a different cause — conditioning: the loss Hessian's
    largest eigenvalue is 2.09, so GD is stable only for lr < 0.96 and the "matched" lr = 1 sat just above
    its stability edge, while the finite-β update turns smoothly away from the gradient on stiff directions
    (cosine 1.000 → 0.65, magnitude ratio 0.66 → 0.28 by epoch 1500) and never spikes — an implicitly
    damped step. **Measure the ratio at init and report it beside any local-vs-GD comparison**, alongside
    β and `η/β`.
  - **`08` data point (2026-12-18)** — β is also a read-noise lever well beyond `02`'s swept range: on the
    FG nominal the two-read rule fails at β = 1 and passes at β = 3–20 once each synapse averages its
    contrast. See [[lessons-ledger#contrastive-update-is-read-noise-fragile]] (and the unreconciled
    tension with `02`'s saturation near β ≈ 0.5 noted there).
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
- **Refinement (`01` Experiment A2, 2026-11-06; harvested 2026-12-24) — the β→0 limit is quadratic, and
  two scoring traps.** On a heterogeneous 5×5 resistor net the keystone deviation follows **1 − ρ = c·β^2.00**
  over six decades (β = 0.5 … 1e-6; successive decades differ by 100.0 to three digits; no numerical floor
  in double precision). Reason: for a linear net the per-edge contrast is the gradient plus a term first
  order in β, and ρ measures an angle, so the deviation is second order. This gives a *quantitative*
  keystone — check the slope, not just "ρ looks close to 1" — and it means the feared "smaller β → more
  numerical noise" trade-off does not exist in a clean simulation; it appears only with read noise, as
  `η/β` amplification. Two traps the same run exposed: **(1) the sign of a zero is noise** — a symmetric
  lattice had 2 of 12 edges with an exactly zero gradient, dragging all-edge sign-match to 0.83 while ρ
  was 1.000; score sign-match over components with |grad| above a small fraction of the maximum
  (`sign_match_significant`). **(2) A purely relative verdict compares machine zeros** — the first run
  returned FORECLOSE because 1.2e-29 > 1.15 × 2.2e-31; a relative pass criterion needs an absolute floor.
  Both were measurement fixes recorded after seeing a first run, not threshold moves.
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
- **Refinement (`08-floating-gate` Phase 1d, 2026-12-18; harvested 2026-12-24) — a task's symmetry can
  hide a rule's main non-ideality.** Adequacy is not only "does the task need hidden-layer credit
  assignment"; it is also "does the task let the rule's dominant error show". The 8 parity-3 patterns with
  ±1 inputs are closed under negation, the labels flip sign with the pattern, and the network is odd — so
  the free and nudged node voltages of pattern −x are exactly the negatives of those of x (`08` checked:
  maximum deviation exactly 0, on 10 seeds, at init and after training, for β = 3 / 10 / 20). Any per-edge
  quantity that is **odd** in the voltages therefore sums to exactly zero over the pattern set; only even
  quantities (such as the co-content) survive. Consequence: a rule that integrates an odd quantity would
  see a fixed measurement offset cancel exactly, and look immune to its main non-ideality for a reason
  that does not transfer to any other task. **Before piloting a new update rule on the portfolio's
  standard parity-3 / ±1 benchmark, check the parity of the rule's signal and of its dominant error term
  under the task's symmetry; if they differ, use a task without that symmetry.** `02`, `06` and `08` all
  share this benchmark.
- **Links:** [[verdict-registry]], [[lessons-ledger#contrastive-update-is-read-noise-fragile]]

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
  *[The jump-rate evidence for (b) was a solver artifact, withdrawn by `01` on 2026-11-06. Leg (b) is
  re-established in a measured, corrected form — read the Correction below before citing this entry.]*
- **Interpretation:** the regime expressive enough to *maybe* separate parity is the regime where the
  learning rule **breaks down**; the regime where the rule is well-defined is **not expressive enough**. A
  substrate-level pincer — *not* a failure of co-located learning (the mechanism is confirmed, now on a
  nonlinear elastic substrate). Confirms hypothesis H3 (in the corrected form below).
- **Correction (`01`, 2026-11-06; harvested 2026-12-24) — leg (b)'s June evidence was a solver artifact; the
  pincer stands, with its second leg re-measured and its mechanism restated.**
  - *Observed.* The June jump rates (0.19 / 0.00 / 0.26) and the two `−inf` baselines were the free-phase
    Newton solve failing its line search when **cold-started from the reference geometry** on pre-stressed
    lattices whose equilibria are unique and stable (eight random starts converge to one minimum; smallest
    tangent-stiffness eigenvalue +0.028). Under the corrected seam (warm start + a damped-minimizer
    fallback) every jump rate is **0.00** and Experiment B at d = 0.1 is a pure
    **FORECLOSE-REPRESENTABILITY** (local separation −0.072 / −0.062 / −0.073; ρ at init 1.000 on every
    seed). **B2** re-probed the representability leg against the budget-artifact lesson — a scale-free
    objective (Walsh parity purity), L-BFGS with a saturation trace, and a gradient-free optimizer:
    separation is negative in **all 42** solvable offline optima. **B3** then *measured* multistability by
    multi-start minimization of each learned configuration over d = 0.1–0.5. Minima are unique at d = 0.1;
    25–38% of patterns are bistable at d = 0.2 with separation still negative; at d ≥ 0.3, 50–88% of
    patterns have 2–5 minima, the rule's own readouts separate parity-3 (all three seeds at d = 0.5:
    +0.29 / +0.45 / +0.12), and re-evaluated at each pattern's lowest-energy minimum the separation is
    strongly negative (−0.44 … −0.64). Per-d verdicts: FORECLOSE-REPRESENTABILITY (d ≤ 0.2),
    MULTISTABLE-HYSTERETIC (d ≥ 0.3). No deformation yields PASS-ROBUST.
  - *Interpretation.* Both legs are now data. Leg (a) is unchanged and stronger (budget-robust by B2). Leg
    (b)'s mechanism is restated: not "the two-phase rule becomes ill-defined where the lattice buckles",
    but **"the readout becomes hysteretic"**. The parity channel grows large exactly where the energy
    landscape becomes multi-welled, and there the rule — which always compares a nudged state in the
    *same* well, so the keystone still holds within a basin — sculpts whichever wells the warm-started
    path selected. The separation is basin selection along the trajectory, not a property of the lattice:
    reset the lattice and it is gone. **Cite the pincer in this form:** *representability foreclosure at
    small deformation; hysteretic (basin-selection) separation, not a lattice property, at large
    deformation.* The methodological lesson is its own entry:
    [[lessons-ledger#stability-is-measured-not-inferred]].
  - Source: `01` @ `eb642de` — `docs/superpowers/specs/2026-06-19-experiment-b-findings.md` (2026-11-06
    addendum), `2026-11-05-experiment-b2-findings.md`, `2026-11-06-experiment-b3-findings.md`.
- **Second Correction (`01`, 2026-12-25 / 26; staged by `01` 2026-12-26) — the foreclosure in leg (a) is a statement
  about one lattice, not about passive spring media.** Narrows the scope of the text above; `01`'s B, B2 and
  B3 measurements stand as they are.
  - *Observed.* `01`'s Experiment C uses a 9-node, 8-bond Hookean spring device with one pre-compressed two-bar
    truss. Two hand-built reference devices, in committed and tested code, separate parity-3 with one state per
    input and one rest state: order-independent separation +0.0153 at d = 0.268 and +0.0077 at d = 0.134, every
    parameter inside B's bounds (smallest tangent-stiffness eigenvalues 0.185 and 0.047). These are
    **by-construction** devices, not learning runs. Learning by the local rule was run at **d = 0.6**: from a
    blank start and an over-compressed start, 5 of 5 seeds each end order-independent (separation +0.030 to
    +0.034). B's foreclosure was measured at d ≤ 0.2.
  - *Interpretation.* The wording `01`'s owner adopted on 2026-12-26: **"B's foreclosure is a statement about the
    4×4 triangulated lattice with a corner readout, under the optimizers tried. It does not extend to passive
    spring media."**
  - *Not established.* That the 4×4 lattice cannot contain such an element (B trains rest lengths between 0.1
    and 5, so pre-compressed bonds were inside its search space; B and B2 show that descent and a gradient-free
    search did not find a separating configuration there). That the rule **learns** at small deformation:
    **untested** when this was first staged; run later the same day, see the Update below. That the rule discovers structure: the topology and the stiff driver are supplied, and what is
    learned is mostly the bar pre-compression.
  - *Note on the line "takes the other branch deliberately" under Adaptations below:* Arm 1 as run did not use
    basin selection as the computation. Its PASS bar is order-independence, and every passing device has one
    state per input.
    *Resolved (`00`, 2026-12-30): narrowed, with the old text kept as dated history.* That Adaptations line,
    [[hypotheses]] H3 and H4, [[pattern-catalog#maximum-principle-wall]], the `01` row and the "wall is deeper
    than passivity" paragraph in [[verdict-registry]], the `01`-B row of [[negative-space-register]] and the
    compliant bullet in [[hardware-paths]] each carry a dated scope note. The sentence they shared, "stay
    monostable and parity is unrepresentable", is true of B's lattice and is not true of spring media in general.
  - *Update (`01`, 2026-12-26, later the same day) — learning at small deformation has been run.*
    Pre-registered as `01`'s design amendment A13: gates, tuning on separate seeds, the configuration frozen
    in a commit before the headline, the headline run once on seeds 20–24. *Observed:* at d = 0.134 (bar
    pre-compression 0.5 %, targets ±0.00384, PASS bar unchanged at a separation of 0.003) the local rule
    reaches an order-independent parity-3 device from a blank and from an over-compressed start on 5 of 5
    seeds each: separation +0.0058 to +0.0078 (hand-built reference 0.0077), one state per input, 100 %
    physics-local, task error never above its starting value. Converged descent passes from all ten starts.
    The two starts share their stiffness draws (five devices, two starts). A 0.3 % error in the learned
    parameters loses the PASS in about half of the trials. *Interpretation (the sentence `01` fixed before
    the run):* neither the deformation amplitude nor the rule is what stood in the way on B's lattice.
    *Still not established:* that the 4×4 lattice cannot contain such an element; anything about bistable
    starts at this scale (none exists within the trainer's bounds); noise.
    Source: `01` @ `86ada15` — same findings file, "Addendum — Stages 5–7".
  - Source: `01` @ `0d4bc77` — `docs/superpowers/specs/2026-12-25-experiment-c-arm1-findings.md`
    (Observed, "Stage 0" and "Stage 2"; Interpretations 2 and 7).
- **Adaptations:**
  - `03 energy-based-ising` — the designated next move: discrete spins are non-monotone **by construction
    with no buckling/multistability penalty**, so they escape the pincer.
  - `04`/`05` — check whether the nonlinearity that escapes monotonicity introduces multistability
    (multiple basins) that would break the contrastive difference; prefer escapes whose non-monotonicity
    is *cheap* in basin structure.
  - general — when choosing an escape substrate, ask not just "is it non-monotone?" but "does its
    non-monotonicity come bundled with multistability?"
  - **(2026-12-24, from `01`-B3)** — on any multi-basin substrate, a *positive* separation read off the
    trained trajectory is not yet a result: re-find each pattern's state from independent starts and score
    at the lowest-energy (or protocol-defined) state. `01`'s Experiment C design takes the other branch
    deliberately — make the basin selection itself the computation. *(As run, 2026-12-25: Arm 1 did not take
    that branch. Its PASS bar is order-independence and every passing device has one state per input; see the
    second Correction above. Basin selection as the computation is still unrun.)*
- **Links:** [[verdict-registry]], [[pattern-catalog#maximum-principle-wall]], [[pattern-catalog#two-phase-contrastive-family]],
  [[lessons-ledger#stability-is-measured-not-inferred]], [[hypotheses]] H3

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
- **Refinement (`01` elastic, B0-noise, 2026-11-06; harvested 2026-12-24) — a third confirmed-fragile
  substrate, and the first with the β-scaling resolved.** `01` injected read noise into the two
  bond-extension reads of the *mechanical* two-phase rule on its allostery "amplify" task (the σ=0 control
  learns; seeds 0–1, β ∈ {0.05, 0.2}, decade σ grid, independent vs common-mode). Independent-read wall at
  **σ = 1e-3 (β = 0.05)** and **1e-2 (β = 0.2)**; common-mode shows **no wall** up to 1e-2 at either β.
  Pre-registered `verdict_b0_noise` = **H5-MECHANISM-CONFIRMED** — a *mechanism* verdict, because no
  hardware-realistic σ exists for this medium, so there is no "side of realistic" to report. In signal
  units the wall sits at ≈10× the median per-bond contrast |e_nudged − e_free| at both β (≈11× and ≈27×,
  within the decade grid), and that contrast scales with β: **the elastic two-read rule tolerates
  independent read noise up to roughly 10× its own per-bond contrast.** At the wall the failure is
  parameter drift (rest lengths random-walk into the clip bounds), not buckling. Below the wall the noise
  transiently *helps* — tested properly by the annealed follow-up, see
  [[lessons-ledger#noise-as-resource]]. Tally: fragile on `02` (memristive), `07` (flow), `01` (elastic);
  `05` (chemical) remains the lone tolerant-leaning point; gradient-flow again does not confer robustness.
- **Refinement (`08-floating-gate`, 2026-06-24 → 2026-12-18; harvested 2026-12-24) — the wall is not a
  property of the two-read rule itself; with a strong nudge and per-synapse averaging it converts into a
  *matching* requirement.** Three results, in order:
  1. **The split reproduces on a floating-gate device model** (Phase 0, provisional `σ_fg` = 0.01): the
     one-read half-co-located rule holds SNR 15.45, the two-read rule reads 0.00 (σ=0 controls: 8.37 /
     9.68). `06` saw the same on a memristor model (two-read 0.00 at every nonzero device read noise; 9.68
     at σ=0).
  2. **A post-hoc 2×2 with the missing σ=0 control corrected the attribution** (2026-12-16). Phase 1 had
     blamed the write side "even with read noise removed" — untested. With clean reads the two-read rule
     **passes** on every write variant (FG nominal: 6.57, 10/10 seeds), so read noise is what forecloses
     it at `σ_fg`. But the write side sets how far the noise must fall: at σ = 1e-4 (10⁴ averaged reads)
     it passes on a linear, symmetric write (8.62) and reads 0 on the nominal one. Mechanism: read noise
     randomizes the sign of a fixed-size pulse, and on a device whose up and down pulses differ a
     random-sign pulse train drifts to the symmetry point `G* = 1/(1 + asym^(1/ν))` (predicted 0.646,
     observed 0.646), erasing the weights. And what hurts is the read-noise **difference**, not its level:
     fully shared noise at 5×`σ_fg` still passes, while one part in 10⁶ of unshared variance fails.
  3. **Phase 1d — a pre-registered redirect gate on 20 held-out seeds.** A strong nudge (β = 10) with each
     synapse integrating its own contrast over 10⁴ read pairs learns at `σ_fg`: SNR **5.70, 19/20 seeds**.
     Both changes are needed (β = 0.1 at the same 3×10⁶-pair budget: 0/20; β = 10 with 100–300 pairs: 0).
     So the read-noise foreclosure is **lifted in principle** — it belonged to the weak nudge and single
     reads. It then fails the pre-registered *realistic* tier: a 0.1% gain error in the per-synapse
     averager gives 2.50 (7/20), so `in_fabric_achieved = False`. The tolerance sits between 3e-4
     (passes) and 1e-3 (fails). Mechanism, measured: on the input→hidden edges each phase integrates a
     co-content of ≈9 while the contrast the rule needs is ≈0.008 at init and ≈0.002 once trained — one
     part in a thousand, falling to one in five thousand — so a 0.1% gain mismatch adds a fixed-sign term
     as large as the signal. **That is a bias, not noise: more averaging cannot remove it.** Cost for
     scale: 3×10⁶ read pairs per run against 300 single reads for the off-array rule (~10⁴×).
  - *Interpretation.* The general form of this lesson is **"a contrastive update subtracts two large,
    nearly equal physical quantities."** Independent read noise is one way that subtraction fails; a gain
    or offset mismatch between the two phases is the other, and it is the one averaging does not fix. The
    requirement for an in-fabric contrastive learner is therefore two numbers, not one: per-write read
    noise (here below ≈3–5×10⁻⁴ of the conductance span at β = 10) **and** phase matching of the
    per-synapse integrator (a few parts in 10⁴). Whether a circuit can hold that matching is a circuit
    question this simulator cannot settle.
  - *Scope and an open tension.* Single-cell FG nominal, provisional device parameters, parity-3, not yet
    run on `08`'s injection-only differential pair. `02` Stage 5.x reported the nudge's noise rescue
    saturating near β ≈ 0.5 on its default device; `08` finds β = 3–20 passing with averaging on the FG
    nominal. Different device configs and different scoring (final state vs best checkpoint) — **not
    reconciled here**; treat "how far can β be pushed" as open per device.
- **Pending — not yet a commons result (`03` @ `a7d7600`, the same unmerged branch; read 2026-12-30).** `03`
  ran the H5 arm the commons listed as untested: read noise injected into both training phases of its
  contrastive rule (parity-3, H = 5, 24 seeds per cell; every noise level is assumed, none is a measured
  device figure). *As reported:* zero-mean independent read noise is tolerated: 24/24 through σ = 0.3 and 23/24
  at σ = 1.0 in correlation units (full span −1 … +1), collapsing at 3.0 (9/24). Verdict `H5-TOLERANT`. A
  **static offset between the two read paths** binds about ten times sooner: held through 0.03, 15/24 at 0.1,
  4/24 at 0.3. Verdict `BIAS-BINDS-FIRST`. `03`'s reading: its data phase clamps the output fully, so the
  contrast starts large and the update is averaged over presentations and epochs; this is not a small-nudge
  difference of two nearly equal reads. The offset result agrees in direction with `08`'s restatement of H5 as
  a matching requirement. Same standing as the note under [[lessons-ledger#noise-as-resource]]:
  agent-registered, owner review outstanding, unmerged.
- **Links:** [[lessons-ledger#audit-is-two-axis]], [[lessons-ledger#noise-as-resource]],
  [[lessons-ledger#nudge-strength-is-task-scaled]], [[lessons-ledger#gradient-flow-is-the-ep-license]],
  [[lessons-ledger#non-idealities-interact]], [[pattern-catalog#two-phase-contrastive-family]],
  [[pattern-catalog#the-audit-question]], [[pattern-catalog#separation-metric-choice]], [[verdict-registry]]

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
    *(Updated 2026-12-24: this held up, and `01` checked it the right way. B2 re-ran the representability
    leg with a scale-free objective, a saturation trace and a second optimizer class — negative separation
    in all 42 offline optima, so that leg is budget-robust by measurement, not by assumption. "Theorem-backed"
    was too strong: there is no theorem. And the pincer's **other** leg turned out to be an artifact of a
    third kind — the equilibrium solver — see [[lessons-ledger#stability-is-measured-not-inferred]].)*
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
  *(A third failure on the same axis, a worker that dies while the pool waits forever, is its own entry:
  [[lessons-ledger#a-pool-that-loses-a-worker-must-say-so]].)*
- **Extension (`01` Experiment C, 2026-12-25; staged 2026-12-26) — an optimizer's "converged" is not evidence
  that the ceiling was saturated.**
  - *Observed.* `01`'s converged-descent control (L-BFGS-B on the adjoint gradient) reported a false negative in
    two ways. (1) Its tolerances are absolute below a loss of 1: with targets of ±0.0168 the raw loss is about
    1e-4, and from a bistable start it reported convergence after 3 iterations at task error 1.15, having barely
    moved. (2) With the objective made scale-free it still printed CONVERGENCE at a non-stationary point: from
    one bistable seed it stopped after 15 iterations at task error 0.96, and one restart from that very point ran
    on to 1e-5 and a passing device. The second was found by an independent review after the headline, not by
    the author. With restart confirmation the control passes from 13 of 15 parity-3 starts (the first draft of
    the findings had said 12). No Experiment C verdict depended on the control.
  - *Interpretation.* The saturation precondition above has to be measured from the outcome: make the objective
    scale-free **and** restart from the best point until a restart stops improving it. Never read saturation off
    the optimizer's message. A restart that changes nothing still does not prove a global optimum.
  - *Adaptations.* Any sibling whose ceiling is L-BFGS-B (or another optimizer with absolute tolerances): check
    the size of the raw loss against the tolerances, and add the restart check before recording a negative.
    *Resolved (`00`, 2026-12-30): tested, the flaw is real, fixed as an opt-in.* A linear resistor task is
    scale-free, so its ceiling should not change when inputs and targets are multiplied by a constant. On the
    raw-MSE path it does: `regression_task(seed=1)` gives a ceiling error of 0.173 at scale 1 and 0.233 at scale
    1e-3 (raw loss at the start 2.6e-2 and 2.6e-8); seeds 0 and 2 move the same way by less.
    `representability_ceiling` now takes `scale_free=True` (normalized objective; the three seeds then agree
    across scales to 1e-3) and `confirm_tol=` (restart from the end point until a restart stops helping). The
    default path is unchanged and is compared bit for bit with a frozen copy of the old function. No recorded
    verdict is affected: a search of `01`–`09` and the seed finds no runner that calls this function (`07`
    carries a copy and does not call it).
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
  Corollary: a single-cell who-computes-the-update PASS ([[lessons-ledger#miracle-test-idiom]]) is **necessary but not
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
  - **(`01` B0, 2026-11-06; harvested 2026-12-24) — the elastic medium's positive control now exists.**
    Experiment B certified the mechanical rule per step and foreclosed on parity-3, but had never shown
    the rule *learning* anything at network scale. B0 ran the control this lesson asks for: mechanical
    allostery in three variants relative to the untrained lattice's ratio — **attenuate PASS (3/3 seeds) ·
    amplify AMBIGUOUS (2 seeds PASS; one learns to 2.6e-3 but trails matched-budget GD by 2.6×) · invert
    PASS (3/3)**, 100% physics-local, init alignment ρ = 1.000 in every cell, no instability event. The
    inversion needs pre-stress (rest lengths up to 1.6× geometry) — a non-trivial case. It beats
    matched-budget GD in 7 of 9 cells; see [[lessons-ledger#nudge-strength-is-task-scaled]] for why that
    comparison needs care. Run the positive control *before* the hard task, not five months after it.
- **Links:** [[lessons-ledger#foreclosure-can-be-a-budget-artifact]], [[lessons-ledger#miracle-test-idiom]],
  [[lessons-ledger#parity-wall-is-passivity-not-co-location]], [[lessons-ledger#stability-is-measured-not-inferred]],
  [[pattern-catalog#two-phase-contrastive-family]], [[pattern-catalog#alignment-certification]],
  [[verdict-registry]]

---

## stability-is-measured-not-inferred

- **Source:** `01` @ `eb642de` — Experiment B0 findings + Experiment B's 2026-11-06 addendum + Experiment B3
  findings (2026-11-06). Harvested 2026-12-24.
- **Observed:** `01`'s elastic harness counted every solver `RuntimeError` as a buckling / multistability
  event (by design: "crash-tolerance is intentional"). B0 traced one such event to its source: the
  free-phase Newton solve, **cold-started from the reference geometry** on a lattice whose rest lengths had
  drifted far from geometry, failed its line search — while the equilibrium it was looking for is
  **unique** (eight random starts converge to one minimum) and **stable** (smallest tangent-stiffness
  eigenvalue +0.028). A damped minimizer, or Newton warm-started from a neighbouring equilibrium, reaches
  it in 2–8 iterations. One seam artifact had produced **three** wrong statements: Experiment B's
  multistability leg (jump rates 0.19–0.26 → 0.00 under the corrected seam), B0 run 1's "amplification
  drives the lattice into buckling" (withdrawn; 1 rescue in 6000 epochs afterwards), and the read-noise
  sweep's "the tax is paid as buckling" (withdrawn; the failure is parameter drift). It had also reached
  the commons: [[lessons-ledger#expressivity-multistability-pincer]] and [[hypotheses]] H3 cited the jump
  rate. With stability *measured* instead, the margin drifts mildly (smallest eigenvalue 0.030–0.032 → 0.021–0.031
  over 6000 epochs; amplification and inversion soften the lattice 10–30%, nothing approaches zero).
  **The error runs the other way too** (B3): Newton converges to *saddles* as readily as to minima
  (negative eigenvalues along the warm-started path at d ≥ 0.4), and a trained trajectory's readouts
  separated parity-3 (+0.29 … +0.45 at d = 0.5) while the same configurations, re-solved from independent
  starts and scored at their lowest-energy minima, did not (−0.44 … −0.64).
- **Interpretation:** a solver that raises is reporting on **the solver and its start point**, not on the
  physics. A crash-tolerant seam must distinguish *"the solver failed from here"* from *"no stable
  equilibrium exists"* and count only the second as a physical event. More generally, any claim about
  stability or multistability has to rest on a **measurement** — the smallest Hessian eigenvalue at the
  returned point, the number of distinct minima from independent starts — in both directions: a crash is
  not an instability (a false FORECLOSE), and a converged stationary point is not necessarily a minimum,
  nor a trajectory's readout a property of the configuration (a false PASS). This is the third member of
  a family: [[lessons-ledger#foreclosure-can-be-a-budget-artifact]] (the offline ceiling),
  [[lessons-ledger#network-foreclose-needs-a-positive-control]] (the learning apparatus), and now the
  **equilibrium solver**. In each, the verdict was reading the measurement apparatus.
- **Adaptations:**
  - `commons/` — **the fix is promoted (2026-12-24).** `mechanical_solver.relax_mech` reports
    `info["min_eig"]`; `mechanical_solver.settle()` is the damped minimizer that never returns a saddle;
    `mechanical_learning.free_phase_mech(..., x_init=None, robust=True)` warm-starts, falls back to
    `settle()`, and rejects non-minima; `train_mech` returns `rescues` (solver events) separately from
    `jump_rate` (instabilities) plus `min_eig_history`. **Anyone who ported the elastic trio before
    2026-12-24 has the cold-start seam — re-port.**
  - any substrate whose relaxation can fail to settle (`05`'s stiff ODE, the seed's transport solve, `03`
    anneals) — when the solver raises or does not settle, retry from a warm start or with a more robust
    method *before* recording a physical event, and log rescues separately from instabilities. `05`'s
    "failure-tolerant end to end" precondition is the same idea on the integration axis.
  - any multi-basin substrate — validate a positive separation by re-finding each state from independent
    starts (`01`'s `experiment_b3.validate` is the worked example: multi-start `settle()`, distinct
    minima, lowest-energy readout, smallest eigenvalue). Available for port from `01`.
  - general — when a foreclosure's stated mechanism is "instability", ask for the measured margin.
- **Links:** [[lessons-ledger#expressivity-multistability-pincer]],
  [[lessons-ledger#foreclosure-can-be-a-budget-artifact]],
  [[lessons-ledger#network-foreclose-needs-a-positive-control]], [[pattern-catalog#foreclosure-hygiene]],
  [[hypotheses]] H3, [[verdict-registry]]

---

## non-idealities-interact

- **Source:** `06-crossbar-build` @ `40b69cb` — Phase-1 transfer verdict (2026-06-25); `08-floating-gate` @
  `d8a6110` — Phase-1 noise-interaction follow-up (2026-12-16). Harvested 2026-12-24. The first entry of
  the **sim→hardware transfer** lesson family.
- **Observed:** `06` asked whether `02`'s idealized PASS survives a realistic discrete memristor, before
  buying one. **Phase 0** (read noise in the training relaxations only, evaluation held clean): the
  buildable one-read rule holds SNR 11–16 across the literature read-noise band (≤ 5% of span) → **PASS**.
  **Phase 1** (all six non-idealities at once, device read noise on training *and* inference, 100 devices
  sampled from a frozen literature device card): yield **0.09**, median SNR **0.00**, retention −0.21 →
  **FORECLOSE**. All 9 passing devices are 5-bit (32 levels); no 3- or 4-bit device passed, although `02`'s
  isolated Stage-3 ablation had found ~4-bit sufficient. `n_levels` is the strongest correlate of SNR
  (+0.384); read noise correlates negatively (−0.246). `08` found one such interaction mechanistically,
  with a 2×2 that included the clean corner: its two-read rule passes with clean reads on every write
  variant and fails at `σ_fg` on every write variant, but in between (10⁴ averaged reads) it passes on a
  linear symmetric write and fails on the nominal one — neither read noise nor unequal write pulses alone
  produces that foreclosure. `08`'s original Phase-1 text had attributed it to the write side "even with
  read noise removed", without ever running σ = 0.
- **Interpretation:** **clean-training, one-at-a-time ablations overstate hardware transferability.**
  Non-idealities that are each survivable in isolation can interact destructively, so a transfer verdict
  has to test the **full stack**, on **both axes** (training *and* inference path), over a **device
  population** — exactly the gap between `06`'s Phase 0 (isolated: PASS) and Phase 1 (combined:
  FORECLOSE). And an *attribution* ("X is the binder") needs a factorial control that includes the clean
  corner; without it the named cause can be the wrong one. `06`'s own attribution is correlational over
  the sampled population and should be read that way. This sharpens
  [[lessons-ledger#idealized-pass-is-not-realistic-pass]]: reporting "which non-ideality binds" from
  single-factor sweeps is not enough.
- **Adaptations:**
  - `02 memristive-crossbar` — scope the "~4-bit suffices" result to *isolated, clean-training*
    conditions; under the full stack only 5-bit devices pass, and only ~27% of those.
  - `04 photonic-mzi-mesh` — your OAT + leave-one-out + recovery sweep is already closer to factorial than
    most; the missing piece is a device population.
  - `07 flow-network-build` — when Phase-1 device noise is measured, run the full stack, and measure
    **how much of the read noise is common to two reads taken one free/nudged interval apart**. A
    single-read σ does not answer that, and `08` shows the unshared fraction is what matters.
  - `09 fpaa-characterization` — report the measured non-ideality budget as a stack with interactions,
    not as a per-factor list.
  - every hardware arm — the gate order isolated → combined is deliberate; a Phase-0 PASS licenses
    running Phase 1, nothing more. A follow-up that models device pre-selection, read averaging or pulse
    co-design is a *new* pre-registered verdict, not a retune of the frozen one (`06`).
- **Links:** [[lessons-ledger#idealized-pass-is-not-realistic-pass]],
  [[lessons-ledger#contrastive-update-is-read-noise-fragile]], [[pattern-catalog#foreclosure-hygiene]],
  [[hardware-paths]], [[verdict-registry]]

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
- **Qualification (`01`, staged 2026-12-26; curated 2026-12-30) — "EP / coupled-learning's guarantee" runs two
  rules together.** The gradient theorem belongs to equilibrium propagation: a soft force on the output of a
  system that descends an energy. Coupled learning clamps the output a fraction β of the way to the target.
  Its agreement with the gradient is an empirical property, and every sibling that runs it has measured it
  (ρ→1 as β→0 on `01`'s resistor, flow and elastic media) and none has derived it. Gradient flow is still the
  gate to check first. Passing it licenses the *theorem* only for the rule the theorem covers; for the other,
  measure. See [[lessons-ledger#coupled-learning-is-not-the-ep-theorem]].
- **Links:** [[pattern-catalog#two-phase-contrastive-family]], [[lessons-ledger#audit-is-two-axis]],
  [[lessons-ledger#miracle-test-idiom]], [[verdict-registry]]

---

## a-cold-start-is-not-a-reset

- **Source:** `01` @ `0d4bc77` — Experiment C, Arm 1 (`docs/superpowers/specs/2026-12-25-experiment-c-arm1-findings.md`); staged 2026-12-26.
- **Observed:** on a 9-node snap device, applying an input to the as-built shape in one jump can land the device
  in a **folded** state (the driver bond reversed; the model has no contact). The unexplained "second state" in
  `01`'s pilot was this.
- **Interpretation:** "start from the reference geometry" is not the same as resetting the device. On a substrate
  with more than one equilibrium, operate from a rest state at neutral inputs by quasi-static moves, and treat a
  folded or otherwise unphysical reachable state as *cannot evaluate* (`01` reports INVALID, never a separation),
  not as a failure to learn. Same class of artifact as the cold-start Newton failures in
  [[lessons-ledger#stability-is-measured-not-inferred]].
- **Adaptations:** any multi-basin substrate (`05` stiff ODE, `03` anneals, compliant flow): define the reset
  protocol as a physical path, and check that every state it reaches is one the model can vouch for.
- **Links:** [[lessons-ledger#stability-is-measured-not-inferred]],
  [[lessons-ledger#order-independence-needs-its-own-validator]]

---

## order-independence-needs-its-own-validator

- **Source:** `01` @ `0d4bc77` — Experiment C, Arm 1 (`docs/superpowers/specs/2026-12-25-experiment-c-arm1-findings.md`); builds on `01`-B3; staged 2026-12-26.
- **Observed:** `01`'s validator computes every state each input can be found in (closure over all 56
  input-to-input moves from every rest state, 24 steps per move) and reports the two-sided separation over all
  of them. On Experiment C's runs, the run's own final readouts equal that number wherever the device has one
  state per input; they are not a substitute where it has several (in `01`-B3, trained-trajectory readouts
  separated parity-3 and the lowest-energy states of the same configurations did not). One learned device
  (bistable start, seed 4) has **two rest states** and a hysteresis loop of width 0.34 under a common sweep, yet
  exactly one reachable state for each of the eight inputs, and passes. Sequential presentation (one device,
  inputs in random order) and eight private copies ended at the same parameters on the single-valued starts
  (largest difference 5e-6 in stiffness, 1.5e-5 in rest length); from the bistable start they disagreed on three
  of five seeds. The separation does not ask for the target's sign: matched-budget descent met the per-seed PASS
  condition on all 15 parity-3 starts, but had the target's sign on every input on only 5 of them.
- **Interpretation:** on a device that can be bistable, a run's own readouts are not evidence, and a
  lowest-energy readout answers a different question. Make order-independence over all reachable states the PASS
  bar. This is the hysteron literature's transition-graph test applied to a trained device (not a new test).
  Order-independence over the task's inputs does not imply a single-valued response to intermediate inputs;
  where that matters, a stricter bar is needed. If the target's sign matters, require it separately.
- **Adaptations:** any multi-basin substrate with a small discrete input set: enumerate reachable states under
  the operating protocol before reporting a separation.
- **Links:** [[lessons-ledger#expressivity-multistability-pincer]],
  [[lessons-ledger#stability-is-measured-not-inferred]], [[lessons-ledger#abs-metric-conflates-overlap]]

---

## a-decoupling-solution-can-sit-downhill

- **Source:** `01` @ `0d4bc77` — Experiment C, Arm 1 (`docs/superpowers/specs/2026-12-25-experiment-c-arm1-findings.md`); staged 2026-12-26.
- **Observed:** from a soft-driver, bistable start, softening the driver spring further disconnects the nonlinear
  element from the inputs, sends every readout to zero and cuts the task error from 1.2–2.1 to about 1.0. That
  direction is the gradient at the start (alignment ρ ≥ 0.98), and all 33 small-step tuning cells follow it to
  the stiffness bound. At the frozen step size (η = 2) outcomes split: 3 of 5 seeds pass in sequence, 4 of 5 per
  input, 1 of 5 on XOR. Offline descent splits too (matched descent 5 of 5, converged descent 3 of 5). The
  pre-registered verdict for this start is AMBIGUOUS.
- **Interpretation:** a trivial solution that switches the computing element off can sit downhill of a
  multistable start, so descent methods can be drawn to it. What decides which runs escape is **not
  established**: an early large-step transient was neither necessary nor sufficient.
- **Adaptations:** wherever a learnable coupling feeds the nonlinear element (stiffness, conductance, coupling
  J), watch that parameter's trajectory and log when it reaches a bound; an error near the output-zero level is
  a sign to check. Possible remedies (a floor on the coupling, annealed noise) are untested.
- **Links:** [[lessons-ledger#nudge-strength-is-task-scaled]], [[lessons-ledger#noise-as-resource]]

---

## a-large-step-size-can-hide-inside-a-pass

- **Source:** `01` @ `0d4bc77` — Experiment C, Arm 1 (`docs/superpowers/specs/2026-12-25-experiment-c-arm1-findings.md`); staged 2026-12-26.
- **Observed:** `01`'s frozen tuning rule (most passing cells, then lowest error) picked η = 2.0. At that step,
  six of the ten headline runs from the two easy starts pass through a transient in the first epochs with stored
  task error peaking at 15 to 450 times its starting value, then PASS. On the three tuning seeds at η ≤ 1, all
  66 cells from those starts learn with a stored error that never exceeds its starting value. (Errors are stored
  every 10th epoch, so peaks are lower bounds.)
- **Interpretation:** an endpoint verdict says nothing about how the run got there, and a PASS reached through
  large-step transients is not the small-step gradient following that the two-phase theory describes. A
  selection rule that reads only pass count and final error can prefer such a step size. Record the peak error
  along the trajectory beside the verdict. The quiet regime rests on tuning seeds, not on a headline run.
- **Update (`01` @ `86ada15`, 2026-12-26, Stage 4, design amendment A12):** the headline was repeated once
  at half the step (η = 1.0) on five seeds nothing had trained on. PASS from both easy starts, 5 of 5 each;
  the task error, taken at every epoch, never exceeds its starting value in any of the 20 runs, and both
  starts end at the same device on every seed. So the quiet regime no longer rests on tuning seeds, and the
  transients at η = 2.0 were a matter of step size. At this step matched descent does as well as the rule.
- **Adaptations:** every sibling that tunes a step size by final score: log the peak error and report it.
- **Links:** [[lessons-ledger#nudge-strength-is-task-scaled]], [[lessons-ledger#stability-is-measured-not-inferred]]

---

## a-matched-control-must-match-the-step

- **Source:** `01` @ `86ada15` — Experiment C, Stages 5–7 (`docs/superpowers/specs/2026-12-25-experiment-c-arm1-findings.md`, addendum; design amendment A14; `results/experiment_c/stage7_step_diagnostic.py` with its output); staged 2026-12-26.
- **Observed:** `01`'s matched-budget descent control uses lr = η for the same number of epochs. Measured at
  init on a scratch seed, the local update at η = 1 is 1.09 to 1.22 times the size of the gradient on the large
  snap device, and 0.054 to 0.063 times on the same device scaled to small deformation (ground stiffness at the
  readout node 1.0 and 0.05). At the small scale the pre-registered control at lr = 3.0 diverged from all ten
  headline starts (on the scratch seed: error from 1.7 to 188 within ten epochs, ending at a valid device that
  does not separate), while the local rule at η = 3.0 passed from all ten. On the scratch seed, descent at
  lr = 0.18 (3.0 × 0.06) learns as well as the rule. No verdict used the control: the converged control passed
  from every start. The diagnostic was run after the headline and was not pre-registered.
- **Interpretation:** "same learning rate, same epochs" is a matched budget only when the local update and the
  gradient are the same size. The alignment check (cosine, ρ, sign-match) does not see the size. A failed
  nominal-rate control reads as "the local rule beats descent", and here that reading is wrong. The ratio
  followed the stiffness at the readout node, as a clamped nudge would give; that was seen at two scales only.
- **Adaptations:** every sibling that compares a contrastive or local rule with matched-budget descent: report
  the size ratio of the two updates at init beside the alignment, and set the control's rate from it before the
  run.
  *Resolved (`00`, 2026-12-30): checked. The convention sits inside two PASS conditions, at ratios much
  milder than this one.* `tasks.verdict` (Experiment A) and `01`'s `verdict_b0` both define PASS as "local error
  ≤ 1.15 × the matched-budget descent error", with descent run at lr = η. The size ratio at init was 1.7–2.0 on
  the resistor net (the rule takes the larger step, so the bar is the easier one) and 0.66 on the elastic
  lattice (the rule takes the smaller step, so the bar is the harder one); see
  [[lessons-ledger#nudge-strength-is-task-scaled]]. One recorded cell has that bar as its binding term:
  B0-amplify is AMBIGUOUS because one seed learns to 2.6e-3 and trails descent by 2.6×. Whether a ratio-matched
  control changes that cell, or Experiment A's margin, has not been run; it is `01`'s to decide and is
  advertised in the bulletin. No recorded FORECLOSE rests on a matched control: `01`-B's representability leg
  is carried by B2's converged optima. But the function can produce one: `tasks.verdict` returns FORECLOSE
  whenever the local error exceeds 1.15 × the baseline it is handed, so a nominal-rate baseline that is too
  cool for the rule would read as a foreclosure of the rule. Its docstring now says to hand it a ratio-matched
  or converged baseline. `commons/harness.py`, the last stub, already takes `eta` and `lr` as
  separate arguments; whoever promotes it should keep them separate. *Reviewer's precision note:* the
  1.09–1.22 and 0.054–0.063 above are the rest-length block at β = 0.002 and 0.1. Over both parameter blocks and
  β up to 0.5 the same diagnostic reads 0.92–1.27 and 0.043–0.064.
- **Links:** [[lessons-ledger#nudge-strength-is-task-scaled]],
  [[lessons-ledger#foreclosure-can-be-a-budget-artifact]],
  [[lessons-ledger#a-large-step-size-can-hide-inside-a-pass]]

---

## default-path-unchanged-is-tested-against-old-code

- **Source:** `01` @ `0d4bc77` — Experiment C, Arm 1 (`docs/superpowers/specs/2026-12-25-experiment-c-arm1-findings.md`), design amendment A11 and `01`'s `CLAUDE.md`; staged 2026-12-26.
- **Observed:** a `01` test that pinned the control's iteration counts passed on Windows and failed on Linux with
  the same numpy and scipy (32 against 40 iterations on a near-buckling case). The test that holds on both runs
  a frozen copy of the old function beside the new one in the same process and asks for bit equality.
- **Interpretation:** "the default path is unchanged" is a claim to test against the old code, not against stored
  numbers; stored expected numbers are not portable near buckling.
- **Adaptations:** `commons/` and every sibling adding an opt-in argument to a solver or optimizer: compare old
  and new in one process for the change under test.
- **Links:** [[lessons-ledger#stability-is-measured-not-inferred]]

---

## a-pool-that-loses-a-worker-must-say-so

- **Source:** `01` @ `0d4bc77` — Experiment C, Arm 1 (`docs/superpowers/specs/2026-12-25-experiment-c-arm1-findings.md`), design amendment A11; staged 2026-12-26.
- **Observed:** `multiprocessing.Pool` waits for ever for a cell whose worker process was killed. `01` found this
  in review (it did not happen in any run) and replaced the pool with one pipe per worker, so the parent knows
  which cell a dead process held, records it as an errored row and starts a new process. Tested on Windows
  (spawned processes) and Linux (forked).
- **Interpretation:** on a paid instance a silent hang is hours of nothing until the watchdog. A sweep driver has
  to survive both a cell that raises and a worker that dies.
- **Adaptations:** any sibling running parallel sweeps on the shared infra.
  *Resolved (`00`, 2026-12-30): kept separate.* The `05` refinement is about a pool that silently ran
  sequentially and a cell that raised. This one is about a worker that died and a pool that waited forever.
  Same family (a sweep driver must survive its own failures and say what happened), a different failure and a
  different fix. The `05` refinement under [[lessons-ledger#foreclosure-can-be-a-budget-artifact]] now points
  here.
- **Links:** [[lessons-ledger#foreclosure-can-be-a-budget-artifact]]

---

## coupled-learning-is-not-the-ep-theorem

- **Source:** `01` @ `0d4bc77` — Experiment C design amendment A3; staged 2026-12-26.
- **Observed:** `01`'s rule clamps the output a fraction β of the way to the target, which is coupled learning.
  Equilibrium propagation applies a soft force on the output. Alignment with the adjoint gradient at
  initialization was measured (ρ ≥ 0.999 where gated, 0.983–1.000 from the bistable start), not assumed.
- **Interpretation:** "the local update equals the true gradient as β → 0" is a theorem for equilibrium
  propagation; for coupled learning it is an empirical property to be measured. `01` cites McGinnis, Li & Mori
  2026 (preprint, linear circuits) and Scellier et al. 2023; the commons has not checked those sources.
- **Adaptations:** name the rule you run, and measure alignment rather than citing the theorem.
  *Resolved (`00`, 2026-12-30): qualified.* [[glossary]] and
  [[lessons-ledger#gradient-flow-is-the-ep-license]] now say that gradient-flow structure is what the
  equilibrium-propagation theorem needs, and that for coupled learning the alignment is measured, not derived.
  The two cited sources are still unchecked by the commons.
- **Links:** [[lessons-ledger#gradient-flow-is-the-ep-license]], [[lessons-ledger#miracle-test-idiom]]
