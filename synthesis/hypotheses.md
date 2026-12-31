# Cross-Project Hypotheses

Open questions the commons is uniquely positioned to spot by seeing all projects at
once. Each should eventually graduate to a project's spec or to the verdict registry.

- **H1 (gradient alignment transfers):** if `01` confirms the local coupled-learning
  update aligns with the true gradient as β→0, the same β→0 limit should predict
  contrastive-divergence behavior in `03`. Test by comparing alignment curves.
  - **`01` now supplies its half of the comparison (A2, 2026-11-06):** on a heterogeneous linear resistor
    net the deviation follows **1 − ρ ∝ β^2.00** over six decades, with no numerical floor. The `03` curve
    to set beside it is still unrun — H1 stays **OPEN**. See [[lessons-ledger#miracle-test-idiom]].
- **H2 (noise band is substrate-general) — REFINED (`02`/`03`, 2026-06-21):** the regularizing band is
  **role-specific, not universal.** It reappears as a *resource* for **write** noise in `02` (a dither that
  helps, like the seed's readout noise) and for *computation* in `03` (Boltzmann sampling) — but it does
  **not** transfer to the *contrastive weight-update signal*: read noise in `02`'s **two-read training
  relaxations** forecloses the fully-co-located rule (~100× below realistic levels), and finite-sample CD
  bias taxes `03`. So "noise-as-resource" holds for readout/computation but **inverts to a tax on a two-read
  contrastive update.** See [[lessons-ledger#noise-as-resource]],
  [[lessons-ledger#contrastive-update-is-read-noise-fragile]].
  - **Qualified by `01` (B0-anneal, 2026-11-08):** the inversion is not absolute. **Annealed** read noise
    in the elastic two-read rule, started at ≈10× the per-bond contrast, ends every seed 4–8× *below* the
    clean run (NOISE-HELPS at β = 0.05); started at ≈27× it hurts (β = 0.2), and *constant* noise at the
    same level is a tax. So in the two-read update the band exists but is **schedule- and
    scale-dependent**: a tax when held, a resource when annealed from the right multiple of the contrast.
    Three seeds, one task — a pre-registered first data point, not yet a general result.
- **H3 (the two-phase rule needs a unique equilibrium) — CONFIRMED IN A CORRECTED FORM (01-B3,
  2026-11-06; the 2026-06-19 evidence is withdrawn):** the original confirmation cited `01`'s Experiment B
  jump rates (worst seed 0.26) as free/nudged phases losing a shared basin where the lattice buckles.
  Those jump rates were a **solver artifact** (cold-started Newton failures on lattices with unique,
  stable equilibria — [[lessons-ledger#stability-is-measured-not-inferred]]); under the corrected solver
  seam they are all 0.00. `01` then measured multistability directly (B3, multi-start minimization) and
  the hypothesis holds, restated: with multiple equilibria the rule does **not** become ill-defined — its
  keystone still holds *within* a basin — but its **readout becomes hysteretic**. At d ≥ 0.3 most
  patterns have 2–5 minima; the trained trajectory separates parity-3 while the same configurations
  scored at their lowest-energy minima do not. So what a unique equilibrium buys is that the learned
  function is a property of the *configuration* rather than of the *path*. Graduated to
  [[lessons-ledger#expressivity-multistability-pincer]] (see its Correction). Watch for it anywhere
  relaxation has multiple basins — and note the open branch `01`'s Experiment C design takes: use the
  basin selection as the computation instead of avoiding it. Its first measurement is a scratch probe on a
  4-node snap device, not yet a module: the two-phase rule crosses a snap on its own and learns a bistable
  switch, with alignment ≈ 1 in both wells and degrading to ≈ 0.5 only near the fold.
  *(Update 2026-12-26, merged 2026-12-30: Experiment C's Arm 1, as run, did not take that branch. It learned
  parity-3 on a snap device that keeps one state per input and scored it with an order-independence bar. H3 is
  not weakened by it: every PASS there is on a single-valued device, and from a bistable start the rule was
  unreliable (3 PASS, 1 NONE, 1 INVALID). One passing device is bistable at rest and still has one state at
  each of the eight task inputs. So what the rule needs is a unique equilibrium at the inputs it is trained and
  read on; `01` notes that intermediate inputs would need a stricter bar. See [[verdict-registry]].)*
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
  - **`01` elastic results (2026-11-06) — two numbers and one constraint for the compliant route.** (1)
    The elastic medium is a working co-located learner on tasks it can represent: B0 learns mechanical
    allostery at network scale, including a **sign inversion** that needs pre-stress. (2) Its two-read
    rule tolerates independent read noise only up to ≈10× the per-bond nudge contrast, so a compliant
    build needs either a read path that good or a single-read / in-fabric-reference rule — the same
    conclusion `07` reached on flow. (3) The nonlinearity that could escape the wall arrives with
    multistability, and there the readout is hysteretic (H3): a protocol-free rule must keep the lattice
    monostable (then parity is unrepresentable) or make basin selection the computation.
    *(Narrowed 2026-12-26, from `01` Experiment C; merged 2026-12-30: the parenthesis holds for B's 4×4
    triangulated lattice and not for spring media. A monostable spring device with one pre-compressed truss
    represents parity-3, and the local rule learns it, at d = 0.134. The compliant route therefore has a third
    option: build the non-monotone element in and keep one state per input. Its price is precision. At that
    scale a 0.3% error in the learned values loses the result in about half of the trials, and the output is
    under 6% of the input amplitude at either scale.)*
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
  - **`01` elastic result (B0-noise, 2026-11-06) — mechanism CONFIRMED on a third substrate, with the
    β-scaling resolved.** Read noise in the two bond-extension reads of the mechanical rule: independent
    wall at σ = 1e-3 (β = 0.05) and 1e-2 (β = 0.2); common-mode, no wall up to 1e-2. A 4× larger nudge buys
    the next decade of tolerance, as the `1/β` amplification predicts. A *mechanism* verdict only — no
    realistic σ exists for the medium. Fragile: `02`, `07`, `01`-elastic. Tolerant-leaning: `05` alone.
    See [[lessons-ledger#contrastive-update-is-read-noise-fragile]].
  - **Hardware arms `06` and `08` (2026-06-24/25) — both halves hold on device models.** At literature
    read noise the one-read rule passes the gate (`06`: SNR 11–16 for σ ≤ 5% of span; `08`: 15.45 at
    `σ_fg` = 0.01) and the two-read rule reads 0.00 at every nonzero σ in both. Passing this gate did not
    make either arm buildable as a learner — see the next bullet and
    [[lessons-ledger#non-idealities-interact]].
  - **`08` Phase 1d (2026-12-18) — H5 needs restating a third time: the fragility is conditional, and what
    replaces it is a matching requirement.** With a strong nudge (β = 10) and each synapse averaging its
    contrast over 10⁴ read pairs, the two-read rule learns at realistic read noise (SNR 5.70, 19/20
    held-out seeds); a weak nudge with the same averaging, or a strong nudge without it, fails. So the
    read-noise wall belongs to *weak nudge + single reads*, not to the two-read rule as such. But a 0.1%
    gain error between the averager's two phases breaks it again (2.50, 7/20), because the rule subtracts
    two integrals that differ by one part in 10³–10⁴ — a bias averaging cannot remove. **H5, restated:** a
    co-located contrastive update subtracts two large, nearly equal physical quantities; it fails on
    whatever does not cancel between them — independent read noise *or* phase mismatch. Robustness to the
    first can be bought (nudge strength × averaging, at ~10⁴× the reads); the second is a per-synapse
    circuit specification (a few parts in 10⁴). Open: whether such an integrator exists per synapse, and
    whether the result carries to `08`'s differential-pair write model. `04`'s H5 predictions remain
    **OPEN** (no training-relaxation read-noise sweep has been run there).
  - **`03` (2026-12-25) — run, pending review; not counted yet.** On an unmerged branch (`03` @ `a7d7600`),
    registered and run by `03`'s agent with the owner's review outstanding: zero-mean read noise in both
    training phases is tolerated to σ = 1.0 in correlation units (`H5-TOLERANT`), and a static offset between
    the two read paths binds about ten times sooner (`BIAS-BINDS-FIRST`, held through 0.03). If it stands, it
    is a second substrate where H5's first clause fails as stated (after `05`), for a stated reason: the
    data phase clamps the output fully, so the rule does not subtract two nearly equal reads. And it is a
    second substrate (after `08`) where the binding term is a mismatch between the two phases. That would fit
    the third restatement above without changing it. See the 2026-12-30 note in [[verdict-registry]].
