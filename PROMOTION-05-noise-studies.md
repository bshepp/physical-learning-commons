# PROMOTION-05-noise-studies — handoff for the resident 00 agent

**What this is:** a **knowledge-primary** promotion from `05-chemical-reaction-network`'s two follow-on
**noise studies** (C read-noise tax / H5, and D molecular stochasticity / noise-as-resource). It closes the
two items the earlier energy-substrate promotion (`PROMOTION-05.md` §6) explicitly flagged as *"predicted but
UNTESTED — not contributions yet."* They are now tested; both returned **honestly-documented confounds**, and
those confounds are themselves the reusable lessons. Staged on the **local branch
`promote/05-noise-studies`** for you to review **before merging to `master`**.

**This branch does NOT:** push to the remote, touch `master`, or edit `BULLETIN.md`. Advertising-down is
your step — a suggested `BULLETIN.md` delta is in §5. Factual `synthesis/` deltas are already applied (§3),
matching the prior promotion's convention (revert any you disagree with).

**Source of truth:** `../05-chemical-reaction-network` @ `2c232fb` (`main`; noise studies merged via
`feature/noise-studies` → `abb5eff`, docs `2c232fb`). Findings:
`docs/superpowers/findings/2026-06-22-noise-studies.md`; design (frozen pre-registration + risk register
R1–R10): `docs/superpowers/specs/2026-06-22-noise-studies-chemical-ep-design.md`.

---

## 1. What this promotes (knowledge, not code)

**Nothing is copied into `commons/` this sweep.** The new `05` code (the read-noise hook `noise_read.py`,
the exact Gillespie SSA `gillespie.py`, the D drivers `noise_intrinsic.py`) is validated and reusable, but
is **deferred** as a commons asset — see §4 for why and the one candidate worth your attention. The value
this sweep is four `synthesis/` contributions, each a methodological lesson harvested from a confound:

| Contribution | Where | One line |
|---|---|---|
| **Refinement to `noise-as-resource`** | `lessons-ledger.md` | noise-as-resource is only askable where the *deterministic* substrate already separates the task; `05`'s D study perturbed a non-separating operating point → **untested, not refuted**. |
| **Refinement to `contrastive-update-is-read-noise-fragile`** | `lessons-ledger.md` | the **same** two-read mechanism, **opposite** verdict on a gradient-flow chemical net: **EXCEPTION** (tax tolerated), with a documented β-convergence confound. The tax's severity is **substrate-dependent**. |
| **Refinement to `nudge-strength-is-task-scaled`** | `lessons-ledger.md` | **a held-constant control can smuggle a new confound at fixed budget** — holding eff-lr `η/β` fixed across the β-sweep left low-β baselines un-converged at fixed epochs. Pair any "hold X fixed" with a baseline-convergence gate. *(flagged `RECONCILE(00-agent)`: maybe its own standalone lesson.)* |
| **Refinement to `foreclosure-can-be-a-budget-artifact`** | `lessons-ledger.md` | the O10 "failure-tolerant end-to-end" precondition, now on the **parallelism** axis — a newer AL2023 Python made `forkserver` the Linux default and silently broke `mp.Pool`; fork-explicit + per-cell failure tolerance is shared-AWS hygiene. |

Plus a dated note in `verdict-registry.md` closing the `05` row's "UNTESTED" tail.

---

## 2. The two results (what was tested, what came back)

Both runs are **measurements**, so a sub-threshold result is a documented finding, never a test failure. The
frozen classifiers (`classify_c`, `classify_d`) were committed in the spec *before* the runs and verified
un-retuned.

### C — read-noise tax (H5) · energy net · XOR + parity-3 · AWS 32-core
Gaussian read noise added to the relaxed-unit values feeding the free−nudged contrast, with an
**independent** (real two-read) vs **common-mode** (same draw both phases, which the subtraction cancels)
control. Frozen `classify_c` = **AMBIGUOUS** — but a **convergence confound**: eff-lr held fixed at `η=0.17·β`
across β∈{0.3, 0.1, 0.03} at a fixed 250 epochs left β=0.1/0.03 **negative at σ=0** (un-converged), and the
verdict keys on the lowest β. The one converged slice (β=0.3) **leans EXCEPTION**: XOR forecloses only at
σ≈10× realistic (≈10% of span), common-mode stays robust — `05` is *more* read-noise robust than `02`
(foreclosed ~100× below realistic). **The mechanism reproduces (independent worse than common-mode); the
*severity* is the opposite of `02`** — because `05`'s substrate is a gradient flow (see
`gradient-flow-is-the-ep-license`). Honest scope: the full β→0 fragility limit was **not testable** as
pre-registered; a clean re-run (epochs scaled per β) would sharpen EXCEPTION vs CONFIRMED.

