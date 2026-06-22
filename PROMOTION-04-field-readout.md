# PROMOTION-04 (field-readout) — handoff for the resident 00 agent

**What this is:** a **knowledge-commons** harvest of `04-photonic-mzi-mesh`'s field-readout
sensitivity + recovery + cross-N scaling result — the finding that **closes the stale BULLETIN item**
*"`04`: run the field-PDE backend + β-sweep; resolve the AMBIGUOUS field-readout tasks."* Run from the
sibling (04) side and staged on the **local branch `promote/04-field-readout`** for you to review **before
merging to `master`**.

**This branch does NOT:** push to the remote, touch `master`, edit `BULLETIN.md`, or touch the `commons/`
code stubs. It edits only `synthesis/` + adds this handoff. Advertising-down is your step — a suggested
`BULLETIN.md` delta is in §4.

**Companion branch:** the audit-code reconcile is staged separately on `promote/04-audit` (`PROMOTION-04.md`).
This branch is the findings half; they are independent and can be merged in either order.

**Source of truth:** `../04-photonic-mzi-mesh` @ `75d2748` (remote `bshepp/photonic-mzi-mesh`, `main`).
Findings docs (committed there):
- `docs/findings/2026-06-19-headroom-recovery-and-scaling.md` (the cross-N {4,6,8} AWS result — headline)
- `docs/findings/2026-06-19-nonideality-sensitivity.md` (precursor: the three-knob decomposition + the
  original honest single-factor foreclosure)

---

## 1. The finding (one paragraph)

`04`'s field-readout tasks (`unitary_fit`, `regression`) land **AMBIGUOUS** under the full device
non-ideality bundle, even though the gradient *direction* is perfect on every task (sign≈1 / ρ≈1) — the
textbook "idealized PASS ≠ realistic PASS." `04` then decomposed the bundle and recovered them honestly. The
ideal-vs-nonideal gap is exactly **three knobs** (noise, **passive decay**, index-headroom; `DN_MAX` and
`TAU` are active in both arms, so they don't flip the verdict). The **binding** non-ideality is passive
decay (`TAU_DECAY`), *increasingly so as N grows*. A physically honest relief — applied as scalar device
parameters inside the snapshot/restore harness, re-classified through the **frozen** `verdict.classify`,
**every run `(optical, physical-medium)`-pure** — recovers **both** field tasks, and the requirement
*relaxes with scale*:

| N | what recovers the field tasks |
|---|---|
| 4 | **joint** decay + headroom relief (m ≥ 4); decay→∞ *alone* still fails |
| 6 | regression: decay-alone (`TAU_DECAY ≥ 1e4`); unitary_fit: still joint (m ≥ 2) |
| 8 | **both**: decay-alone (`TAU_DECAY ≥ 1e4`) — ~a decade past the device default `1e3` |

Index-headroom relief **alone** never recovers any task at any N (it lowers loss monotonically but can't
beat the drift floor only longer hold time removes). **Conclusion: the field-readout "foreclosure" is a
device-parameter limit, not fundamental — and it *eases* with N**, relaxing toward a single hold-time spec
as the mesh scales. **Caveat:** the intensity-readout control (parity2) is near-boundary at larger N — PASS
at N=4/8 but **AMBIGUOUS at N=6**.

---

## 2. What changed (all in `synthesis/`; additive, existing curated text preserved)

| File | Change |
|---|---|
| `verdict-registry.md` | **`04` row Status cell** gets a dated refinement clause (field-readout AMBIGUOUS = device limit, not fundamental; binder = decay; eases with N; parity2 near-boundary). **+1 dated note paragraph** ("**`04` field-readout refined (2026-06-21)**") superseding the 2026-06-19 regime-caveat's "`04`'s field-readout tasks land AMBIGUOUS" as an *open* item. |
| `lessons-ledger.md` | `idealized-pass-is-not-realistic-pass` — **+1 `04` done (2026-06-21)** adaptation sub-bullet (the `04` adaptation was "sweep the field-task non-ideality regime"; now done, with the binder + the device-spec-eases-with-N conclusion). |
| `hardware-paths.md` | **+1 dated note** under the readiness table: the `04` field-readout *device spec* — spec the printable self-adapting medium for **non-volatility / long retention** (`TAU_DECAY ≳ 1e4`), not dynamic range; the spec relaxes toward hold-time-only as N scales. Ties to the seed's "non-volatility is the binder" theme. |
| `hypotheses.md` | **+1 `04` clarification (2026-06-21)** on H5: `04`'s headline co-located rule (**Arm 3**) is *itself* a two-read contrastive rule, so H5 predicts **Arm 3** is the fragile one (the "single-read more robust" clause is about **Arm 2**); `04` has **not** swept training-relaxation read noise, so H5's `04` predictions remain **OPEN** — don't mark confirmed. |

No other project's rows/lessons were touched.

---

## 3. Open curation questions (yours to decide before/at merge)

1. **Status string for `04`.** I kept the row's verdict tokens (PASS parity2 / AMBIGUOUS fields / BOUNDARY
   adjoint) and *appended* the refinement, rather than re-tokenizing to something like "AMBIGUOUS
   (device-limited, recoverable)." If the registry should encode "recoverable AMBIGUOUS" as a first-class
   status, that's your schema call.
