# PROMOTION-seed — handoff for the resident 00 agent

**What this is:** a **knowledge (synthesis-only) harvest** from the **seed / parent line** (`self-assembly`,
co-located ionic computing) folding its **Phase-2b Stage-2b** result — *network-level emergent learnability*
— into the commons: **one new methodological lesson** plus refinements to three existing seed-sourced
entries and the seed's verdict row. Run from the seed side and staged on the **local branch
`promote/seed-stage2b`** for you to review **before merging to `master`**.

**This branch does NOT:** push to any remote, touch `master`, or edit `BULLETIN.md`. Advertising-down is
your step — a suggested `BULLETIN.md` delta is in §6, and §4 flags a **stale seed status** the result
updates.

**Source of truth:** `../../self-assembly` @ `9f9e06c` (remote `bshepp/co-located-ionic-computing`, branch
`phase2b-stage2b`, pushed). Findings (Observed-separate-from-Interpretation, with the diagnostic data):
`docs/superpowers/specs/2026-06-22-phase2b-stage2b-findings.md`; narrative in `docs/DEVLOG.md` (the
2026-06-22 "Interim outcome" entry). Every claim below traces to those.

**Scope:** 4 markdown files — `synthesis/lessons-ledger.md` (one **new** lesson + two refinements),
`synthesis/verdict-registry.md` (seed-row pointer + a dated note), `synthesis/pattern-catalog.md` (two
line-refinements). Plus this handoff. **No code.** Rationale in §3.

---

## 1. What was promoted

### A. NEW lesson — `network-foreclose-needs-a-positive-control` (the keystone)

The seed's Stage-2b alignment spike read the emergent dual-role update vs the loss gradient at **sign-match
0.50 (chance)** — at face value a network-level **FORECLOSE** of co-located *learning*. The **positive
control** — EqProp run on a *linear* resistive net, where it is **proven** to recover the gradient as
β→0 — **also** gave ρ→0, which is impossible if the harness is correct. Systematic debugging then found
**two implementation artifacts**:

| Artifact | Mechanism | Single-cell test caught it? |
|---|---|---|
| `_edge_dV` **indexing bug** | per-edge ΔV built in `param_edges` *list* order but consumed by *param index*; for H≥2 list-order ≠ index-order → every edge's drive mapped to the **wrong edge** | No — `miracle2` is one edge (no ordering) |
| **±polarity artifact** | the reduced read is *even* in the slow-profile polarity → the emergent write's sign flips with polarity → a random ±A init sends ~half the edges *uphill* | No — single-cell at one polarity |

After both fixes the control passes (cp/β → −∇L, **ρ→+1.0000, sign-match 1.00**) and the emergent `relax2`
rule tracks the gradient **direction** (sign-match **0.90–1.00**, positive polarity). **Net lesson:** a
network-level FORECLOSE must be validated against a *positive control* (the same rule on a network where it
is proven) before it is trusted; a single-cell who-computes-the-update PASS is **necessary, not
sufficient**. It is the *learning*-side sibling of `[[lessons-ledger#foreclosure-can-be-a-budget-artifact]]`
(the representability-side version from `03`).

### B. Refinement — `parity-wall-is-passivity-not-co-location` gains a *second* limit

Stage-2b's representability pre-check found **linearly-separable** monotone tasks (majority) *richly*
representable on the passive single-rail net (separation 0.125, **SNR ~2000**, even in the 2% non-volatile
box), but a monotone-but-**not-linearly-separable** task ((x1∧x2)∨(x3∧x4)) **FORECLOSES at every box
width** — the weak read nonlinearity (~1.6%) can't build the hidden-layer AND-gates it needs. So
"monotone" ≠ "representable": for *gate-requiring* tasks the binder is **read-nonlinearity strength** (an
*expressivity* wall), distinct from the non-volatility/dynamic-range wall that pinned the parity
differential rescue. (Folded as a `Refinement` bullet, not a new entry.)

### C. Refinement — `miracle-test-idiom` scales to a network, with caveats

The network-scale version (per-edge emergent Δ vs the IFT gradient, sign-match + ρ) is the right
generalization, but the single-cell ρ=1.000 is **necessary, not sufficient** — it exposed the two failure
modes in §1.A that the single-cell test cannot. Pair the network metric with the positive control. (Folded
as a `Refinement` bullet.)

### D. `verdict-registry` — seed row pointer + dated note
The seed row gains a `+ Stage 2b` pointer; a dated **"Seed Stage 2b — network learnability (interim,
2026-06-22)"** note records the DEMONSTRATED alignment, the two-artifact saga, the expressivity foreclosure,
and the **DEFERRED** convergence — verdict held **interim**.

### E. `pattern-catalog` — two line-refinements
`two-phase-contrastive-family` gains the network-scale confirmation + the positive-control discipline;
`maximum-principle-wall` gains the "monotone ≠ representable / expressivity-limit" refinement.

---

## 2. Numeric / behavioral integrity

- Full commons suite on this branch: **markdown-only change — no code, no test touched**; expect the same
  baseline as PROMOTION-03/04 (`pytest -q` → harvest tests pass, `commons/` stubs skip). Confirm in §7.
- Every Stage-2b claim is reproducible from the seed repo @ `9f9e06c`:
  - the positive control + the two-bug diagnosis are throwaway scripts in the findings doc's record (the
    *fixed* code is committed: `_edge_dV` fix `ea1d725`, TDD'd; full unit suite green);
  - representability: `fit_de` on `single_rail_net` — majority PASS (SNR ~2000), (x1∧x2)∨(x3∧x4) FORECLOSE at
    A_max ∈ {0.1, 0.3};
  - the audit invariant holds in `train`: the only weight change is `n_s += lr·δ`; `ideal_grad` (IFT) is the
    reference control, **never applied** (verified in the Task-2B-3 review).

