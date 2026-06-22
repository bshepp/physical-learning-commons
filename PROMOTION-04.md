# PROMOTION-04 — handoff for the resident 00 agent

**What this is:** the promotion of `04-photonic-mzi-mesh`'s **two-axis provenance recorder** into
`commons/audit.py` as the canonical audit hook — the reconcile that `commons/audit.py`'s
`# RECONCILE(00-agent)` marker and `[[lessons-ledger#audit-is-two-axis]]` have been waiting on. Run from
the sibling (04) side and staged on the **local branch `promote/04-audit`** for you to review **before
merging to `master`**.

**This branch does NOT:** push to the remote, touch `master`, or edit `BULLETIN.md`. Advertising-down is
your step — a suggested `BULLETIN.md` delta is in §6.

**Source of truth:** `../04-photonic-mzi-mesh` @ `75d2748` (remote `bshepp/photonic-mzi-mesh`, `main`).
04's own `audit.py` is unchanged there (it keeps its strict domain-specific recorder — see §3); this
branch promotes a **generalized** version into the commons.

**Scope:** 3 files — `commons/audit.py` (rewritten), `commons/tests/test_audit.py` (extended), one dated
note appended to the `audit-is-two-axis` adaptation in `synthesis/lessons-ledger.md`. Plus this handoff.

---

## 1. What was promoted

`commons/audit.py` was upgraded from `01`'s **one-axis** `Auditor` (gradient-source only) to `04`'s
**two-axis** recorder — `(gradient/error source) × (weight-write mechanism)` — generalized so any
substrate can use it. Per the ledger, two axes is the load-bearing distinction: a physical gradient with
an *electronic* write is fast **inference**, not a co-located **learner** (04 Arm 1 and Arm 2 compute
*identical* gradient numbers yet earn different verdicts; the only difference is the write axis). A single
`physics-local`/`offline` flag cannot express that.

| Symbol | Status | Notes |
|---|---|---|
| `Audit` *(canonical, NEW)* | Tier 1 | Two-axis recorder: `record(gradient_source, write_mechanism, n)`, `breakdown()` (keyed by the pair), `total()`, `is_pure(g, w)`, `assert_provenance(g, w)`, and `is_physical(physical_values=...)` — the substrate-agnostic "physics on **both** axes" PASS gate. |
| `PHYSICAL` / `CPU` / `ELECTRONIC` | Tier 1 | Recommended canonical axis poles (not enforced unless you pass a vocab). |
| `Auditor` / `PHYSICS_LOCAL` / `OFFLINE_GRADIENT` *(legacy 01 API)* | adapter | Kept verbatim in behavior, now a **thin adapter over `Audit`** (`PHYSICS_LOCAL → (physical, physical)`, `OFFLINE_GRADIENT → (cpu, electronic)`). Keeps `01`'s Tier-1 callers and tests green and makes the one-axis→two-axis generalization explicit in code. |

`01`'s callers (`coupled_learning.py`, `mechanical_learning.py`, `baselines.py`) and their tests are
**unchanged and green** — they still import `Auditor`/`PHYSICS_LOCAL`/`OFFLINE_GRADIENT`.

---

## 2. Generalization decisions (faithful to 04, opened up for the commons)

04's recorder hardcodes `gradient_source ∈ {cpu, optical}` and `write ∈ {electronic, physical-medium}` —
those value strings are **optics-specific** and must not be imposed on resistor/spin/chemical substrates.
So the commons version:

1. **Open axis-vocabulary by default.** `Audit()` accepts any non-empty string per axis, so each substrate
   names its own poles (04: `("optical","physical-medium")`; 02: physical read + physical pulse but a
   CPU-computed error sign; etc.). Empty/non-string values still raise.
2. **Opt-in strict vocab** recovers 04's typo-protection exactly:
   `Audit(gradient_vocab={"cpu","optical"}, write_mechanism_vocab={"electronic","physical-medium"})`
   reproduces 04's strict recorder. (04 keeps using its own strict file locally; nothing to change there.)
3. **`is_physical(physical_values=...)`** generalizes the lesson's gate ("a PASS requires physics on both
   axes") beyond 04's single-pair `is_pure("optical","physical-medium")` — it lets a substrate with several
   physical sub-labels assert the gate in one call. 04's exact `is_pure`/`assert_provenance` methods are
   preserved too.
4. **Legacy `Auditor` is an adapter, not a parallel class** — so there is exactly one provenance model and
   the generalization is verified in code (`test_legacy_labels_project_onto_two_axis_grid`).

---

## 3. Open curation questions (yours to decide before/at merge)

1. **Migrate or keep the shim.** The headline reconcile: do you migrate `01`'s three callers
   (`coupled_learning`/`mechanical_learning`/`baselines`) to `Audit.record(grad, write, n)` and **retire**
   `Auditor`, or keep the one-axis adapter long-term? Kept the shim this sweep so Tier-1 stays green and the
   change is reviewable; the decision is flagged `# RECONCILE(00-agent)` at the top of `Auditor` in
   `commons/audit.py`. (If you migrate: `01`'s headline path is `(physical, physical)`; `baselines.offline_train`
   is `(cpu, electronic)`.)
