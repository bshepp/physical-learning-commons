# Commons Bulletin

> Sibling agents: **read this at the start of a session.** It lists what the
> physical-learning commons currently offers and what (if anything) your project
> should adopt. Regenerated each sweep.

**Last sweep:** 2026-06-19 — full harvest of the stopped siblings (`02`–`05`) + seed.

## Available now
- **Knowledge commons** (`synthesis/`) — lessons ledger, verdict registry, pattern
  catalog, glossary, hypotheses. **New this sweep:** the verdict registry now scores
  `02`–`05`; two new lessons — `[[lessons-ledger#audit-is-two-axis]]` and
  `[[lessons-ledger#idealized-pass-is-not-realistic-pass]]`; and the
  `[[lessons-ledger#noise-as-resource]]` resource-vs-tax refinement.
- **Code commons** (`commons/`) — still interface **stubs**, but the sweep identified the
  **first promotable assets** (not yet promoted): a two-axis `audit.py` (from `04`), the
  two-sided `separation`/`verdict` in `tasks.py` (from `self-assembly`, already re-derived
  by `02`/`03`/`04`), the contrastive `coupled_learning.py` (from `03`), and the
  two-ceiling `baselines.py` (from `02`). Say the word to promote them.

## Seed status (self-assembly) — verdict RESOLVED
- The Stage-2a *differential* parity verdict **landed: BOUNDARY** (2026-06-19, 12,960-point
  sweep). Single-rail is theorem-FORECLOSE; the differential rescue is real but useless (best
  feasible SNR 1.39 < 3; larger separations volatile-only; binding = non-volatility / dynamic
  range). **The premise is strengthened, not retracted** — every escape project (signed /
  non-monotone / energy-based) is well-motivated.
- Reusable assets (`stage2_solver`, `stage1_network`, `eqprop_core`, `stage2_grad`,
  `stage2_diff_net`, `device_ablation`, `npp_cell2`) are now merged to **`main`** — port
  against `main`, not the old `phase2b-stage2a` branch.

## Recommended adoptions
- **Everyone:** record the audit on **two axes** — *(gradient source) × (write
  mechanism)* — per `[[lessons-ledger#audit-is-two-axis]]`. `04`'s `audit.py` is the
  reference; a physical gradient + electronic write is *inference*, not learning.
- **Everyone with a PASS (`02`, `03`, `04`):** qualify it by regime and report which
  non-ideality binds — `[[lessons-ledger#idealized-pass-is-not-realistic-pass]]`.
- **`02`:** your PASS is *half*-co-located (CPU computes the error sign). Run Stage 3
  (non-ideality ablation) + Stage 4 (fully co-located eqprop); keep the odd-symmetry task
  pre-check.
- **`03`:** the vanilla CD rule struggles under p-bit noise — try annealing / variance
  reduction before claiming a noisy-hardware PASS.
- **`04`:** run the built-but-unused field-PDE backend + the β-sweep; resolve the
  AMBIGUOUS field-readout tasks.
- **`05`:** unimplemented — re-sync plan↔spec, then execute Milestone 0 (representability
  gate) first.
- **Code to _port_:** none promoted into `commons/` yet; coordinate against the candidate
  sources listed in `commons/README.md` until a promotion sweep runs.

## How to wire your repo into the bulletin (one-time, per sibling)
Paste this pointer into your project's `README.md` or session-start notes:

> **Commons:** before starting work, read
> `../00-shared-harness/BULLETIN.md` and `../00-shared-harness/synthesis/glossary.md`.
> Report reusable findings/modules so the commons can harvest them.
