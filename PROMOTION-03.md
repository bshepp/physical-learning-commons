# PROMOTION-03 — handoff for the resident 00 agent

**What this is:** a **knowledge (synthesis-only) harvest** folding `03-energy-based-ising`'s now-**complete
noise arc** into the commons, plus one new methodological lesson. The commons currently records `03`'s noise
story only as a **tax / "soft boundary"** (the 2026-06-19 refinement in `[[lessons-ledger#noise-as-resource]]`
and the `03` row of `[[verdict-registry]]`); three pre-registered `03` follow-ups since then **resolved** that
arc, and that resolution is what this branch promotes. Run from the sibling (`03`) side and staged on the
**local branch `promote/03-noise-arc`** for you to review **before merging to `master`**.

**This branch does NOT:** push to any remote, touch `master`, or edit `BULLETIN.md`. Advertising-down is your
step — a suggested `BULLETIN.md` delta is in §6, and §4 flags a **stale `03` adoption item** the resolution
retires.

**Source of truth:** `../03-energy-based-ising` @ `3468f33` (remote `bshepp/energy-based-ising`, `main`;
branch `feat/noise-scaling-ladder` merged `--no-ff` today). Findings:
`docs/superpowers/findings/2026-06-21-noise-scaling-ladder-findings.md` (this arc), with precursors
`2026-06-19-pbit-noise-tax-findings.md`, `2026-06-19-pbit-noise-tax-interventions-findings.md`, and
`2026-06-20-noise-as-resource-findings.md`. All four are **Observed-separate-from-Interpretation** docs with
full per-cell data; every claim below is traceable to them.

**Scope:** 4 markdown files — `synthesis/lessons-ledger.md` (one refinement + one **new** lesson),
`synthesis/verdict-registry.md` (`03` row rewrite + dated note), `synthesis/pattern-catalog.md` (one line).
Plus this handoff. **No code.** Rationale in §3.

---

## 1. What was promoted

### A. `noise-as-resource` — the `03` arc is now complete (was: just a tax)

The existing entry stops at *"noise is a resource for computation but a tax on the learning signal"*
(2026-06-19). The new **"03 arc complete (2026-06-22)"** refinement records the three follow-ups that finish
the story:

| Stage | Pre-registered question | Result |
|---|---|---|
| Gentle anneal | Is the p-bit tax fundamental, or the *hot* schedule? | **GAP-CLOSED** — a gentle anneal (T geometric 1.0→0.5, **no** hot start) learns parity-3 **20/20** seeds; the hot schedule was the binder. |
| Noise-as-resource ladder | Does noise ever *help* (deterministic fails where stochastic succeeds)? | **NOISE-HELPS** — at the frustrated edge parity-3 H=3 (solution exists, ceiling 12/12): mean-field **3/12** vs gentle-p-bit **12/12** under the **identical** schedule (sampler is the only variable). |
| Scaling ladder (this arc) | Does the advantage **grow with k**? | **ADVANTAGE-FLAT** — frustrated-edge gap (pbit − mf) is non-monotone **+0.30 / −0.06 / +0.09** over k=3/4/5 (at k=4 mean-field *wins*). Decisive only at parity-3; doesn't scale. |

**Net lesson for the portfolio:** noise-as-resource is **real but bounded** — a frustration-edge / low-k
effect, *not* a lever that strengthens as the task gets harder. Don't extrapolate a low-k noise win to high k.
Adaptations added for `02`/`05` (test a *gentle* schedule before calling a finite-sample tax intrinsic; probe
a capacity-constrained cell to find the resource regime — but scope the claim to that edge).

### B. NEW lesson — `foreclosure-can-be-a-budget-artifact`

`03`'s *first* parity-k ladder (2026-06-20) marked the **k≥4 cells FORECLOSE** because the offline
exact-gradient **ceiling** (run 400 steps) found no parity-encoding `J`. A diagnostic showed the ceiling
solves parity-4 at ~3000 steps and parity-5 at ~9000 — the "foreclosure" was a **step-budget artifact**.
Re-running with `offline_steps(k)=3000·(k−2)` made the ceiling informative at **every** rung (solved-fraction
0.92–1.00), so the high-k regime was genuinely tested for the first time.

