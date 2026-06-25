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
provenance) is kept separate from *Interpretation* (what it implies). Line
references are to files as of the 2026-06-25 sweep; verify before acting.

---

## 1. The six governing constraints (the "why")

Almost every not-done item traces to one of these. They are stated in
`../README.md` (portfolio conventions), `../CLAUDE.md` (the two hard rules), and
`SEED.md`/`../docs/superpowers/specs/2026-06-18-meta-project-design.md`.

| # | Constraint | What it forbids / defers |
|---|---|---|
| 1 | **Compute-first** — no hardware until the sim earns it | No hardware exists anywhere. `02`/`05` builds held; `06`/`07`/`08` are verdict-gated. Only `01`-resistor is marked "earned" in [[hardware-paths]]. |
| 2 | **Foreclosure is a valid end** — don't force a PASS | Once a frozen verdict returns negative, levers stop. Six foreclosures are accepted as final (§3). |
| 3 | **"Who computes the update?"** — host-gradient = inference, not learning | Whole device classes excluded. The owned Anadigm AN231E04 FPAA (switched-cap, host-written) ejected from `06` → separate `fpaa-neural-net`. `04`-Arm 2 capped at BOUNDARY. See [[lessons-ledger#audit-is-two-axis]]. |
| 4 | **Verdicts frozen before runs** | Later-phase verdict fns left as `NotImplementedError` (`classify_transfer`/`classify_build` in all three hardware repos) until their protocol is designed. No tuning thresholds to results. |
| 5 | **Two hard rules of the commons** — don't build `commons/` ahead of siblings; the write boundary | `commons/harness.py` left a stub on purpose (the last one). `00` never edits a sibling's code/findings — only advertises down + the one CLAUDE.md pointer. |
| 6 | **Decomposition rule** — split where physics differs, merge where same | Coupled oscillators, reaction-diffusion, DNA strand-displacement deferred to their own future specs, not built inside `03`/`05`. "Thermodynamic" merged away into Ising. |

---

## 2. Commons / harness `00` — negative space

**Observed.**
- **`commons/harness.py` is the last remaining stub** (`raise NotImplementedError`;
  test module-level-skipped → this is the "1 skipped" in `84 passed, 1 skipped`).
  It is the verdict-driver layer, deliberately not generalized: building it from
  `01`+`03` alone would over-fit; it waits for `05`'s and `self-assembly`'s
  drivers to promote (`commons/README.md`; `BULLETIN.md`).
- **Three assets are promotion-ready but deliberately unfolded:** `05`'s
  `gillespie.py` (exact SSA) — blocked on a `commons/crn.py` interface decision;
  `05`'s chemical coupled-learning rule + driver — blocked on a generalize-vs-split
  decision for `coupled_learning`; the `relax_ode` stiff-ODE seam — kept bundled
  in `energy.py` until a *second* ODE substrate consumes it (`commons/energy.py`
  l.21–23 `RECONCILE`).
- **Two open `RECONCILE(00-agent)` notes** parked to a future sweep rather than
  resolved now: the `audit.py` one-axis shim (l.107–109); the `energy.py` ODE
  seam.

**Interpretation.** The commons has no findings of its own to test — by charter
it harvests, it doesn't generate. Its negative space is entirely constraint #5:
*nothing here gets built until a sibling has earned it.*

---

## 3. CLOSED — the accepted foreclosures (constraint #2)

These are *answers*, not gaps. Full detail in [[verdict-registry]]; this is the
index of "levers we stopped pulling."

| Where | Closed / bounded | Binding reason |
|---|---|---|
| `self-assembly` | single-rail parity-3 | **theorem** — passive monotone ⇒ max-principle ⇒ output monotone ⇒ can't separate parity |
| `self-assembly` | differential parity-3 | BOUNDARY at a non-volatility cusp (best feasible SNR 1.39 < 3); 6× dynamic range inert |
| `01`-B | elastic parity-3 | **pincer** — stable regime can't represent it; non-monotone regime buckles (multistable, breaks two-phase rule). See [[lessons-ledger#expressivity-multistability-pincer]] |
| `02` | fully-co-located contrastive parity-3 | read-noise-fragile — forecloses **~100× below realistic** device noise (the two-read update). See [[lessons-ledger#contrastive-update-is-read-noise-fragile]] |
| `05` | autocatalysis parity-3 | BOUNDARY — no hidden-layer credit assignment in a single-layer mass-action net |
| `03` | noise-as-resource at parity-k≥4 | ADVANTAGE-FLAT — the noise edge does **not** scale with k (edge gaps +0.30/−0.06/+0.09 over k=3/4/5). See [[lessons-ledger#noise-as-resource]] |

---

## 4. DEFERRED — what each subproject scoped out

**Observed**, per project:

- **`01`** — coupled oscillators deferred to `03`; elastic kept only as a future
  *update mechanism* (directed aging), not a parity bet; no hardware (constraint #1).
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
- **`06`/`08`** — the FPAA split out to `fpaa-neural-net` (inference-only, constraint
  #3); `08` scoped as *aspirational/trailing* (floating-gate parts aren't buyable as
  discretes — integrated-only); both leave `classify_transfer`/`classify_build` as
  `NotImplementedError` (constraint #4).

---

## 5. OPEN — the untested tail (the actionable part)

**Observed.** The H5 read-noise hypothesis is frozen **per-substrate, not
universal** ([[hypotheses]] H5), and four arms are untested:

| Arm | Status | Prediction |
|---|---|---|
| `01`-resistor two-read rule | untested | fragile like `02` (never read-noise-tested in training relaxations) |
| `04`-Arm 3 two-read contrastive | untested | fragile (existing noise is write-side only, not training-relaxation reads) |
| `05`-C clean re-test (epochs ∝ β) | **AMBIGUOUS-leaning-EXCEPTION, confounded** | fixed-budget under-trained low-β slices; a converged re-run would sharpen EXCEPTION vs CONFIRMED |
| `05`-D molecular noise on the *energy* net | **untested-by-confound** | the *driven* net can't separate XOR even offline, so noise-as-resource there is untested, not refuted |

Two cross-substrate hypotheses still open ([[hypotheses]]):
- **H1** — does the β→0 gradient-alignment limit transfer `01`→`03`?
- **H4** — can a reversible, gradient-aligned contrastive update arise from purely
  *local* directed aging? (a physics open problem — the heart of `07`).

**Hardware tier — almost nothing tested yet, by design:**
- `06` (memristor) & `07` (flow) — **Phase 0 not run**; `σ_dev` / `σ_realistic_flow`
  provisional, unmeasured; no device characterized; H5 runners unwritten (delegated
  to each sibling's own agent).
- `08` (floating-gate) — **Phase 0 *has* run** (its agent, 2026-06-24,
  `docs/.../findings/2026-06-24-phase0-h5-readnoise-findings.md`): the buildable
  half-co-located rule PASSes (SNR 15.45), but the genuinely in-fabric two-read rule
  FORECLOSEs (SNR 0). **A Phase-0 PASS does not certify in-fabric learning.** `σ_fg=0.01`
  stays provisional (`sigma_confirmed=False`). The open design problem: a rule that is
  *simultaneously* in-fabric **and** read-noise-robust — unsolved.
- **`self-assembly` Stage-2b convergence capstone deferred** — direction aligns
  (sign-match 0.90–1.00) but magnitude doesn't (ρ ≈ 0.3 < 0.8 bar); positivity
  projection, corrected tiny `lr`, and the polarity-blindness fix are built-but-unrun.

**Interpretation.** The single largest thing the portfolio is *not* doing is
**building any hardware at all** — every physical claim is still simulation,
gated behind read-noise verdicts that (for `06`/`07`) haven't run. That is
constraint #1 working as intended, not a gap. The genuinely *open science* (vs.
deliberately-closed) is narrow and enumerable: the four H5 arms, H1/H4, and `08`'s
"in-fabric AND robust" rule. Everything else in this register is a decision, not a
to-do.

---

*Compiled 2026-06-25 from a three-reader audit of `synthesis/`, `commons/`, and
the siblings `01`–`08` + `self-assembly`. This is a curated register — when a
CLOSED item reopens or an OPEN arm is run, update the matching [[verdict-registry]]
or [[hypotheses]] entry first, then reflect it here.*
