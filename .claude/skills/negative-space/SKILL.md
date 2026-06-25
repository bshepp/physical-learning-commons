---
name: negative-space
description: Use when asked for a negative-space / delimitation / boundary audit of the portfolio — an inventory of what is deliberately NOT being done, scoped out, or untested — or when refreshing synthesis/negative-space-register.md during a sweep. Keywords: negative space, delimitation, non-goals, out of scope, untested, foreclosure, what we are not doing, boundary audit.
---

# Negative-Space Audit

## Overview

Map the portfolio's **delimitations** — what it deliberately does NOT do, did
NOT include, or has NOT tested — and write the result to
`synthesis/negative-space-register.md`.

**Core principle:** a foreclosure is an *answer*, not a gap. The whole value of
this audit is keeping three kinds of negative space apart:

- **CLOSED** — a frozen verdict came back negative and we accepted it (constraint:
  *foreclosure is a valid end*). Done, not a to-do.
- **DEFERRED** — gated behind a constraint, a sibling hand-off, or an undesigned
  phase. Will happen later, by someone, or never (a clean FORECLOSE at the gate is fine).
- **OPEN** — genuinely untested science. The actionable tail.

Blurring CLOSED into OPEN ("we proved this can't work" → "we haven't gotten to
this") is the single most expensive error this audit prevents.

## When to use

- The user asks "what are we not doing / not testing / leaving out, and why?"
- Refreshing the register at a sweep milestone (after new sibling findings land).
- Before a planning decision, to see what's genuinely open vs. deliberately closed.

## Output contract (what the register MUST contain)

Rewrite `synthesis/negative-space-register.md` with these sections, in order:

1. **Header** — the CLOSED / DEFERRED / OPEN definitions + the Observed-vs-Interpretation discipline note.
2. **The governing constraints** — the table of portfolio constraints that *forbid or defer* work (compute-first; foreclosure-is-valid; who-computes-the-update; verdicts-frozen-before-runs; the two commons hard rules; the decomposition rule). Every later item traces to one.
3. **Commons/`00` negative space** — stubs, unfolded promotions, open RECONCILEs.
4. **CLOSED** — the accepted foreclosures table (index into `[[verdict-registry]]`).
5. **DEFERRED** — per-project scope-outs.
6. **OPEN** — the untested tail (the H5 arms, open hypotheses, unrun hardware gates), with the lead interpretation: *the biggest not-done is "no hardware at all," by design.*
7. **Footer** — compile date + the cross-link discipline (update `[[verdict-registry]]`/`[[hypotheses]]` first, then reflect here).

**Optional §6b — methodological anti-patterns** (process negative-space): include
*only if the user asks for "how we work" as well as "what we explore."* These are
procedures the portfolio decided NOT to do anymore because they manufactured false
results (e.g. recording a FORECLOSE off a budget-unsaturated ceiling; trusting a
network-level FORECLOSE without a positive control). They already live in
`[[lessons-ledger]]` — **cross-link, don't duplicate**; a one-line index of the
guardrails is enough. Default: omit, since the register's spine is the science.

Keep **Observed** (the verdict/scope/decision + file:line provenance) separate
from **Interpretation** (what it implies). Cross-link with `[[doc#anchor]]`.

## Procedure

1. **Read prior state** (don't start blind): the current
   `synthesis/negative-space-register.md`, `verdict-registry.md`, and `hypotheses.md`.
2. **Fan out three READ-ONLY readers** (Explore agents, in one message so they run
   concurrently), scoped by tier so coverage doesn't overlap:
   - **Reader A — commons/`00`:** `synthesis/*`, `commons/` (which modules are
     `NotImplementedError` stubs?), `CLAUDE.md`/`README.md`/`SEED.md`/`BULLETIN.md`,
     `harvest/`.
   - **Reader B — sim siblings:** `../01-*` … `../05-*` (SEED, README, CLAUDE, specs, findings).
   - **Reader C — hardware tier + parent:** `../06-*`, `../07-*`, `../08-*`,
     `../../self-assembly` (verdict.py frozen thresholds + which `classify_*` raise
     `NotImplementedError`; findings).

   Give each reader the **same three questions** + the provenance/discipline rules
   (template below).
3. **Synthesize:** dedup, classify each item CLOSED / DEFERRED / OPEN, and **trace
   every item to a governing constraint or a frozen verdict.** If it traces to
   nothing, it's probably a real gap worth flagging — or you invented it; re-check.
   **Tie-break:** if a result is foreclosed *for one substrate* but that capability
   is still being pursued *elsewhere*, classify it **CLOSED** (it's an answer for
   that substrate) with a note pointing to where the live attempt continues — don't
   downgrade it to DEFERRED just because the broader question is open.
4. **Write** the register per the output contract. If a CLOSED item has reopened or
   an OPEN arm was run, **update `verdict-registry.md`/`hypotheses.md` first**, then
   reflect it here. Add/keep the one-line entry in `synthesis/README.md`'s index.
5. **Do not commit** unless the user asks (house rule). Report the path + a 2–3 line
   summary of what moved since last time.

## Reader prompt template

> *"Read-only audit of [SCOPE]. For each project, answer three questions with
> file:line provenance: (1) what is deliberately NOT being done because of a
> constraint or a frozen verdict; (2) what was scoped OUT (non-goals, merges,
> deferrals, sibling hand-offs, undesigned phases); (3) what is NOT tested
> (untested hypotheses, confounded results, unrun gates). The standing constraints
> are: compute-first; foreclosure-is-valid; who-computes-the-update (host-gradient
> = inference, not learning); verdicts frozen before runs. Keep Observed separate
> from Interpretation. Quote exact verdict/scope wording. Do NOT edit anything.
> Return structured markdown organized by project under the three headings."*

## Boundaries

- Readers are **read-only**; the only file this skill writes is the register (+ the
  README index line). Honor the commons↔sibling write boundary — never edit a
  sibling's files.
- This is curation, not discovery: it records the boundary, it doesn't run the
  experiments that would move it.

## Common mistakes

| Mistake | Fix |
|---|---|
| Listing a foreclosure as a "gap"/to-do | It's CLOSED — an answer. Put it in §4, not §6. |
| An item that traces to no constraint or verdict | Either a real gap (flag it) or invented (cut it). |
| Dumping the three readers' raw output | Synthesize + dedup; lead with the constraints. |
| Merging Observed and Interpretation | Keep them in separate clauses/sections. |
| Committing the refreshed doc unprompted | House rule: commit only when asked. |
| Editing a sibling repo to "fix" something noticed | Write boundary — advertise down via `BULLETIN.md`, don't edit. |
