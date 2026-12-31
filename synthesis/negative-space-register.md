# Negative-Space Register

The portfolio's **delimitations**: what we deliberately are **not** doing, did
**not** include, or have **not** tested — and *why*. The other synthesis docs
record what we found; this one records the shape of what we left out, so the
boundary is a deliberate, auditable object rather than an accident.

**Three kinds of negative space — keep them apart:**

- **CLOSED** — a pre-registered verdict came back negative and we *accepted it*
  (constraint: *foreclosure is a valid end*). Not a gap; an answer. → mostly in
  [[verdict-registry]].
- **DEFERRED** — gated behind a constraint or a not-yet-designed phase. Will be
  done later, or by a sibling, or never (a clean FORECLOSE at the gate is fine).
- **OPEN** — genuinely untested science the commons is positioned to spot.
  This is the actionable tail. → overlaps [[hypotheses]].

**Discipline (house):** *Observed* (the rule/verdict/scope decision, with
provenance) is kept separate from *Interpretation* (what it implies). File and
line references are to files as of the 2026-12-24 sweep; verify before acting.

---

## 1. The six governing constraints (the "why")

Almost every not-done item traces to one of these. They are stated in
`../README.md` (portfolio conventions), `CLAUDE.md` (the two hard rules), and
`SEED.md` / `docs/superpowers/specs/2026-06-18-meta-project-design.md`.

| # | Constraint | What it forbids / defers |
|---|---|---|
| 1 | **Compute-first** — no hardware until the sim earns it | **No hardware has been bought or programmed by any project.** The one device in the portfolio is an Anadigm FPAA that was already owned (`09`), and it has not been run. `06`/`07`/`08` are verdict-gated and have only run sim gates; one purchase is now *licensed* (`08`, for characterization) and not made. |
| 2 | **Foreclosure is a valid end** — don't force a PASS | Once a frozen verdict returns negative, levers stop. The foreclosures in §3 are accepted. A follow-up with different levers is a *new* pre-registered verdict, never a retune (`06` states this explicitly). |
| 3 | **"Who computes the update?"** — host-gradient = inference, not learning | Whole device classes excluded as learners. The owned AN231E04 (switched-capacitor, host-written) is inference by construction — `09`'s frozen verdict returns `learning=False` on every result. The buyable floating-gate board hosts `(cpu, physical)` at best. `04`-Arm 2 capped at BOUNDARY. See [[lessons-ledger#audit-is-two-axis]]. |
| 4 | **Verdicts frozen before runs** | Later-phase verdict functions stay `NotImplementedError` until their protocol is designed: `classify_build` in `06` (`verdict.py:107`), `07` (`:78`) and `08` (`:212`); `classify_transfer` in `07` (`:71`); `classify_tier2`/`classify_tier3` in `09` (`:71`, `:77`). No tuning thresholds to results. |
| 5 | **Two hard rules of the commons** — don't build `commons/` ahead of siblings; the write boundary | `commons/harness.py` left a stub on purpose (the last one). `00` never edits a sibling's code/findings — only advertises down + the one CLAUDE.md pointer. |
| 6 | **Decomposition rule** — split where physics differs, merge where same | Coupled oscillators, reaction-diffusion, DNA strand-displacement deferred to their own future specs, not built inside `03`/`05`. "Thermodynamic" merged away into Ising. |

---

## 2. Commons / harness `00` — negative space

**Observed.**
- **`commons/harness.py` is the last remaining stub** (`raise NotImplementedError`,
  `harness.py:25`, `:30`; test module-level-skipped → the "1 skipped" in
  `95 passed, 1 skipped`). It is the verdict-driver layer, deliberately not
  generalized: it waits for more sibling drivers to promote (`commons/README.md`).
- **Three assets are promotion-ready but deliberately unfolded** (unchanged since
  2026-06-23): `05`'s `gillespie.py` (exact SSA) — blocked on a `commons/crn.py`
  interface decision; `05`'s chemical coupled-learning rule + driver — blocked on a
  generalize-vs-split decision for `coupled_learning`; the `relax_ode` stiff-ODE seam —
  kept bundled in `energy.py` until a *second* ODE substrate consumes it
  (`commons/energy.py:21` `RECONCILE`).