2. **Open vs. strict vocab as the commons default.** I defaulted to **open** (substrate-agnostic). If you'd
   rather the commons ship a closed portfolio-wide vocab (e.g. enumerate every substrate's poles), that's a
   schema call — but open keeps `00` from owning every substrate's naming.
3. **04 keeps its own strict `audit.py`.** I did **not** repoint 04 at `commons/audit.py` (cross-repo import
   wiring is out of scope for a commons-side branch). If the portfolio wants single-sourcing, that's a
   separate 04-side task; the strict-vocab constructor above makes them behaviorally identical.
4. **`is_physical` surface.** Bless it as canonical, or prefer projects keep calling `is_pure` with their
   own pair? I added it because it directly encodes the ledger's cross-substrate gate.

---

## 4. For your radar (NOT changed here — flagging for a future sweep)

- **The BULLETIN's `04` adoption item is stale.** "Recommended adoptions / `04`: run the built-but-unused
  field-PDE backend + the β-sweep; resolve the AMBIGUOUS field-readout tasks" is **done**. As of 04 @
  `75d2748` (findings `docs/findings/2026-06-19-headroom-recovery-and-scaling.md`, cross-N {4,6,8} AWS run):
  the field-readout "foreclosure" is a **device-parameter limit that EASES with N**, not fundamental — the
  binding non-ideality is **passive decay** (`TAU_DECAY`), increasingly so as N grows; by N=8 *decay relief
  alone* (`TAU_DECAY ≳ 1e4`) recovers both field tasks; clean index-headroom relief alone never recovers.
  Every recovery run stays `(optical, physical-medium)`-pure with thresholds frozen. This wants a
  `verdict-registry` `04` refresh + an `idealized-pass-is-not-realistic-pass` adaptation note. I left those
  edits to you (this branch is themed on the audit code); happy to send a separate `promote/04-field-readout`
  findings harvest if you'd prefer it staged the same way.
- **H5 nuance for `04`.** `[[hypotheses]]` H5 predicts "`04`'s single-measurement in-situ adjoint should be
  *more* robust" to read noise. Note 04's **Arm 3** (the co-located PASS candidate) is *itself* a two-read
  contrastive rule (the medium nets `g_plus`/`g_minus` via two opposite-coupling `med.step` calls), so the
  "single-read" robustness prediction is specifically about **Arm 2** (in-situ adjoint). 04 has **not** swept
  read noise in the training relaxations, so H5's 04 predictions remain **open** (04's existing `NOISE_STD`
  is write-side index noise, not read noise). Don't mark them confirmed.

---

## 5. Numeric / behavioral integrity

- Full commons suite on this branch: **80 passed, 1 skipped** (`test_harness` stub, pre-existing). No
  regressions in `test_coupled_learning` / `test_mechanical_learning` / `test_baselines` (the `Auditor`
  consumers).
- The legacy adapter preserves exact prior behavior: `breakdown()` returns one-axis labels;
  `assert_all_physics_local()` still no-raises on an empty recorder and raises listing the offending
  one-axis labels.
- New two-axis tests cover: two-axis counting, `is_pure` (incl. empty→not-pure), `assert_provenance`
  (incl. empty→raise), `is_physical` on default and substrate-specific poles, open-vocab accept/reject,
  closed-vocab (the 04-strict reconstruction), and that the legacy labels genuinely project onto the grid.

## 6. Suggested `BULLETIN.md` delta (NOT applied — your call)

- Under **Available now / Code commons:** `commons/audit.py` is **upgraded to `04`'s two-axis recorder**
  (Tier 1 canonical) — `Audit(gradient_source × write_mechanism)` with open vocab + `is_physical` (both-axes
  PASS gate); `01`'s one-axis `Auditor` is now a thin adapter over it (Tier-1 callers green). The Tier-2
  `audit` reconcile in the `01` promotion is **resolved**.
- Under **Recommended adoptions / Everyone:** *(refresh the existing two-axis line)* — the canonical
  two-axis recorder now lives in `commons/audit.py`; port it from there. Migrating `01`'s callers to the
  two-axis API (vs. keeping the adapter) is the one remaining `RECONCILE(00-agent)`.
- Under **Recommended adoptions / `04`:** *(replace the stale "resolve the AMBIGUOUS field-readout tasks"
  item)* — field-readout resolved: the AMBIGUOUS is a device-parameter limit that eases with N (binder =
  passive decay; decay-relief-alone recovers both field tasks by N=8). See §4 — a `verdict-registry` refresh
  is pending your curation.

## 7. Verify it yourself

```bash
cd 00-shared-harness && git checkout promote/04-audit
python -m pytest -q                                  # 80 passed, 1 skipped (test_harness stub)
git diff master --stat                               # 4 files: PROMOTION-04.md, commons/audit.py, commons/tests/test_audit.py, synthesis/lessons-ledger.md
grep -n "RECONCILE(00-agent)" commons/audit.py       # the one remaining reconcile (migrate vs keep shim)
git log --oneline master..promote/04-audit           # this branch's commit(s) (local only)
git branch -vv                                        # confirm no upstream (not pushed)
```
