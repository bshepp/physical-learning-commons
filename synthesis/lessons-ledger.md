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
  itself. (Single-rail is theorem-backed; the differential verdict is still PENDING — see
  [[verdict-registry]].)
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
  - every project — tag both axes; the headline run asserts physics on both.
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
- **Links:** [[verdict-registry]], [[pattern-catalog#noise-as-resource]]