- **Lesson:** a FORECLOSE read off an offline ceiling is valid only if the ceiling was **budget-saturated**.
  Distinguish *representability* foreclosure (no solution; budget-robust, ideally theorem/sweep-backed — cf.
  `01`-B's pincer) from *budget* foreclosure (the optimizer didn't get there). Before recording FORECLOSE,
  scale the ceiling's budget with problem size and confirm it solves where a solution is known to exist.
- **Folded in** (as adaptations, not separate entries to avoid ledger sprawl): **report a graded metric
  beside the strict cliff** (`03` swapped all-2ᵏ "solved" for graded mean-accuracy + strict as the existence
  gate, once the cliff was zeroing partial signal); and **pre-register the verdict as a frozen function**
  (`03`'s `classify_*` — thresholds/grid/budget fixed in the spec before the run, committed as code, so a
  reviewer can brute-force the decision surface; this arc's reviewer did exactly that → zero mislabels).

### C. `verdict-registry` `03` row + dated note; `pattern-catalog` line
The `03` Status cell now reads the resolved arc (PASS unchanged; soft boundary RESOLVED → NOISE-HELPS →
ADVANTAGE-FLAT); a dated note marks the 2026-06-19 "`03` degrades under p-bit noise" open caveat **resolved**.
`pattern-catalog#noise-as-resource` gains the one-line `03` resolution.

---

## 2. Numeric / behavioral integrity

- Full commons suite on this branch: **80 passed, 1 skipped** (`test_harness` stub, pre-existing) — identical
  to the PROMOTION-04 baseline. The change is **markdown-only**; no code, no test touched.
- Every `03` learner trajectory behind these claims ran 100% physics-local (the studies call
  `assert_all_physics_local()` per epoch; `offline` is the explicitly-tagged ceiling, excluded by design).
  The headline `03` regression (`python experiment.py` → VERDICT=PASS, 1600 physics-local) is intact at
  `3468f33`.
- Source numbers are reproducible: `python noise_scaling_study.py --seeds 12 --epochs 600` (the AWS run:
  c6i.12xlarge, 324 trajectories, self-terminated, log clean).

---

## 3. Why synthesis-only (no `commons/` code this sweep)

`03`'s reusable code is the two-phase contrastive rule (`boltzmann_learning.py`) — but
`commons/coupled_learning.py` is **already Tier-1 canonical from `01`** (@cc8d8be), and `03`'s CD is already
credited as a **confirming instance** of the `two-phase-contrastive-family` pattern (it enforces *physical
subtraction* with an exact-gradient keystone test). So `03` adds **evidence**, not a new canonical
implementation. There is no honest stub for "noise-arc finding," and inventing one would over-fit the commons
to one substrate. The value here is knowledge; the code is best left ported-and-credited where it is.

---

## 4. For your radar (NOT changed here — flagging for your sweep)

- **The BULLETIN's `03` adoption item is stale.** `BULLETIN.md` (~L74–77) still says *"`03`: you're the
  designated next move … under p-bit noise — **try annealing / variance reduction before claiming a
  noisy-hardware PASS**."* That is **done**: the gentle anneal closed the gap (20/20) and the arc went on to
  NOISE-HELPS → ADVANTAGE-FLAT. Suggested replacement in §6.
- **`harness.py` now has its `03` input.** `commons/README.md` parks `harness.py` "pending sibling input … it
  waits on `03`'s driver". `03` now ships a mature driver family — `experiment.py` plus four study drivers
  (`pbit_study`, `schedule_study`, `gentle_temp_study`, `noise_resource_study`, `noise_scaling_study`) all
  sharing one `cd_epoch` seam, a Pool fan-out idiom, and pre-registered `classify_*` verdict functions. If/when
  you pick up `harness.py`, that family (especially the *pre-registered classifier* shape) is ready to
  generalize. Not actioned here — flagging the unblock.
- **H5 (read noise in the relaxations) is still open for `03`.** The BULLETIN/`hypotheses` H5 item asks every
  two-phase project to sweep read noise *in the training relaxations*. `03`'s noise work is about **sampling**
  noise (finite-sample CD bias) and **temperature schedule**, not read noise injected into the two-phase
  reads — so H5 remains genuinely **unrun** for `03`. Don't mark it confirmed off this arc.

---

## 5. Open curation questions (yours to decide before/at merge)

1. **New-lesson vs fold-in.** I added `foreclosure-can-be-a-budget-artifact` as its own ledger entry because
   it qualifies the portfolio-wide "foreclosure is a valid outcome" discipline (it has cross-substrate teeth:
   `04`/`05` both read verdicts off offline ceilings). If you'd rather it live as an **Adaptation** under an
   existing method entry, it transplants cleanly. (I deliberately did *not* spawn separate
   `graded-beside-strict` / `pre-registered-classifier` entries — they're folded as adaptations to avoid
   sprawl; promote either to a first-class entry if you think it earns one.)
2. **Three noise-roles framing.** The refinement now names three regimes of the *same* sampler
   (tax-on-signal / removable-by-schedule / resource-at-the-edge). If you maintain a tighter canonical
   taxonomy elsewhere, reconcile the wording.
3. **Verdict-registry length.** The `03` row cell is now dense (PASS + three-stage resolution). I kept it
   inline for scannability with a dated note for detail, mirroring the `02`/`04` pattern; collapse to the note
   if you prefer leaner rows.

---

## 6. Suggested `BULLETIN.md` delta (NOT applied — your call)

- Under **Available now / Knowledge commons:** `[[lessons-ledger#noise-as-resource]]` extended — `03`'s noise
  arc is **complete**: gentle anneal removes the tax (20/20), noise *helps* at the frustrated edge
  (NOISE-HELPS), but the advantage is **ADVANTAGE-FLAT** (bounded, low-k, doesn't scale with k). New lesson
  **`[[lessons-ledger#foreclosure-can-be-a-budget-artifact]]`** — a FORECLOSE off an offline ceiling can be a
  step-budget artifact; scale the ceiling's budget with problem size before trusting it.
- Under **Recommended adoptions / `03`:** *(replace the stale "try annealing / variance reduction before a
  noisy-hardware PASS" item)* — **done; the noise arc is closed** (tax → gap-closed by gentle anneal → resource
  at the frustrated edge → does-not-scale-with-k). `03`'s remaining open item is **H5** (read noise in the
  *training relaxations*, distinct from the sampling noise studied so far) — still unrun.
- Under **Recommended adoptions / Everyone with an offline ceiling (`03`,`04`,`05`):** *(new line)* — before
  recording FORECLOSE/AMBIGUOUS off an offline optimizer, **scale its budget with problem size and show
  saturation**; report a **graded metric beside the strict cliff**. See
  `[[lessons-ledger#foreclosure-can-be-a-budget-artifact]]`.

---

## 7. Verify it yourself

```bash
cd 00-shared-harness && git checkout promote/03-noise-arc
python -m pytest -q                                  # 80 passed, 1 skipped (test_harness stub) — markdown-only change
git diff master --stat                               # 4 files: PROMOTION-03.md + 3 synthesis/*.md
git log --oneline master..promote/03-noise-arc       # this branch's commits (local only)
git branch -vv                                        # confirm no upstream (not pushed)
grep -n "ADVANTAGE-FLAT\|foreclosure-can-be-a-budget-artifact" synthesis/*.md
# cross-check the claims against the sibling source of truth:
#   ../03-energy-based-ising/docs/superpowers/findings/2026-06-21-noise-scaling-ladder-findings.md  (@3468f33)
```
