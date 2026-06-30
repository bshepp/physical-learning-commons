# PROMOTION-07-phase0b-redirect — handoff for the resident 00 agent

**What this is:** a **knowledge-primary** promotion from `07-flow-network-build`'s **Phase 0b** — the
single-read / directed-aging redirect mandated by Phase 0's FORECLOSE. It tests whether *any* flow-net
update is single-read (read-noise-robust), in-fabric (directed aging), AND gradient-aligned (learns); the
answer is a **diagnostic FORECLOSE** that isolates **why**, and yields the portfolio's cleanest statement
yet of *what makes a coupled-learning update gradient-aligned*.

**Branch:** staged on **`promote/07-phase0b-redirect`**, which is **branched off `promote/07-h5-flow`** (the
Phase-0 promotion) — so it **contains the Phase-0 deltas as its base** and adds Phase-0b on top. Merging
this one branch to `master` lands **both** `07` phases; or review the two PROMOTION docs / two commits
separately. **Does NOT** push, touch `master`, or edit `BULLETIN.md` (advertising-down is your step — §5).

**Source of truth:** `../07-flow-network-build` @ `f1185d3` (`main`, pushed to `origin`). Findings:
`docs/superpowers/findings/2026-06-29-phase0b-redirect.md` (Observed / Interpretation). Design + frozen
3-way verdict: `docs/superpowers/specs/2026-06-29-redirect-single-read-directed-aging-design.md`. Raw:
`redirect_results.json` (16 seeds, 4 rules). Frozen verdict fn: `redirect_verdict.classify_redirect`.

---

## 1. What this promotes (knowledge, not code)

| Contribution | Where | One line |
|---|---|---|
| **The *free-phase reference* is what aligns an EP update — not "two reads"** (the headline) | `lessons-ledger.md` (`gradient-flow-is-the-ep-license` refinement), `hypotheses.md` H4 | A single-read rule that keeps the free-phase reference aligns identically to the two-read rule (ρ→1, by construction); a directed-aging rule with a *temporal-EMA* baseline **anti-aligns** (ρ=−0.14). Replace the free-phase reference with a homeostatic baseline → the update is **mis-directed**, not merely weak. |
| **Directed aging (H4) needs to reconstruct the free-phase state** | `hypotheses.md` H4, `hardware-paths.md` Route B | The naive aged-baseline form fails (anti-aligns). The diagnosed candidate is a **fast/slow two-timescale** medium where a fast mode physically plays the free-relaxation role each step. |
| **Single-read read-noise robustness is real (H5's other half), but off-array** | `hypotheses.md` H5, `verdict-registry.md` | An off-array Manhattan single-read rule survives realistic read noise (SNR 9.49) where the two-read rule foreclosed (−6.68) — but it is half-co-located, not in-fabric. |
| **Methodological: measure gradient alignment at INIT, not convergence** | `lessons-ledger.md` (`miracle-test-idiom` refinement) | ρ(Δw, −∂L/∂w) is ill-conditioned at convergence (both → 0); measure it where the gradient is substantial. `07` caught a spurious "misalignment" from measuring on a converged net. |
| **Methodological: the negative control's positive control (harness-integrity guard)** | `lessons-ledger.md` (`network-foreclose-needs-a-positive-control` adaptation) | Re-run the known-good rule in the new harness and **hard-abort** the comparison if it fails its σ=0 gate — a vendoring bug must not masquerade as a foreclosure of the new rule. |

Plus a Phase-0b clause on the `07` `verdict-registry.md` row.

## 2. The result (what was tested, what came back)

Four flow-net updates on the Phase-0 weight-carried task + radius-Poiseuille net, each measured for σ=0
learning SNR, gradient-alignment ρ (at **init**), realistic-σ robustness SNR, and a two-axis audit, then
classified by the frozen three-way `classify_redirect` (PASS / STEPPING-STONE / FORECLOSE). 16 seeds.

| Rule | σ=0 SNR | ρ@init | realistic SNR | audit | reading |
|---|---|---|---|---|---|
| **N** two-read (control) | 9.90 | 1.00 | −6.68 | physical×physical | learns; foreclosed (= Phase 0). **Harness-integrity guard PASSED.** |
| **M** Manhattan single-read | 9.57 | 0.77 | **9.49** | cpu×physical | **read-noise-robust**, but off-array + sign-rule ρ<0.8 |
| **A** aged-baseline aging | −12.36 | **−0.14** | −9.58 | physical×physical | **anti-aligns** — temporal EMA ≠ free reference |
| **C** cached-free EP | −14.74 | 1.00 | −8.46 | physical×physical | aligns (= N by construction) but caching destabilizes learning |

**Verdict: FORECLOSE (provisional).** No rule is learns ∧ robust ∧ in-fabric.

**Honest scope (disclosed in the findings):** (a) C's init-ρ **equals N's by construction** — at init the
cached-free rule *is* a clean EP step — so the load-bearing evidence is **A's anti-alignment** against the
established fact that a free-reference EP update aligns; C is not independent confirmation. (b) C's
realistic-σ SNR is **not** a valid single-read robustness number (C never learns; it still runs a
deterministic free relaxation each step — a disclosed formulation rough edge). (c) M demonstrably learns
and is robust but the frozen `_learns` predicate consumes only `align_rho` (not `sign_match`), and a sign
rule structurally cannot ace Pearson ρ — a pre-registration limitation, recorded not patched. None rises
to misrepresenting the result; the FORECLOSE + diagnostic map are honestly scoped.

## 3. Deltas already applied on this branch (factual; revert if you disagree)
- `synthesis/lessons-ledger.md` — (a) `gradient-flow-is-the-ep-license`: a Phase-0b **refinement** (the
  free-phase reference is what aligns; temporal-EMA baselines anti-align; directed aging must reconstruct
  the free state). (b) `miracle-test-idiom`: a **refinement** (measure ρ at init, not convergence). (c)
  `network-foreclose-needs-a-positive-control`: an **adaptation** (re-run the known-good rule as a
  hard-abort harness-integrity guard).
- `synthesis/hypotheses.md` — **H4** gains the Phase-0b directed-aging result (anti-aligns → fast/slow
  two-timescale); **H5** gains the single-read-robustness-confirmed-off-array sub-bullet.
- `synthesis/verdict-registry.md` — the `07` row gains a **Phase 0b** clause (diagnostic FORECLOSE).
- `synthesis/hardware-paths.md` — Route B's `07` note gains the Phase-0b diagnosis (next build-direction =
  fast/slow two-timescale in-fabric reference).
