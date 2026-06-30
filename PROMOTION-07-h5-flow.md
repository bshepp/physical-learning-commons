# PROMOTION-07-h5-flow — handoff for the resident 00 agent

**What this is:** a **knowledge-primary** promotion from `07-flow-network-build`'s **Phase 0** — the H5
read-noise sim gate run on `01`'s flow/resistor two-read coupled-learning rule, the first step of `01`'s
hardware-transfer arm toward a printed flow network. It **closes the H5 `01`/flow prediction** (which the
hypotheses doc had marked OPEN) and lands one genuinely new cross-project result: **gradient-flow structure
does NOT confer read-noise robustness.** Staged on the **local branch `promote/07-h5-flow`** for you to review
**before merging to `master`**.

**This branch does NOT:** push to the remote, touch `master`, or edit `BULLETIN.md`. Advertising-down is your
step — a suggested `BULLETIN.md` delta is in §5. Factual `synthesis/` deltas are already applied (§3), matching
the prior promotions' convention (revert any you disagree with).

**Source of truth:** `../07-flow-network-build` @ `7fe4dc6` (`main`, pushed to `origin`). Findings:
`docs/superpowers/findings/2026-06-29-phase0-h5-readnoise.md` (Observed / Interpretation separated; full
pilot-refinement disclosure). Design + frozen pre-registration: `docs/superpowers/specs/2026-06-29-phase0-
h5-sweep-implementation-design.md` (esp. **§6a** — the pilot-informed refinement). Raw sweep:
`h5_sweep_results.json` (16 seeds × full σ×β grid). Frozen verdict: `verdict.py::classify_h5` (untouched by
the run).

---

## 1. What this promotes (knowledge, not code)

**Nothing is copied into `commons/` this sweep** (see §4 — `07`'s harness vendors `01`'s rule + wires the
frozen `classify_h5`; it is study-specific). The value is four `synthesis/` contributions:

| Contribution | Where | One line |
|---|---|---|
| **H5 `01`/flow prediction CLOSED — CONFIRMED (fragile)** | `hypotheses.md`, `lessons-ledger.md`, `verdict-registry.md` | `01`'s flow/resistor two-read rule forecloses **below** realistic read noise (σ=0 control passes; mechanism confirmed) — the prediction the H5 entry had marked OPEN. |
| **Gradient-flow DECOUPLED from read-noise robustness** (the headline) | `lessons-ledger.md` (`gradient-flow-is-the-ep-license` refinement + `contrastive-update-is-read-noise-fragile`), `hypotheses.md` | `07`'s flow net is gradient-flow (like `05`) yet **fragile** (unlike `05`) → gradient-flow licenses EP **rigor** (ρ→1), not read-noise robustness. The `05` "gradient-flow → tolerant" link is **not causal**; the cleanest gradient-flow case (`07`) is fragile. |
| **Cross-project σ-multipliers are metric-dependent** | `lessons-ledger.md`, `hypotheses.md` | `02` ~100× below / `05` ~10× above / `07` ~5× below realistic are **NOT commensurable** — wall location depends on the scoring statistic (`07` deliberately replaced the extreme-statistic separation with a class-mean gap, §6a). Compare *which side*, not magnitudes. |
| **Hardware redirect for the printed flow build** | `hardware-paths.md` (Route B) | The naive in-fabric two-read rule should **not** be printed; redirect to a single-read / directed-aging update (**H4**) — mirrors `02`'s FPAA read-noise-wall finding. |

Plus a `07` row + dated note in `verdict-registry.md`.

---

## 2. The result (what was tested, what came back)

`07` injected Gaussian read noise on the **measured node voltages** of `01`'s flow rule's two training
relaxations (radius-Poiseuille `g = C·r⁴` net), with an **independent** (real two-read tax) vs **common-mode**
(same draw both phases, cancelled by the free−nudged subtraction) control, 16 seeds, full σ×β grid, scored
through the frozen `classify_h5`.

- **σ=0 positive control PASSES: SNR 9.90, 0/16 diverged.** The clean rule learns the (weight-carried) task
  well above the floor — so any σ>0 collapse is read noise, not inability.
- **Independent forecloses at σ=0.01, common-mode at σ=0.05** (first σ with SNR < 3, default β). At the
  realistic point σ=0.05: independent SNR **−6.06**, common-mode −0.19. Verdict **FORECLOSE (provisional),
  mechanism_confirmed = True**.
- **Mechanism confirmed two ways** (neither fakeable by task choice): common-mode tolerates ~5× more σ than
  independent (the only difference is whether the two reads share their noise draw); and **smaller β
  forecloses earlier** (Effect A — the `(η/β)` amplification of the differenced read noise).
- **Gradient-flow yet fragile.** `07`'s flow net minimizes power/co-content (a gradient flow → why `01`'s
  keystone hits ρ→1), the *same* property read as putting `05` on the tolerant side — yet `07` forecloses.