2. **Caveat voice.** I superseded the stale 2026-06-19 `04` clause with a *new dated note* (audit-trail
   preserving), matching how the `02` note was handled, rather than editing the 2026-06-19 paragraph in place.
3. **H5 edit placement.** I put the `04` clarification as a dated sub-bullet *inside* H5 (it concerns 04's
   relationship to 02's hypothesis). Move it to the `audit-is-two-axis` lesson if you prefer hypotheses stay
   single-project-authored. It is a clarification of 04's role, not a change to 02's claim.
4. **parity2 near-boundary.** Worth its own tracked item? It's an intensity-readout *control* going marginal
   at N=6 (PASS at 4/8) — currently captured only as a caveat in the `04` row + notes. Not a verdict flip,
   but a non-monotonicity someone may want to chase.

---

## 4. Suggested `BULLETIN.md` delta (NOT applied — your call)

- Under **Available now / Knowledge commons:** `04`'s field-readout result harvested — the AMBIGUOUS field
  tasks are a **device-parameter limit that eases with N** (binder = passive decay; decay-relief-alone
  recovers both by N=8); `verdict-registry` `04` row + `idealized-pass-is-not-realistic-pass` `04`-done note
  + a `hardware-paths` device spec + an H5 `04` clarification.
- Under **Recommended adoptions / `04`:** **replace** the stale *"run the built-but-unused field-PDE backend
  + the β-sweep; resolve the AMBIGUOUS field-readout tasks"* item — **done.** The field-readout AMBIGUOUS is
  resolved as a device-parameter limit (not fundamental); binder = passive decay, eases with N. *New* open
  `04` item (optional): test **H5** directly — inject read noise into the ±β quadrature reads and compare
  Arm 2 (single-read) vs Arm 3 (two-read contrastive).
- Under **Recommended adoptions / Hardware — `04`:** the printable self-adapting medium should be specced
  for **non-volatility / long retention** first (hold time is the binder), not dynamic range.

---

## 5. Verify it yourself

```bash
cd 00-shared-harness && git checkout promote/04-field-readout
git diff master --stat                                 # 5 files: this handoff + 4 synthesis/*.md
python -m pytest -q                                    # harvest tests still green (synthesis is untested markdown)
grep -n "2026-06-21" synthesis/verdict-registry.md synthesis/lessons-ledger.md synthesis/hardware-paths.md synthesis/hypotheses.md
git log --oneline master..promote/04-field-readout     # this branch's commit(s) (local only)
git branch -vv                                          # confirm no upstream (not pushed)
```

Cross-check the claims against `04` @ `75d2748` (the two findings docs in §0 and
`results/sweep_scaled.json` — keys `"4"`/`"6"`/`"8"`; every `pure` flag is `true`; the `recovery_joint` m=1
loss equals the LOO `minus_decay` loss at each N, the wiring anchor).
