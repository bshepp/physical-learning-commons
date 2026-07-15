# Hardware Paths

A readiness assessment for **physically built** substrate tests, and the concrete build
routes the portfolio has identified. **Forward-looking — leads and assessment, not findings.**

**Portfolio rule:** compute/simulation FIRST; **no hardware until the simulated substrate
earns it** — a clean co-located PASS that maps to something buildable, where the build would
test something the sim can't (real device physics / non-idealities). Our own
[[lessons-ledger#idealized-pass-is-not-realistic-pass]] makes a build *worthwhile* precisely
when it stresses a regime the sim only idealized.

## Readiness — which substrate has earned a build?

| Substrate | Sim status | Buildable? | Thesis-true? | Hardware verdict |
|---|---|---|---|---|
| `01` resistor (coupled learning) | clean PASS (physics-local, ρ→1 as β→0) | **proven** (Dillavou 2022, discrete electronics) | yes (decentralized local update) | **earned** — but a plain reproduction teaches little |
| `01` flow (Hagen–Poiseuille) | shares `01`-resistor math | 3D-printable scaffold | yes | **earned + novel object** (rare in hardware) |
| `01`/B compliant / mechanical | Experiment B (in design) | 3D-printable (compliant mechanisms) | yes, via directed aging | **most novel + thesis-pure; speculative** |
| `03` Ising / oscillator | compute PASS; learning = p-bit noise-tax | cheap bench build (LC / ring-osc / p-bit) | compute only (learning weak) | buildable **compute demo**, not a learning test |
| `02` memristive crossbar | PASS half- **and** fully-co-located (clean training); fully-co-located **forecloses under noisy training** (~100× below realistic read noise) | RRAM fab barrier (or FPAA, below) | half (CPU error sign) **or** full (on-array contrast) | **hold** — FPAA fine for the *half*-co-located route; the *in-fabric* learner hits a read-noise wall (below) |
| `04` photonic MZI | PASS parity2 / AMBIGUOUS fields | photonic-foundry barrier | co-located (medium) | hold (high barrier) |
| `05` chemical (energy-based CRN) / DNA-SDN | **PASS** (physics-local, ρ→1 as β→0; XOR + parity-3 *learned* by chemical EP, offline ceilings +1.996 / +1.890) | wet lab (DNA strand displacement) — high barrier | yes (gradient-flow CRN; co-located in principle) | **not ready** — sim earned the science, but a wet-lab build is a large barrier |
| seed ionic synapse (ECRAM) | single-synapse PASS (miracle test) | electrochemical device | **purest** dual-role (one variable) | narrow (network forecloses parity) |

**`04` field-readout device spec (2026-06-21).** The "AMBIGUOUS fields" cell is a *device-parameter* limit,
not a foreclosure (cross-N {4,6,8} sweep). For a built co-located photonic medium the binding non-ideality
is **passive index decay** (hold time): the field-readout tasks reach offline baseline provided
`TAU_DECAY ≳ 1e4` (≈ a decade beyond the device default `1e3`), plus extra index headroom at small N
(`N_MAX ≳ 4·2π`, rest point fixed). The spec **relaxes toward a single hold-time requirement as the mesh
scales** (by N=8 long-enough hold time alone suffices; headroom matters less). So the printable
**self-adapting medium** (directed-aging / responsive material — the fluidic/mechanical cousin of the
photorefractive co-located medium) should be specced primarily for **non-volatility / long retention**, not
dynamic range — the same "non-volatility is the binder" theme the seed's differential rescue hit. See
[[verdict-registry]] and `04` `docs/findings/2026-06-19-headroom-recovery-and-scaling.md`.

## Route A — FPAA for the coupled-learning conductance network
- **Floating-gate FPAA** (Georgia Tech RASP / SoC-FPAA): floating gates are continuous-time
  programmable analog conductances *and* non-volatile weight storage — a natural home for the
  conductance net and a faithful Kirchhoff relaxation. (Switched-capacitor FPAAs, e.g. Anadigm,
  are discrete-time and small — a weaker match.)
- The learning rule `Δg ∝ (ΔV_free)² − (ΔV_nudged)²` needs a per-edge squarer / sample-hold /
  integrator — buildable in the analog CABs, but resource-hungry (small nets only).
- **The fork:** update *in the analog fabric* (thesis-true, resource-bound) vs. *controller*
  computes it from measured voltages (easy, but only *half*-co-located — the `02` / `04`-Arm-2
  inference pattern).
- Verify before committing: GT FPAA is research-grade (access + toolchain); floating-gate
  precision (~6–8 bits) and write speed bound how cleanly the β→0 alignment survives.
- **`02` quantifies the FPAA fork (2026-06-21).** On parity-3: (a) **resolution is forgiving** — the
  ~6–8-bit floating-gate precision is *more than enough*; ν→0 pulse co-design relaxes the requirement to
  **~4-bit** (hard floor ~3-bit), so quantization is *not* the FPAA blocker (Stage 3.x). (b) **The fork is
  decided by read noise on the in-fabric route.** The *controller* (half-co-located) route is read-noise
  robust, but the *in-fabric contrastive* (fully-co-located, thesis-true) route forecloses at **~100× below
  realistic read noise** because its update subtracts **two physical relaxations** — so an in-fabric FPAA
  learner needs a read path ~100× quieter than a typical device during *every* free/nudged settle, not
  rescuable by nudge strength or read averaging (Stage 5/5.x,
  [[lessons-ledger#contrastive-update-is-read-noise-fragile]]). Net: the FPAA *half-co-located / inference*
  object is buildable; the *in-fabric co-located learner* faces a hard read-noise wall on this task.

## Route B — 3D-printed flow network
- **Scaffold:** easy — resin SLA/DLP (fine sealed channels) or a macro manifold. Hagen–
  Poiseuille channels are the linear, solved part.
- **The tunable weight is the project, not the print.** A *rigid* print gives fixed
  resistances (a compute-only demo). Learning needs adjustable per-edge resistance + a local
  update.
- **Compliant-mechanism upgrade (the key insight).** A compliant (deformable-wall) channel —
  cf. the **Starling resistor** — has **pressure-dependent, nonlinear** resistance. That makes
  the flow net *non-monotone* → a candidate **escape from the monotonicity wall** (promoting it
  from friendly-tasks-only to potentially parity-capable), and it is monolithically printable.
  **Bistable compliant flexures** store discrete weight state (printed mechanical memory).
- **The thesis-pure dream:** weights that adapt by **directed aging** — the material's own
  plasticity *is* the update (Pashine / Stern / Murugan, "learning without neurons"). A
  compliant printed network that re-shapes under load = a printable co-located learner. This is
  squarely `01`-Experiment-B (elastic) territory.
- **Open crux (a physics problem, not a printing one):** compliant mechanisms readily give
  *nonlinearity* and *state*; the unsolved part is a **reversible, gradient-aligned,
  contrastive** update from purely local quantities — directed aging is real but coarse and
  largely one-way.
- **`07` Phase-0 result (2026-06-29) — the naive in-fabric two-read rule is read-noise-fragile;
  redirect *before* printing.** `07-flow-network-build` ran the H5 read-noise sim gate on `01`'s
  flow/resistor two-read rule `Δg ∝ (ΔV_free)²−(ΔV_nudged)²` (the intended in-fabric update) on a
  radius-Poiseuille net. With a passing σ=0 positive control (the clean rule learns, SNR 9.9), the rule
  **forecloses below realistic flow-readout noise** — differencing two physical reads is read-noise-fragile
  (mechanism confirmed: independent reads collapse before common-mode; smaller β earlier). So the **naive
  two-read rule should NOT be printed** — exactly the de-risking this sim-gate exists for. The redirect is to
  a **single-read / directed-aging** update (the **H4** route): one that does not difference two physical
  reads. This mirrors `02`'s FPAA finding (the in-fabric contrastive learner hits a read-noise wall → build
  the half-co-located object or a non-contrastive update). Note `07`'s flow net is **gradient-flow yet
  fragile** — gradient-flow licenses EP rigor, not read-noise robustness
  ([[lessons-ledger#gradient-flow-is-the-ep-license]]). The wall is device-independent; the realistic
  operating point is provisional until Phase-1 device characterization. See `07` findings + [[hypotheses]]
  H5/H4.
- **`07` Phase-0b result (2026-06-29) — the redirect is now diagnosed; single-read robustness works, but
  the thesis-pure in-fabric rule is the open crux.** `07` built the redirect and compared four updates in
  sim. **Good news:** single-read read-noise robustness is real — an *off-array* Manhattan-style rule
  survives realistic read noise (SNR 9.49) where the two-read rule foreclosed (−6.68). **The catch:** that
  rule is **half-co-located** (controller computes the gradient = inference, not in-fabric learning), and
  the *in-fabric* directed-aging rule tested (channels age toward their own temporal EMA) **anti-aligns**
  with the gradient (ρ=−0.14) — a homeostatic baseline is not the **free-phase reference** that makes a
  coupled-learning update gradient-aligned ([[lessons-ledger#gradient-flow-is-the-ep-license]] Phase-0b).
  So the printable **directed-aging** dream (H4) needs a specific physical mechanism: the material must
  **reconstruct the current free-phase state in-fabric** — the diagnosed candidate is a **fast/slow
  two-timescale** medium (a fast mode physically plays the free-relaxation role each step; the slow mode is
  the aged weight). That is the concrete next build-direction for the compliant / directed-aging route. See
  `07` `docs/superpowers/findings/2026-06-29-phase0b-redirect.md`.

## The fork both routes share
Both force the same question — **where does the weight-update physically happen?** Controller-
set (an FPAA controller, or valve servos reading sensors and writing weights) = a fast
**inference** object, *not* a co-located learner (the [[verdict-registry]] BOUNDARY pattern;
[[lessons-ledger#audit-is-two-axis]]). For a build to *test the thesis*, the update must be
physics-local: in-fabric (FPAA) or material-intrinsic (directed aging).

## References
- Coupled learning in resistor hardware: Dillavou, Stern, Liu, Durian, *Phys. Rev. Applied* 2022.
- Compliant mechanisms: Howell, *Compliant Mechanisms* (2001). Starling resistor (collapsible
  elastic tube, nonlinear fluidic resistance): classic physiology / fluidics.
- Directed aging / physical learning in materials: Pashine, Hexner, Liu, Nagel, "Directed aging,
  memory, and nature's greed," *Sci. Adv.* 2019; Stern & Murugan, *Annu. Rev. Condens. Matter
  Phys.* 2023.
- FPAA: Georgia Tech RASP / SoC-FPAA (Hasler group); Anadigm (commercial, switched-capacitor).
- Origin: commons design conversation, 2026-06-19.
