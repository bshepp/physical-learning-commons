# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project is

This is `00`, the **meta-project / commons** of the `physical-learning-substrates`
portfolio — *not* a code-only harness. It records, adapts, and synergizes the
lessons of siblings `01`–`09` and the seed line (`co-located-ionic-computing`, formerly
`self-assembly`). Read
`README.md`, `SEED.md`, and `docs/superpowers/specs/2026-06-18-meta-project-design.md`
for the full charter; `BULLETIN.md` is the digest siblings read at session start.

The portfolio's throughline question, asked of every result: **who computes the
update?** — the substrate's own physics, or a CPU? An offline optimizer finding
good weights is *representability*, not *learning*.

## Layout — three pillars

- `commons/` — **code commons**: the substrate-agnostic harness (solver,
  coupled-learning rule, audit hook, etc.). Consumed by **port, not import**
  (each sibling is a separate repo; it copies + adapts a module with attribution).
- `synthesis/` — **knowledge commons**: hand-curated markdown (lessons ledger,
  verdict registry, pattern catalog, glossary, hypotheses, hardware paths). No tests.
- `harvest/` — **tooling**: `harvest.py` scans co-located siblings for promotion
  candidates. The only genuinely new code here.

## The two hard rules (most likely to be violated)

1. **Do not implement `commons/` modules ahead of the siblings.** They are
   deliberate interface **stubs** that `raise NotImplementedError`, and their
   tests are skipped at module level. The canonical implementation arrives *from a
   sibling* via **promotion** during a sweep — generalize the sibling's working
   code into the stub, then un-skip its test and fill the provenance/"Ported by"
   table in `commons/README.md`. See that file for the per-module candidate sources.

2. **The commons↔sibling write boundary.** `00` does not edit a sibling's code or
   findings — **advertising-down is a pull model**: you update `BULLETIN.md` and the
   sibling's own agent ports it. *The one authorized `00`→sibling write* is the
   per-sibling `CLAUDE.md` "commons" pointer. In the **up** direction a sibling
   contributes via the **promotion-branch handoff**: it stages `promote/<NN>-<topic>`
   + a root `PROMOTION-<NN>.md` *in this repo* (local, unpushed, never touching
   `master`/`BULLETIN.md`) and you review → merge (`--no-ff`) → advertise → delete the
   branch. See the synergy loop. (Siblings are separate repos co-located on disk at
   `../01-*`…`../09-*` and `../co-located-ionic-computing` — the seed, formerly
   `../../self-assembly`; older docs still use that name.)

## The synergy loop (human-triggered sweep)

The core workflow of this repo. Run at sibling milestones, not continuously:

1. **Harvest (up)** — two paths. (a) `python harvest/harvest.py` surfaces candidate
   docs/modules (it makes no judgment); or (b) a sibling stages a **promotion-branch
   handoff** — `promote/<NN>-<topic>` + `PROMOTION-<NN>.md` in this repo (local,
   unpushed; it generalizes code into the `commons/` stubs with provenance and/or adds
   lessons to `synthesis/`, flagging provisional spots `# RECONCILE(00-agent): …`).
   For (b) you **review** the branch (verify keystones/claims against the sibling's
   source), fold in curation, **merge `--no-ff`**, push, advertise (step 3), and
   **delete the branch**. This is how every promotion has landed so far: `01`
   (coupled-learning + elastic harness), `02` (Stage 3–5 findings), `04` (two-axis
   `audit.py` + field-readout resolution), `03` (noise-arc resolution), `self-assembly`
   (Stage-2b network learnability + positive-control lesson), `05` (the energy-based
   chemical substrate `commons/energy.py` — the first gradient-flow substrate), and `07`
   (Phase 0 / 0b), and `01` again (Experiment C, staged 2026-12-26, merged 2026-12-30). The **2026-12-24 sweep is the exception**: no branch was staged, so it
   ran path (a) end to end — the `00` agent read `01`, `06`, `08` and `09` at their current
   commits, curated from source, and promoted one narrow code fix (`01`'s elastic
   solver seam) with its tests. When harvesting directly, promote **corrections** to
   canonical code, and leave new features for the sibling's own handoff.
2. **Curate** — human + agent decide what is a real lesson (→ `synthesis/`) or a
   reusable asset (→ generalize into `commons/` with provenance).
3. **Advertise (down)** — regenerate `BULLETIN.md` (what's newly available + who
   should adopt what).
4. **Adopt** — each sibling reads the bulletin and ports/applies on its side.

## Commands

```bash
pip install -r requirements.txt           # numpy, scipy, pytest
python -m pytest -q                        # 102 passed, 1 skipped (only `harness` still skips — the last stub)
python -m pytest harvest/tests/test_harvest.py::test_name   # single test
python harvest/harvest.py                  # run a sweep's harvest step → table + harvest_results.json
```

`conftest.py` puts `commons/` and `harvest/` on `sys.path` so their flat modules
(`solver.py`, `harvest.py`, …) import directly in tests.

## Conventions

- **House code pattern:** small focused modules; functions return numbers; a
  runnable module's `main()` prints a table + dumps JSON; one pytest module per
  source module; frequent commits; commit/push only when the user asks.
- **Method discipline** (portfolio-wide, in `../README.md`): compute first
  (no hardware until the sim earns it); **foreclosure is a valid outcome** — a
  clean "no" is a result, don't force a PASS; keep *Observed* separate from
  *Interpretation* in findings docs; verdicts are pre-registered (`PASS` /
  `BOUNDARY` / `FORECLOSE`) and tracked in `synthesis/verdict-registry.md`.
