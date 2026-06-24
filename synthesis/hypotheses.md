# Cross-Project Hypotheses

Open questions the commons is uniquely positioned to spot by seeing all projects at
once. Each should eventually graduate to a project's spec or to the verdict registry.

- **H1 (gradient alignment transfers):** if `01` confirms the local coupled-learning
  update aligns with the true gradient as β→0, the same β→0 limit should predict
  contrastive-divergence behavior in `03`. Test by comparing alignment curves.
- **H2 (noise band is substrate-general) — REFINED (`02`/`03`, 2026-06-21):** the regularizing band is
  **role-specific, not universal.** It reappears as a *resource* for **write** noise in `02` (a dither that
  helps, like the seed's readout noise) and for *computation* in `03` (Boltzmann sampling) — but it does
  **not** transfer to the *contrastive weight-update signal*: read noise in `02`'s **two-read training
  relaxations** forecloses the fully-co-located rule (~100× below realistic levels), and finite-sample CD
  bias taxes `03`. So "noise-as-resource" holds for readout/computation but **inverts to a tax on a two-read
  contrastive update.** See [[lessons-ledger#noise-as-resource]],
  [[lessons-ledger#contrastive-update-is-read-noise-fragile]].
- **H3 (the two-phase rule needs a unique equilibrium) — CONFIRMED (01-B, 2026-06-19):** substrates
  with multistability (buckling elastic networks) *do* break the contrastive difference — `01`'s
  Experiment B foreclosed partly via multistability (free/nudged phases lose a shared basin in the
  buckling regime, worst-seed jump-rate 0.26). Graduated to
  [[lessons-ledger#expressivity-multistability-pincer]]. Watch for it anywhere relaxation has multiple basins.
- **H4 (compliant flow/mechanical nets escape the wall and are printable):** a *rigid*
  Hagen–Poiseuille flow network is linear → it shares the monotonicity wall. A **compliant**
  channel (deformable wall; cf. the Starling resistor) is **pressure-dependent → nonlinear**, a
  candidate escape from the wall — and monolithically 3D-printable. If its weights adapt by
  **directed aging** (the material's own plasticity *is* the update; Pashine/Stern/Murugan),
  it is a *thesis-pure, printable* co-located learner — squarely `01`-Experiment-B (elastic)
  territory. Open crux: can a compliant structure implement a *reversible, gradient-aligned,
  contrastive* update from local quantities (directed aging is coarse and largely one-way)?
  See [[hardware-paths]].
- **H5 (a co-located contrastive update is read-noise-fragile; a single-read update is not) — from `02`,
  2026-06-21:** when a co-located rule computes its update as a *difference of two independent physical
  reads* (free − nudged), read noise in the relaxations is amplified — subtracting two large, nearly-equal
  noisy reads explodes the relative error — so **co-location and read-noise robustness trade off**. `02`
  showed this flips the parity-3 verdict (the fully-co-located eqprop rule forecloses ~100× below realistic
  read noise) while the single-read Manhattan rule stays robust. **Falsifiable predictions:** `01`'s resistor
  coupled-learning (Δg ∝ (ΔV_free)²−(ΔV_nudged)²) and `05`'s chemical EP should show the **same** fragility;
  `04`'s single-measurement in-situ adjoint should be **more** robust. Test by sweeping read noise *in the
  training relaxations* (not just at the final readout). Graduated from
  [[lessons-ledger#contrastive-update-is-read-noise-fragile]]; see [[lessons-ledger#audit-is-two-axis]].
  - **`04` clarification (2026-06-21):** the "`04`'s single-measurement in-situ adjoint is more robust"
    prediction is about **Arm 2** (in-situ quadrature adjoint, one measurement). `04`'s *headline* co-located
    PASS candidate (**Arm 3**) is **itself a two-read contrastive rule** — the medium nets `g_plus`/`g_minus`
    (the ±β interference reads) via two opposite-coupling `med.step` calls — so H5 predicts **Arm 3** should
    be the *fragile* one. `04` has **not** yet swept read noise *in the training relaxations* (its existing
    `NOISE_STD` is write-side index noise, not read noise), so H5's `04` predictions remain **OPEN** — do not
    mark them confirmed. A clean `04` test of H5 = inject read noise into the ±β quadrature measurements and
    compare Arm 2 vs Arm 3.
  - **`05` result (2026-06-23) — prediction NOT supported; H5 is substrate-dependent, not universal.** `05`
    swept read noise in its chemical-EP training relaxations (independent vs common-mode control) and found
    the `02` *mechanism* but the **opposite severity**: the two-read tax reproduces *directionally* (independent
    worse than common-mode), yet on the converged slice XOR forecloses only at **≈10× *above* realistic** read
    noise — `05` is *more* read-noise robust than `02` (which foreclosed ~100× *below* realistic). Frozen
    `classify_c` = AMBIGUOUS **leaning EXCEPTION**, *not* CONFIRMED. **Interpretation:** the fragility is **not
    a universal property of two-read co-location** — its severity depends on the substrate, and `05`'s
    **gradient-flow** structure (see [[lessons-ledger#gradient-flow-is-the-ep-license]]) puts it on the
    *tolerant* side. So H5 should be **restated**: a co-located contrastive update *can* be read-noise-fragile,
    but **how** fragile is substrate-dependent — establish it per-substrate, don't assume `02`'s wall. Honest
    scope: a fixed-budget convergence confound left the β→0 limit (the most-exposed point) untested-as-
    pre-registered; a clean re-run (epochs scaled per β) would sharpen EXCEPTION vs CONFIRMED. `01`'s resistor
    coupled-learning prediction remains **OPEN**. See [[lessons-ledger#contrastive-update-is-read-noise-fragile]]
    (the EXCEPTION refinement) + [[verdict-registry]] (05 noise-studies note).
