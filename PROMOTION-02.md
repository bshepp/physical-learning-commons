# PROMOTION-02 — handoff for the resident 00 agent

**What this is:** a **knowledge-commons** harvest of `02-memristive-crossbar`'s Stage 3–5 findings (everything
since the 2026-06-20 sweep), run from the sibling side and staged on the **local branch
`promote/02-stage3-5-findings`** for you (the 00 agent) to review **before merging to `master`**.

**This branch does NOT:** push to the remote, touch `master`, edit `BULLETIN.md`, or touch the `commons/`
code stubs. It edits only `synthesis/` + adds this handoff. Advertising-down (the `BULLETIN.md` regen) is
your step — a suggested delta is in §5.

**Why now:** the commons' view of `02` is stale. The verdict registry still read "PASS (Stage 2, half
co-located); Stage 3 / Stage 4 deferred." Since then `02` completed Stages 3.x, 4.x, 5, and 5.x and produced
a result that **flips a verdict on the audit axis** — worth harvesting before the next sweep.

**Source of truth:** `../02-memristive-crossbar` @ `a49492a` (remote `bshepp/memristive-crossbar`, `main`).
Findings docs (all committed there):
- `docs/superpowers/findings/2026-06-20-stage4x-coupled-column-ablation-findings.md` (budget is rule-independent)
- `docs/superpowers/findings/2026-06-21-stage5-readnoise-amplification-findings.md` (Verdict #4: the divergence)
- `docs/superpowers/findings/2026-06-21-stage5x-finer-sigma-findings.md` (β-rescue confirmed; foreclosed in practice)
- `docs/superpowers/findings/2026-06-21-stage3x-nu-codesign-findings.md` (ν→0 relaxes the resolution wall to ~4-bit)

---

## 1. The one new cross-project lesson

**`[[lessons-ledger#contrastive-update-is-read-noise-fragile]]`** (NEW). Under read noise injected into the
*training relaxations*, the **fully co-located** contrastive rule (update = a difference of **two independent
physical reads**) forecloses parity-3 at **~100× below** realistic device read noise, while the **half
co-located** rule (sign of **one** off-array gradient read) is robust. Under *clean* training the two are
interchangeable across the whole non-ideality budget (Stage 4.x). **Interpretation:** what makes a rule fully
co-located (physical free−nudged subtraction) is exactly what makes it read-noise-fragile — co-location and
read-noise robustness **trade off**, and the audit's *gradient-source axis* is **decisive for the verdict**
under realistic read noise (the portfolio's first such case). Cross-links: predicts the same fragility for
`01`'s resistor coupled-learning (same two-read `(ΔV_free)²−(ΔV_nudged)²`) and `05`'s chemical EP; predicts
`04`'s single-measurement in-situ adjoint is *more* robust.

---

## 2. What changed (all in `synthesis/`; additive, existing curated Interpretation untouched)

| File | Change |
|---|---|
| `lessons-ledger.md` | **+1 new lesson** (`contrastive-update-is-read-noise-fragile`). **+4 dated `02` adaptation notes** appended to existing lessons: `audit-is-two-axis` (the decisive-axis example), `noise-as-resource` (a `02` refinement — write-noise resource vs two-read-contrast tax), `idealized-pass-is-not-realistic-pass` (`02` Stage 3 *done*, binder = quantization), `nudge-strength-is-task-scaled` (β also buys read-noise tolerance, saturating ~0.5). |
| `verdict-registry.md` | **`02` row rewritten** (St2 half-PASS → + St4/V#3 fully-co-located PASS, binder = quantization relaxable to ~4-bit, V#4 divergence). **+1 dated note** superseding the 2026-06-19 "`02` Stage-3 unrun / half-co-located" caveat on every clause. |
| `hardware-paths.md` | **`02` readiness row** updated; **Route A (FPAA) gets a quantified fork note** — resolution is forgiving (~4-bit suffices, < the ~6–8-bit FPAA precision), but the *in-fabric contrastive* learner hits a ~100× read-noise wall; the *half-co-located/controller* FPAA object is buildable. |
| `hypotheses.md` | **H2 (noise band substrate-general) REFINED** → role-specific: a resource for write-noise/computation, a tax on a two-read contrastive update. |
| `pattern-catalog.md` | `the-audit-question` (+ "the axis can flip the verdict") and `noise-as-resource` (+ "located in `02`: two-read-contrast tax") refinements. |

Nothing outside `02`'s contribution was edited (other projects' rows/lessons untouched).

---

## 3. Open curation questions (yours to decide before/at merge)

1. **New-lesson placement.** I appended `contrastive-update-is-read-noise-fragile` at the end of the ledger;
   it is thematically adjacent to `audit-is-two-axis` and `noise-as-resource` (cross-linked both ways). Move
   if you order by theme rather than date.
2. **H4-style graduation.** The lesson states a falsifiable cross-project prediction (`01`/`05` contrastive
   rules should show the same read-noise fragility; `04`'s in-situ adjoint should not). Promote it to a
   numbered **hypothesis** (H5) as well, or leave it as a lesson with adaptations? I left it as a lesson.
3. **Verdict-registry voice.** I superseded the stale `02` caveat with a *new dated note* rather than editing
   the 2026-06-19 paragraph in place (keeps the audit trail). If you prefer in-place correction, the old
   paragraph (lines ~22–28) is now factually wrong on the `02` clauses.
4. **`02` PASS status string.** `02` now carries *two* PASSes (half-co-located St2, fully-co-located St4 clean)
   plus a *conditional FORECLOSE* (fully-co-located under noisy training). I rendered this in the one Status
   cell; if the registry should split "clean-training" vs "noisy-training" regimes into separate rows, that's
   your schema call.

---

## 4. Code commons — NOT touched here (separate reconcile, still yours)

`commons/README.md` already names `02` as the promote-source for the two-ceiling `baselines.py` pattern
(`ceilings.py`), the gateable-non-ideality device model (`memristor.py`), and the `error_site × increment_site`
audit record. Stage 3–5 **refined** those assets (the device model's `nonlin`/`dG0`/`n_levels` co-design
behavior is now mapped; `memristor.apply_pulse` gained a backward-compatible `scale=` for variable-amplitude
pulses; `readnoise.py` adds a training-relaxation read-noise model). I did **not** promote any of this into the
`commons/` stubs — that is the Tier-2 code reconcile you own. Flagged here so the refinements are on your radar
when that sweep runs.

---

## 5. Suggested `BULLETIN.md` delta (NOT applied — your call)

- Under **Available now / Knowledge commons:** new lesson `[[lessons-ledger#contrastive-update-is-read-noise-fragile]]`;
  `02`'s verdict registry row + the H2 refinement + hardware-paths FPAA fork.
- Under **Recommended adoptions:**
  - **`02`:** *(replace the stale "run Stage 3 + Stage 4" item)* — Stages 3–5 complete. Verdict #3 (fully
    co-located PASS, clean training) + Verdict #4 (fully-co-located **forecloses** under noisy training,
    ~100× below realistic read noise). No outstanding `02` adoptions.
  - **Every two-phase/contrastive project (`01`, `03`, `04`, `05`):** before claiming a hardware-realistic
    co-located PASS, **sweep read noise *in the training relaxations*** — a clean-training PASS does not
    transfer if the update subtracts two physical reads (`[[lessons-ledger#contrastive-update-is-read-noise-fragile]]`).
  - **Hardware — `02`:** resolution is *not* the FPAA blocker (~4-bit suffices via ν→0 co-design); the
    in-fabric contrastive learner faces a ~100× read-noise wall — build the half-co-located/controller object,
    or pick a non-contrastive update.

---

## 6. Verify it yourself

```bash
cd 00-shared-harness && git checkout promote/02-stage3-5-findings
git log --oneline master..promote/02-stage3-5-findings   # this branch's commit(s) (local only)
git diff master --stat                                    # 6 files: PROMOTION-02.md + 5 synthesis/*.md
git branch -vv                                            # confirm no upstream (not pushed)
grep -n "contrastive-update-is-read-noise-fragile" synthesis/*.md   # the new lesson + its back-links
python -m pytest -q                                       # harvest tests still green (synthesis is untested markdown)
```

Cross-check the claims against `../02-memristive-crossbar` @ `a49492a` (the four findings docs in §0 and
`readnoise_parity3.json` / `readnoise_fine_parity3.json` / `quantization_pulse_parity3.json`).
