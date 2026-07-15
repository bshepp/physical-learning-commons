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
  - **`07` Phase-0b result (2026-06-29) — the naive directed-aging form was tested in sim and points the
    WRONG way; the crux is now sharper.** `07` redirected Phase 0's foreclosed two-read rule and tested an
    in-fabric **aged-baseline directed-aging** rule (each channel ages toward its own temporal EMA, a single
    clamped read). It **anti-aligns** with the loss gradient (ρ=−0.14) — directed aging with a
    homeostatic/temporal baseline is **not** coupled learning: it lacks the **free-phase reference** that is
    what makes a coupled-learning update gradient-aligned ([[lessons-ledger#gradient-flow-is-the-ep-license]]
    Phase-0b refinement). The open crux sharpens: directed aging learns only if the material **reconstructs
    the current free-phase state** — the diagnosed candidate is a **fast/slow two-timescale** medium where a
    fast mode physically plays the free-relaxation role each step. See [[verdict-registry]] (07 Phase 0b).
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
    pre-registered; a clean re-run (epochs scaled per β) would sharpen EXCEPTION vs CONFIRMED. `01`'s resistor/flow
    coupled-learning prediction is now **CLOSED by `07`** (next bullet). See
    [[lessons-ledger#contrastive-update-is-read-noise-fragile]] (the EXCEPTION refinement) + [[verdict-registry]]
    (05 noise-studies note).
  - **`07` result (2026-06-29) — prediction CONFIRMED on the flow/resistor rule, and it DECOUPLES gradient-flow
    from read-noise robustness.** `07-flow-network-build` (the hardware-transfer arm of `01`) swept read noise in
    the training relaxations of `01`'s flow/resistor two-read rule `Δg ∝ (ΔV_free)²−(ΔV_nudged)²` (16 seeds,
    independent vs common-mode control, radius-Poiseuille net). With a **passing σ=0 positive control** (SNR 9.9 —
    the clean rule learns the task), the rule **forecloses below realistic read noise**, mechanism confirmed
    (independent collapses before common-mode; smaller β forecloses earlier — the `(η/β)` amplification,
    Effect A). Frozen verdict **FORECLOSE (provisional)**. **The key cross-project point:** `07`'s flow net is
    **gradient-flow by construction** (minimizes power/co-content) — the *same* property read as putting `05` on
    the *tolerant* side — yet `07` is **fragile**. So **gradient-flow licenses EP rigor (ρ→1) but does NOT
    determine the read-noise side** ([[lessons-ledger#gradient-flow-is-the-ep-license]]): the two *cleanest* data
    points (`02`, `07`) are both fragile, and the lone tolerant-leaning one (`05`) carried a convergence confound.
    **Metric caveat:** `07` scored with a noise-robust **class-mean gap** (its pre-registered extreme-statistic
    separation failed its own σ=0 control), so the σ-multipliers across `02`/`05`/`07` are **NOT commensurable** —
    compare *which side*, not magnitudes. H5 restated again: a two-read co-located update *can* be
    read-noise-fragile; **how** fragile is substrate-dependent and **not predicted by gradient-flow** — establish
    it per substrate. See [[verdict-registry]] (07 row + note) + [[hardware-paths]] (07 redirect).
  - **`07` Phase-0b result (2026-06-29) — the single-read half of H5 CONFIRMED (off-array).** Phase 0's
    foreclosed two-read flow rule was redirected and a **single-read** Manhattan-style rule (one forward
    read, off-array gradient sign) tested: it is **read-noise-robust** — realistic-σ SNR **9.49** where the
    two-read rule foreclosed at **−6.68**. So H5's "a single-read update is *not* fragile" half holds on the
    flow substrate. Caveat: that rule is **off-array** (half-co-located, `(cpu, physical)`), and the
    *in-fabric* single-read rules (directed aging) foreclose for a separate, diagnosed reason (the
    free-phase-reference finding, [[lessons-ledger#gradient-flow-is-the-ep-license]] Phase-0b). Net:
    single-read read-noise robustness is real; a **thesis-pure in-fabric single-read learner** remains the
    open crux. See [[verdict-registry]] (07 Phase 0b), H4.