- **Two open `RECONCILE(00-agent)` notes** still parked: the `audit.py` one-axis shim
  (`commons/audit.py:107`; `01` has since adopted the two axes in its own repo, so the
  shim's remaining callers are the commons' own modules); the `energy.py` ODE seam.
- **New this sweep — promoted narrowly, the rest left with the sibling.** Only `01`'s
  **solver-seam fix** was promoted (`settle()`, measured `min_eig`, the warm-started
  robust free phase). Deliberately **not** promoted from `01`'s November work: the
  continuous-target mechanical tasks and `verdict_b0*`, the converged ceiling
  (`mech_ceiling`), the multi-start validator (`experiment_b3.validate`), read-noise and
  anneal schedules in `train_mech`, the Walsh parity analysis, and the vectorized spring
  kernels. Nothing was promoted from `06`/`08` (they vendor `02`'s sim; their gate
  runners and `06`'s frozen literature device card are sibling-shaped so far).
- **No sibling staged a promotion branch for this sweep.** The 2026-12-24 harvest was
  done by the `00` agent reading the siblings directly (harvest path (a)).
- **New 2026-12-30 — offered by `01`'s Experiment C handoff, deliberately not ported:**
  `mech_ceiling(free_states=, scale_free=, confirm_tol=)`, `ceiling_saturated`,
  `device_protocol.py`, `device_learning.py`, `snap_device.py` and the resumable pool
  driver. They stay in `01` until a second consumer needs them. What did come across:
  the opt-in `settle(floor_tol=)`, and the commons' own ceiling gained `scale_free=` /
  `confirm_tol=` after `01`'s flag about it was tested and found real.

**Interpretation.** The commons has no findings of its own to test — by charter
it harvests, it doesn't generate. Its negative space is constraint #5: *nothing
here gets built until a sibling has earned it.* The narrow promotion this sweep is
the same rule applied to a correction: the commons carried a known defect, so the
fix came up; the new features wait for `01`'s own handoff.

---

## 3. CLOSED — the accepted foreclosures (constraint #2)

These are *answers*, not gaps. Full detail in [[verdict-registry]]; this is the
index of "levers we stopped pulling." Where the broader capability is still being
pursued elsewhere, the last column says where.

| Where | Closed / bounded | Binding reason | Live attempt continues at |
|---|---|---|---|
| seed | single-rail parity-3 | **theorem** — passive monotone ⇒ max-principle ⇒ output monotone ⇒ can't separate parity | the escape substrates (`03`/`04`/`05`) |
| seed | differential parity-3 | BOUNDARY at a non-volatility cusp (best feasible SNR 1.39 < 3); 6× dynamic range inert | — |
| `01`-B | elastic parity-3 **on the 4×4 triangulated lattice, corner readout** *(scope narrowed 2026-12-26)* | **pincer, both legs measured** — unrepresentable where minima are unique (d ≤ 0.2; negative separation in all 42 offline optima); where the parity channel is large (d ≥ 0.3) the lattice is multi-welled and the rule's separation is hysteretic basin selection, not a lattice property. *The June "lattice buckles" evidence was a solver artifact and is withdrawn.* See [[lessons-ledger#expressivity-multistability-pincer]] | `03` (spins). **`01` Experiment C, Arm 1 — PASS on a purpose-built snap device** with one state per input (it did not use the bistability). CLOSED for the lattice, not for spring media |
| `02` | fully-co-located contrastive parity-3 under training read noise | read-noise-fragile — forecloses **~100× below realistic** device noise (the two-read update, weak nudge, single reads). See [[lessons-ledger#contrastive-update-is-read-noise-fragile]] | `08` Phase 1d (strong nudge + per-synapse averaging) |
| `05` | autocatalysis parity-3 | BOUNDARY — no hidden-layer credit assignment in a single-layer mass-action net | — |
| `03` | noise-as-resource at parity-k≥4 | ADVANTAGE-FLAT — the noise edge does **not** scale with k (edge gaps +0.30/−0.06/+0.09 over k=3/4/5). See [[lessons-ledger#noise-as-resource]] | — |
| `07` | printing `01`'s two-read flow rule | FORECLOSE (provisional) — forecloses below realistic flow-readout noise, σ=0 control passing | the next row |
| `07` | four single-read / directed-aging redirect candidates | FORECLOSE (provisional), diagnostic — none is learns ∧ robust ∧ in-fabric; a temporal-EMA aging baseline **anti-aligns** (ρ = −0.14) | a fast/slow two-timescale medium (undesigned; [[hypotheses]] H4) |
| `06` | a random discrete memristor, trained once, update kept in-fabric | Phase 1 FORECLOSE — yield 0.09, median SNR 0.00 over 100 literature-sampled devices; only 5-bit devices pass. See [[lessons-ledger#non-idealities-interact]] | nowhere yet — a pre-selected / read-averaged / pulse-co-designed follow-up is undesigned (§4) |
| `08` | the in-fabric two-read rule at a weak nudge with single or averaged reads | forecloses at Phases 0, 1 and 1c (SNR 0.00, including every K up to 10⁴ on the differential pair at β = 0.1) | `08` Phase 1d |
| `08` | in-fabric learning with a per-synapse averager of realistic matching | Phase 1d: PASS at the ideal tier only; a 0.1% gain error gives 2.50 (7/20) → `in_fabric_achieved = False` | open circuit question (§5) |
| `08` | in-fabric learning on the buyable floating-gate board *as sold* | the published design has no run-mode local write (injection in program mode under the on-chip microcontroller) → audit ceiling `(cpu, physical)` | a custom cell (MPW) — not started |
| `09` / `fpaa-neural-net` | the owned Anadigm AN231E04 as a *learner* | structural (constraint #3) — switched-capacitor weights, host-written over SPI = electronic write = inference | it continues as the **inference anchor**, which is its purpose |

The `07` and `08` rows are **provisional** by their own verdicts (device parameters
are literature values, not measurements). They are listed as CLOSED because each
project accepted the result and changed course on it.

---

## 4. DEFERRED — what each subproject scoped out

**Observed**, per project:

- **`01`** — coupled oscillators deferred to `03`; no hardware (constraint #1; its
  hardware arm is `07`). **Since November:** *Experiment C* was a design draft with one scratch probe.
  **Arm 1 has since been run (2026-12-25/26; merged here 2026-12-30)** and passed on a
  purpose-built device; see [[verdict-registry]]. Still scoped out by `01`'s design:
  Arm 2 (the two-timescale medium), multi-unit architectures, snap cells embedded in
  B's lattice, read noise, hardware realism; and no novelty claim until two close
  papers are read. A *stability-regularized local rule* was downgraded: its motivation
  was the buckling that turned out to be the solver artifact. Read-noise follow-ups
  left unrun: an anneal from a fixed ~10× multiple of the measured contrast at each β,
  and a schedule sweep. B0's scope is one lattice (4×4), one I/O placement, one β and
  η; two of its three tasks had not plateaued at the budget.
- **`02`** — reaction-diffusion / DNA omitted; the DE "representability ceiling"
  thrown out (it under-converged *below* the in-situ result) and replaced by an
  L-BFGS Jacobian ceiling.
- **`03`** — oscillators / CRN / DNA out (own future specs); non-unitary attenuator
  paths and high-capacity (high-H) noise scaling left out; the noise win is scoped
  to the parity-3 frustrated edge only.
- **`04`** — non-unitary `U·Σ·V†` attenuators **off by default**; the full field/PDE
  simulator is a non-vetoing cross-check ("risks becoming the project"); parity-3 on
  the mesh not scoped (only parity-2); Arm 3a is a diagnostic-only control.
- **`05`** — reaction-diffusion + DNA deferred; the *driven* mass-action net demoted
  from primary to comparison (energy/gradient-flow net made primary so EP is rigorous,
  see [[lessons-ledger#gradient-flow-is-the-ep-license]]); node-perturbation reserved
  as an unbuilt escape contingency never reached.
- **`06`** — stopped at its Phase-1 FORECLOSE. Phase 2 was never reached
  (`classify_build` unfrozen). The follow-up its findings name — device pre-selection
  (≥ 5-bit), inference read-averaging, ν→0 pulse co-design — is **undesigned** and
  would need its own frozen verdict. The device read noise was never bench-measured
  (literature band); nothing was bought. Whether `06` ends here or gets that follow-up
  is an owner decision, not yet made.
- **`07`** — `classify_transfer` and `classify_build` unfrozen; the Phase-1 device-noise
  measurement that would de-provisionalize both FORECLOSEs is not done; the fast/slow
  two-timescale medium is a diagnosed direction, not a design.
- **`08`** — the board is **not bought**: the pre-registered budget awaits ratification
  and the vendor inquiry is drafted, not sent (`docs/superpowers/plans/2026-11-08-okika-prepurchase-checklist.md`).
  The bench characterization protocol is written and unrun. `classify_build` (the
  Phase-2a inference-grade build) is to be frozen only after a *measured* transfer
  verdict. The custom-cell (MPW) route to an in-fabric learner is not started. The
  same vendor's FlexAnalog boards are excluded — they are the switched-capacitor part.
- **`09`** — *(updated 2026-12-30)* the Tier-1 runner (digital twin → deploy → SPSA
  fine-tune) is written and passes against a simulated chip. **No hardware run has
  been made**, and the XOR and parity-3 circuits wait on a redesign the owner has to
  approve (found by desk review, not measured). Tier 2 (analog-native task) and Tier 3 (tiny ML
  benchmark) are gated and their classifiers unfrozen; the fidelity tolerance is
  pre-registered but uncalibrated (`TOL_CONFIRMED = False`).
- **seed** — Stage-2b convergence capstone deferred (below).

---

## 5. OPEN — the untested tail (the actionable part)

**Observed.** The H5 read-noise hypothesis is **per-substrate, not universal**
([[hypotheses]] H5). What moved since the last register, then what is still open:

| Arm | Status | Note |
|---|---|---|
| `01`-resistor/flow two-read rule | **closed since last register** — CONFIRMED-fragile (`07` Phase 0) | moved to §3 |
| `01`-elastic two-read rule | mechanism **tested** (H5-MECHANISM-CONFIRMED; wall ∝ β) — *side of realistic* **untestable** | no realistic σ exists for a printed/compliant lattice; needs a device number |
| `03` | **run, pending review** *(2026-12-30)* | reported `H5-TOLERANT` to zero-mean read noise and `BIAS-BINDS-FIRST` for a static offset between the two reads — on an unmerged branch, agent-registered, owner review outstanding. Stays OPEN here until `03` merges |
| `04`-Arm 3 (two-read) vs Arm 2 (single-read) | **untested** | existing noise is write-side only; predictions stay OPEN |
| `05`-C clean re-test (epochs ∝ β) | **AMBIGUOUS-leaning-EXCEPTION, confounded** | fixed-budget under-trained the low-β slices |
| `05`-D molecular noise on the *energy* net | **untested-by-confound** | the driven net can't separate XOR even offline |
| `08` Phase 1d on the differential-pair write model | **untested** | the cheapest next check; needs the pair wired into the averaging rule and its own pre-registration on fresh seeds |

Open questions the sweep surfaced:
- **A circuit question, outside every simulator here:** can a per-synapse two-phase
  integrator hold its two phases matched to ~3e-4 or better (one gain path for both
  phases, or chopping)? `08`'s existing sweep says pass/fail once that number exists.
  This is the current location of the "in-fabric **and** robust" problem.
- **A rule that does not subtract two large numbers** — unpiloted. It must not be
  piloted on parity-3 with ±1 inputs (the task's symmetry would cancel its main error
  exactly; [[lessons-ledger#benchmark-adequacy-gate]]).
- **How much read noise is shared between two reads one free/nudged interval apart?**
  Unknown for every device; a single-read σ does not answer it, and `08` shows the
  unshared fraction is what matters.
- **`02` vs `08` on nudge strength** — `02` saw the noise rescue saturate near β ≈ 0.5;
  `08` passes at β = 3–20 with averaging. Different devices and scoring; unreconciled.
- **Annealed read noise as a resource** — one pre-registered data point (`01`: helps
  at β = 0.05, hurts at β = 0.2; three seeds, one task). Generality open.
- **Basin selection as computation** — still one scratch probe. `01`'s Experiment C
  Arm 1 passed without it (one state per input), so this branch is untested, not
  foreclosed.
- **New from Experiment C (2026-12-30):** does a *lattice* of snap units learn, and can
  a lattice find such an element when it is not supplied? Learning from a bistable
  start is unreliable and its mechanism is not established (3 PASS, 1 NONE,
  1 INVALID). No noise has been put on the device. All `01`'s.

Cross-substrate hypotheses still open ([[hypotheses]]):
- **H1** — does the β→0 gradient-alignment limit transfer `01`→`03`? `01` has supplied
  its curve (1 − ρ ∝ β²); the `03` curve is unrun.
- **H4** — can a reversible, gradient-aligned contrastive update arise from purely
  *local* directed aging? Sharpened twice (it needs an in-fabric free-phase reference;
  on an elastic medium the useful nonlinearity arrives with hysteresis) — still a
  physics open problem.

**Hardware tier — gates have run; nothing is measured.**
- Every device number in `06`, `07` and `08` is a literature value or a pre-registered
  provisional: `σ_dev` (`06`), `σ_realistic_flow` (`07`), `σ_fg` and every write-side
  parameter (`08`, `params_confirmed = False`). No device has been characterized.
- `09` is the only arm that needs no purchase and no new theory to produce a
  measurement, and it has not been run. *(2026-12-30: its runner is written; the first
  measurement now waits on a circuit-redesign decision, not on code.)*
- **seed Stage-2b convergence capstone deferred** — direction aligns (sign-match
  0.90–1.00) but magnitude doesn't (ρ ≈ 0.3 < 0.8 bar); positivity projection,
  corrected tiny `lr`, and the polarity-blindness fix are built-but-unrun.
- **seed Stage-2b numbers are not reproducible from committed code** *(the seed's own
  caveat, 2026-12-26)* — the alignment, representability and convergence figures came
  from uncommitted scripts. Re-measuring them with a committed runner comes before
  the capstone.

**Interpretation.** The single largest thing the portfolio is *not* doing is still
**measuring any hardware at all** — every physical claim is simulation. Last
register that was constraint #1 holding gates that had not run; now the gates have
run, and the picture is sharper. Two arms stopped on their own verdicts (`06`
foreclosed, `07` redirected to a medium that does not exist yet). The boundary can
now move in exactly two places without new theory: **running `09`** (owned, free,
inference only) and **buying and characterizing the `08` board** (licensed by its
access gate, inference-grade). Neither tests the thesis directly; both would
replace provisional numbers with measured ones, which is what every provisional
verdict in §3 is waiting on. The thesis-level open science has narrowed to one
sentence: an in-fabric contrastive learner needs either a per-synapse integrator
matched to a few parts in 10⁴, or an update that does not subtract two large
numbers. Everything else in this register is a decision, not a to-do.

---

*Updated 2026-12-30 — a targeted update, not a full re-audit: the `01`-B row, the
`01` / `09` / seed entries and the `03` H5 arm, after merging `01`'s Experiment C
handoff and reading `03` (@ `a7d7600`, unmerged), `09` (@ `1ed88ad`) and the seed
(@ `de80945`). Everything else stands as compiled below.*

*Compiled 2026-12-24 during the sweep that harvested `01` (@ `eb642de`), `06`
(@ `40b69cb`), `08` (@ `d8a6110`) and `09` (@ `882e62a`); supersedes the 2026-06-25
register. `02`–`05`, `07` and the seed have no commits since their last harvest
beyond licensing and a rename, so their entries are carried forward. Compiled by the
`00` agent from its own reading of those sources this sweep, not from a three-reader
fan-out. This is a curated register — when a CLOSED item reopens or an OPEN arm is
run, update the matching [[verdict-registry]] or [[hypotheses]] entry first, then
reflect it here.*
