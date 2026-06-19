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
- **Links:** [[pattern-catalog#noise-as-resource]]
