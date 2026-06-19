# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project is

This is `00`, the **meta-project / commons** of the `physical-learning-substrates`
portfolio — *not* a code-only harness. It records, adapts, and synergizes the
lessons of siblings `01`–`05` and the `self-assembly` parent line. Read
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

2. **`00` reads siblings but cannot write to them.** They are separate repos
   co-located on disk at `../01-*`…`../05-*` and `../../self-assembly`. Advertising
   is a **pull model**: you update `BULLETIN.md`; the sibling's own agent ports it.

## The synergy loop (human-triggered sweep)

The core workflow of this repo. Run at sibling milestones, not continuously:

1. **Harvest (up)** — `python harvest/harvest.py` surfaces candidate docs/modules.
   It makes no judgment.
2. **Curate** — human + agent decide what is a real lesson (→ `synthesis/`) or a
   reusable asset (→ generalize into `commons/` with provenance).
3. **Advertise (down)** — regenerate `BULLETIN.md` (what's newly available + who
   should adopt what).
4. **Adopt** — each sibling reads the bulletin and ports/applies on its side.

## Commands

```bash
pip install -r requirements.txt           # numpy, scipy, pytest
python -m pytest -q                        # harvest tests pass; commons tests skip (by design)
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