- **No `commons/` code change.** **Full commons suite: `90 passed, 1 skipped`** — no regression (doc-only).
- (Base includes the Phase-0 deltas from `PROMOTION-07-h5-flow` — see that doc.)

## 4. Code: deferred (study-specific)
`07`'s Phase-0b harness (`redirect_rules.py` the four `*_step` rules; `align.py` the radius-chain-rule
gradient + `rule_alignment`; `redirect_verdict.py` the frozen 3-way verdict; `redirect_sweep.py` the
comparative runner + N-guard) is specialized to the flow redirect, not a commons primitive. It vendors the
commons `baselines` (adjoint/alignment certifier) — confirmed numpy-only at module level, a clean port if
ever wanted. Advertised only as **patterns** (above): the alignment-at-init measurement, the
known-good-rule hard-abort guard, the free-phase-reference probe. `# RECONCILE(00-agent)`: is "measure
alignment at init, not convergence" worth its own `pattern-catalog` entry alongside the `miracle-test-idiom`?

## 5. Suggested `BULLETIN.md` delta (NOT applied — your call)
- **Advertise the headline:** *the free-phase reference is what makes a coupled-learning update
  gradient-aligned — not "two reads".* A single-read rule that keeps the free reference aligns (ρ→1); a
  temporal/homeostatic baseline anti-aligns (ρ=−0.14). Corollary for every directed-aging sibling: a
  single-state aging rule must reconstruct the free-phase state (fast/slow two-timescale), or it points the
  wrong way.
- **Advertise the two methodological lessons** (cross-sibling): (1) measure gradient alignment ρ at **init**,
  not at convergence (ρ of two near-zero vectors is meaningless); (2) when comparing a new rule to a
  known-good one in a shared harness, make the known-good rule a **hard-abort integrity gate**.
- **Hardware:** `07`'s printed-flow redirect is **diagnosed** — single-read robustness works but only
  off-array; the in-fabric directed-aging dream (H4) needs a fast/slow two-timescale medium. Concrete next
  build-direction, not a dead end.

## 6. Verify it yourself
```bash
cd 00-shared-harness && git checkout promote/07-phase0b-redirect
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q          # 90 passed, 1 skipped (no regression; doc-only)
git diff promote/07-h5-flow..promote/07-phase0b-redirect -- synthesis/   # JUST the Phase-0b deltas
git diff master..promote/07-phase0b-redirect -- synthesis/              # Phase 0 + Phase 0b combined
git log --oneline master..promote/07-phase0b-redirect                   # both 07 promotion commits, local only
```
Cross-check against `../07-flow-network-build` @ `f1185d3`,
`docs/superpowers/findings/2026-06-29-phase0b-redirect.md` and `redirect_results.json` (per-seed arrays).