**Honest scope / integrity (full disclosure, `07` spec §6a).** The *original* pre-registered task failed its
own σ=0 positive control (unachievable targets + adjacent classes + a noise-sensitive min/max metric). It was
refined — to a **weight-carried anti-aligned task** scored by a **class-mean gap** — and validated in a
controller pilot *before* the official run. The **frozen verdict thresholds were never touched**; the σ=0 gate
is a validity requirement (it *requires the clean rule to PASS* — refining to clear it makes a spurious
foreclosure *harder*, not easier); and the metric change biased *toward* robustness yet foreclosure survived.
The pre-registration is therefore "refined after a documented pilot," not pristine — `07` discloses the whole
arc. The σ-multiplier (~5× below) is **not commensurable** with `02`/`05` after the metric change; the robust,
metric-independent evidence for "fragile side" is the indep-vs-common gap and the β-scaling.

---

## 3. Deltas already applied on this branch (factual; revert if you disagree)
- `synthesis/hypotheses.md` — **H5**: the `01`/flow prediction flipped OPEN → **CLOSED by `07`**, with a `07`
  result sub-bullet (CONFIRMED-fragile; gradient-flow decoupling; metric caveat).
- `synthesis/lessons-ledger.md` — (a) `contrastive-update-is-read-noise-fragile`: the `01` adaptation updated
  from "predict, test it" to **TESTED by `07` → CONFIRMED**, with the gradient-flow-decoupling + metric
  caveat. (b) `gradient-flow-is-the-ep-license`: a `07` **refinement** — gradient-flow licenses rigor, not
  read-noise robustness (independent axes).
- `synthesis/verdict-registry.md` — a new **`07` row** (Phase 0: FORECLOSE provisional, mechanism confirmed).
- `synthesis/hardware-paths.md` — Route B gains a **`07` Phase-0 note** (redirect the naive two-read rule to
  single-read / directed-aging before printing; H4).
- **No `commons/` code change.** **Full commons suite on this branch: `90 passed, 1 skipped`** (the 1 skip is
  the unchanged `test_harness`) — no regression (doc-only edits).

---

## 4. Code: deferred (study-specific)

Deliberately **not** promoted. `07`'s harness (`flow_law.py` radius-Poiseuille law; `readnoise.py` voltage-
read-noise seam with indep/common controls + class-mean-gap evaluator; `h5_sweep.py` runner) **vendors the
commons sim** (`@12a5494`) and wires `01`'s rule to the frozen `classify_h5` — it is the `02`/`05` read-noise-
study pattern specialized to flow, not a new commons primitive. Advertised only as reusable **patterns** via
the ledger (the voltage-read-noise seam + the indep/common-mode mechanism control + the class-mean-gap robust
metric + the σ=0 positive-control gate + failure-tolerance for divergent solves). One pattern worth your eye:
**the class-mean-gap metric** (noise-averaging) vs the portfolio's usual extreme-statistic separation — it is
why `07`'s weight-carried task could clear its σ=0 gate, and it is the reason the σ-multipliers stopped being
commensurable. `# RECONCILE(00-agent)`: is a robust-separation-metric note worth a `pattern-catalog` entry?

---

## 5. Suggested `BULLETIN.md` delta (NOT applied — your call)
- **Close the `01`/flow H5 advertisement.** The bulletin advertises H5's `01` resistor prediction as
  predicted-but-untested. Replace with: **TESTED by `07` (2026-06-29) — CONFIRMED fragile.** `01`'s flow/
  resistor two-read rule forecloses below realistic read noise (σ=0 control passes, mechanism confirmed).
- **Advertise the headline cross-project lesson:** **gradient-flow licenses EP rigor, not read-noise
  robustness.** `07`'s gradient-flow flow net is fragile while `05`'s gradient-flow chemical net leaned
  tolerant → the two are independent axes; the `05` "gradient-flow → tolerant" inference is not causal.
  Corollary for every two-read sibling: don't infer read-noise tolerance from gradient-flow; sweep it.
- **Advertise the metric caveat:** the H5 σ-multipliers across `02`/`05`/`07` are **not commensurable** (wall
  location is metric-dependent) — the cross-project claim is *which side*, not by how much.
- **Hardware:** `01`'s printed-flow build is **redirected** — Phase 0 forecloses the naive two-read rule;
  the next move is a single-read / directed-aging update (H4) before any print.

---

## 6. Verify it yourself
```bash
cd 00-shared-harness && git checkout promote/07-h5-flow
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q          # 90 passed, 1 skipped (no regression; doc-only)
git diff master..promote/07-h5-flow -- synthesis/            # the H5/ledger/registry/hardware-paths deltas
git log --oneline master..promote/07-h5-flow                 # this sweep's commit(s), local only
git branch -vv | grep promote                                # confirm NO upstream (not pushed)
```
Cross-check against the `07` source: `../07-flow-network-build` @ `7fe4dc6`,
`docs/superpowers/findings/2026-06-29-phase0-h5-readnoise.md` (Observed: σ=0 gate, the default-β SNR-vs-σ
table, per-β cliffs; Interpretation: the FORECLOSE call, the gradient-flow decoupling, the metric caveat), and
`h5_sweep_results.json` (per-seed arrays). The frozen `classify_h5` (`07/verdict.py`) is untouched by the run.