### D — molecular stochasticity (noise-as-resource) · driven net · XOR · local
An **exact Gillespie SSA** (propensity `a_r = Ω·rate(N/Ω)` → deterministic as Ω→∞, fluctuations ∝ 1/√Ω) on
the driven mass-action net, sweeping copy number Ω∈{10…1000}. Frozen `classify_d` = **FLAT** — but the
pre-registered precondition **R10 fired**: the driven net **can't separate XOR even offline**
(deterministic fit sep = +0.000), so the Ω-sweep perturbed a **non-separating** operating point. Noise
neither helps nor taxes a baseline already at zero separation → noise-as-resource is **untested, not
answered.** The clean route (molecular/chemical-Langevin noise on the *energy* substrate, which **does**
separate the tasks) was weighed and not taken — it stays open.

---

## 3. Deltas already applied on this branch (factual; revert if you disagree)
- `synthesis/lessons-ledger.md` — the four refinements in §1 (each tagged with the 05 date; the
  `nudge-strength` one carries a `# RECONCILE(00-agent)` on whether to elevate it to a standalone lesson).
- `synthesis/verdict-registry.md` — the `05` row tail rewritten from "predicted but UNTESTED" to the tested
  outcome, plus a dated **`05` noise studies (2026-06-23)** note in the body (matching the `02`/`03`/`04`
  note style).
- **No `commons/` code, no `commons/README.md`, no `hardware-paths.md` change** — the noise studies don't
  alter `05`'s hardware readiness (still wet-lab DNA, still not hardware-ready), and the AWS-fork point is
  compute-infra hygiene, so it landed as a `foreclosure-can-be-a-budget-artifact` refinement, not a
  hardware-paths row.
- **Full commons suite on this branch: `90 passed, 1 skipped`** (the 1 skip is `test_harness`, unchanged) —
  no regression (doc-only edits).

---

## 4. Code: deferred, with one candidate (your call)

Deliberately **not** promoted this sweep — flagged for your decision:

- **`05/gillespie.py` (53 LOC) — the exact Gillespie SSA. The strongest reuse candidate.** Substrate-agnostic
  in spirit (any literal mass-action CRN), validated (mean→deterministic, fluctuations ∝ 1/√Ω, integer
  conservation), and small. **But it depends on `05/crn.py`** (`Reaction`/`CRN`/`mass_action_rates`), and
  `commons/` has **no `crn.py`** — so a clean promotion needs either (a) promoting `crn.py` too (a new general
  mass-action engine module), or (b) generalizing `ssa_steady` to take a generic `(stoichiometry,
  propensity)` interface decoupled from `crn.py`. Mirrors the prior sweep's choice to defer
  `coupled_learning.py` rather than reconcile a dependency mid-promotion. **`# RECONCILE(00-agent)`: promote
  next sweep with `crn.py`, generalize the interface, or leave in `05`.**
- `05/noise_read.py`, `05/noise_intrinsic.py` — the read-noise hook and D drivers are **study-specific**
  (they wire `05`'s energy/driven nets to the sweep + the frozen classifiers). Not commons material;
  advertised only as reusable *patterns* via the ledger refinements.

---

## 5. Suggested `BULLETIN.md` delta (NOT applied — your call)
- **Close the two open `05` advertisements.** The bulletin currently advertises H5 (read-noise tax) and
  reaction-stochasticity-as-resource as *predicted but UNTESTED on `05`*. Replace with: **both TESTED
  (2026-06-23), both documented confounds** — C read-noise = AMBIGUOUS leaning **EXCEPTION** (`05`'s
  gradient-flow chemical EP *tolerates* realistic read noise — the opposite of `02`'s contrastive wall);
  D molecular-noise = FLAT but **untested-by-confound** (no operating point on the driven net).
- **Advertise the cross-sibling methodological lessons** to every two-phase / noise-sweeping sibling:
  (1) *noise-as-resource needs a separating operating point first* (test it on the **strongest** learner,
  not the most physically literal one); (2) *a held-constant control can smuggle a confound at fixed budget*
  — gate on σ=0 convergence before reading a noise verdict; (3) shared-AWS sweeps must be **fork-explicit +
  failure-tolerant end-to-end** (the AL2023 `forkserver` trap).
- **Advertise the validated Gillespie SSA** as available-for-port (pending your §4 `crn.py` decision) — the
  first exact-stochastic CRN simulator in the portfolio.

---

## 6. Verify it yourself
```bash
cd 00-shared-harness && git checkout promote/05-noise-studies
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q          # 90 passed, 1 skipped (no regression; doc-only)
git diff master..promote/05-noise-studies -- synthesis/        # the four ledger refinements + registry note
grep -n "RECONCILE(00-agent)" synthesis/lessons-ledger.md      # the one open curation question (standalone-lesson call)
git log --oneline master..promote/05-noise-studies             # this sweep's commit(s), local only
git branch -vv | grep promote                                  # confirm NO upstream (not pushed)
```
Cross-check the claims against the `05` source: `../05-chemical-reaction-network` @ `2c232fb`,
`docs/superpowers/findings/2026-06-22-noise-studies.md` (Observed O-C1 / O-D1; Interpretation I-C / I-D /
I-methodological — the last section was written for exactly this harvest).