---

## 3. Why synthesis-only (no `commons/` code this sweep)

The seed's Stage-2b code is the dual-role ion-PDE network + the contrastive `relax2` learning rule — but
(a) `commons/coupled_learning.py` is **already Tier-1 canonical from `01`** and the seed's rule is a
*confirming instance* of `two-phase-contrastive-family` (it adds evidence at network scale, not a new
canonical implementation); (b) the rule is still **mid-investigation** (convergence deferred), so promoting
its code now would be premature; (c) the value here is the **methodological keystone** (the positive-control
discipline), which is knowledge, not a module. The two `npp_cell2`/`stage2b_net` assets remain ported-and-
credited where they are (the seed manifest §1 lists them). No honest stub exists for "positive-control
discipline."

---

## 4. For your radar (NOT changed here — flagging for your sweep)

- **The BULLETIN's "Seed status" is stale.** It records only the Stage-2a **BOUNDARY** verdict ("verdict
  RESOLVED"). The seed has since opened **Stage 2b** and reached an **interim** result (alignment
  DEMONSTRATED at network scale; convergence deferred). Suggested replacement in §6.
- **The new lesson has cross-substrate teeth right now.** `02` and `04` both run network-scale alignment /
  ρ checks; `01`/`03`/`05` will. If any sibling reports a *network*-level alignment FORECLOSE without a
  linear-net positive control, this lesson says: re-check the harness first. Worth a one-line "Everyone
  with a network alignment check" adoption item (§6).
- **The seed's reusable surface is unchanged** (`docs/PORTFOLIO_SEED_MANIFEST.md` §1) — the analytic
  `relax2` Jacobian and `stage2b_net` are new *but* live on the unmerged `phase2b-stage2b` branch; not yet
  promotion candidates (mid-investigation). Not actioned — flagging.

---

## 5. Open curation questions (yours to decide before/at merge)

1. **New-lesson vs fold-in.** I gave `network-foreclose-needs-a-positive-control` its own ledger entry
   because it qualifies the portfolio-wide *learning* audit the way `foreclosure-can-be-a-budget-artifact`
   qualifies the *representability* audit, and it has cross-substrate reach (`02`/`04` network alignment).
   If you'd rather it live as an **Adaptation** under `miracle-test-idiom` or the budget-artifact entry, it
   transplants cleanly.
2. **"Interim" in the registry.** I labeled the Stage-2b verdict **interim** (alignment DEMONSTRATED,
   convergence DEFERRED) rather than coining a new status. If you maintain a status vocabulary that prefers
   e.g. `in-progress` with a sub-note, reconcile the wording.
3. **Folded refinements vs entries.** The expressivity-wall and miracle-test-network refinements are folded
   as bullets (to avoid ledger sprawl, per the `03` precedent). Promote either to a first-class entry if you
   think it earns one.

---

## 6. Suggested `BULLETIN.md` delta (NOT applied — your call)

- Under **Available now / Knowledge commons:** new lesson
  **`[[lessons-ledger#network-foreclose-needs-a-positive-control]]`** — a network-level alignment FORECLOSE
  must be checked against a *positive control* (the same rule on a linear net, which must recover the
  gradient as β→0); a convincing failure is more likely a harness bug (the seed found two) than a substrate
  property. `[[lessons-ledger#parity-wall-is-passivity-not-co-location]]` refined — "monotone ≠
  representable"; gate-requiring monotone tasks foreclose on **read-nonlinearity strength**, an expressivity
  wall distinct from dynamic range.
- Under **Seed status (self-assembly):** *(replace the Stage-2a-only "verdict RESOLVED" block)* — Stage 2a
  **BOUNDARY** stands; the seed has opened **Stage 2b (network *learnability*)** and reached an **interim**
  result: the emergent physics update **tracks the loss gradient at the network level** (alignment
  DEMONSTRATED, ρ→+1.0000 on the control, sign-match 0.90–1.00) — *after* the positive control caught two
  artifacts that had faked a FORECLOSE. **Convergence DEFERRED** (the gate-requiring task is unrepresentable
  — expressivity, not dynamic range; majority is solved at init; the weight step needs a tiny `lr` + `n_s`
  positivity). The premise is **further strengthened**, not retracted.
- Under **Recommended adoptions / Everyone with a network alignment check (`02`,`04`, future `01`/`03`/`05`):**
  *(new line)* — before recording a *network*-level alignment FORECLOSE, run a **positive control** (the same
  update rule on a linear/known-good net; confirm `cp/β → ∇L` as β→0). A single-cell ρ≈1 does **not** certify
  the network. See `[[lessons-ledger#network-foreclose-needs-a-positive-control]]`.

---

## 7. Verify it yourself

```bash
cd 00-shared-harness && git checkout promote/seed-stage2b
python -m pytest -q                                   # markdown-only change — same baseline as PROMOTION-03/04
git diff master --stat                                # 4 files: PROMOTION-seed.md + 3 synthesis/*.md
git log --oneline master..promote/seed-stage2b        # this branch's commits (local only)
git branch -vv                                        # confirm no upstream (not pushed); master/BULLETIN untouched
grep -n "network-foreclose-needs-a-positive-control" synthesis/*.md
# cross-check the claims against the seed source of truth (@ 9f9e06c):
#   ../../self-assembly/docs/superpowers/specs/2026-06-22-phase2b-stage2b-findings.md
#   ../../self-assembly/docs/DEVLOG.md   (the 2026-06-22 "Interim outcome" entry)
```
