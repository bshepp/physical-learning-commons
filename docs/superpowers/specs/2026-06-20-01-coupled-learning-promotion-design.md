# Design — Promotion: 01 coupled-learning harness → `commons/`

**Date:** 2026-06-20
**Initiating repo:** `01-coupled-learning-networks` (concluded: A PASS · B FORECLOSE)
**Target repo:** `00-shared-harness` / `physical-learning-commons`
**Branch:** `promote/01-coupled-learning` (local; **not pushed** — the resident 00 agent reviews and merges)
**Status:** design approved (2026-06-20); spec written; awaiting spec review → `writing-plans`.

> This is a **promotion sweep** in the sense of `00`'s synergy loop (harvest → curate → advertise →
> adopt), executed from the *sibling side*: 01 prepares the generalized code + tests + provenance on a
> review branch; the **00 agent curates, merges to `master`, and advertises** (regenerates `BULLETIN.md`).
> It honors `00/CLAUDE.md`'s two hard rules: (1) `commons/` is populated *by promotion from a sibling*,
> not built ahead of siblings; (2) `00` owns its own `master` and the advertise-down step — this branch
> does not push, does not touch `BULLETIN.md`, and proposes rather than applies the bulletin delta.

---

## 1. Motivation

`00/commons/` is a set of interface **stubs** (`raise NotImplementedError`, module-level `pytest.skip`).
The commons docs name `01` the **prime promote-source for the coupled-learning family**
(`commons/README.md`: *"`01` … has a full, reviewed implementation: `solver.py` + `coupled_learning.py`
+ `audit.py` + `tasks.py` (`verdict` and `verdict_b`), plus a vector nonlinear `mechanical_solver.py` /
`spring_network.py` … Prefer these for the coupled-learning modules when a promotion sweep runs."*).
The `BULLETIN.md` lists 01's assets as promotable-but-not-yet-promoted. This spec promotes them.

## 2. The core tension (why a naïve two-module promotion fails)

The modules form a dependency web. 01 is the **designated canonical source** only for `solver` and
`coupled_learning` (and, by extension, the substrate seam they need: `constitutive`, `network`). But the
ledger/bulletin assign other modules to **other siblings**:

| Module | Designated canonical source | 01's relationship |
|---|---|---|
| `audit.py` | **04** — two-axis recorder *(gradient source × write mechanism)*, per `[[lessons-ledger#audit-is-two-axis]]` | 01 has only the **gradient-source axis** (`physics-local` / `offline-gradient`) |
| `baselines.py` | **02** — two-ceiling (representability + learnability), `ceilings.py` | 01 has the coupled-learning adjoint + alignment (one ceiling) |
| `tasks.py` (separation/verdict) | **self-assembly** — two-sided `separation`/`verdict` | 01 has a validated re-derivation + `verdict_b` |

The problem: **01's keystone is untestable without an adjoint and a task to test it against.** The headline
result — *the local two-phase update equals the true loss gradient as β→0* (`sign-match→1`, `ρ→1`) — is
proven by comparing `coupled_learning.local_update` against `baselines.adjoint_gradient` over a `task`. So a
*testable* promotion of `solver`/`coupled_learning` necessarily drags in slices of `baselines`, `tasks`,
and `audit`. We cannot cleanly stop at two modules. The resolution is a **two-tier** promotion.

## 3. Two-tier promotion

### Tier 1 — canonical (01 is the designated source; un-skip tests; provenance = "Ported by 01")

| Commons module | 01 source | Generalization required |
|---|---|---|
| `constitutive.py` | `network.py` (`Law`, `RESISTOR`, `poiseuille_law`) | **Split out** the law as the standalone seam: implement `resistor_law()`, `poiseuille_law()`, `linear_spring_law()` returning `ConstitutiveLaw` (`conductance(dv,w)`, `dconductance(dv,w)`); implement `edge_state(dv,w,law)` = the edge-local observable (dissipated power `w·ΔV²`). |
| `solver.py` | `solver.py` (`relax`, batched Newton/Laplacian) | Fit the stub seam: `assemble_laplacian(edges, node_state, conductance_fn)`, `solve_batched(edges, node_state, floating, law, *, max_iter, tol)`, `relax(network, clamp, **kw)`. Linear law ⇒ one Laplacian solve. |
| `network.py` | `network.py` (`Network`, `grid_network`, `conductance_edges`) | Fit the dataclass fields (`n_nodes, edges, weights, law, inputs, outputs`); `grid_network`→`lattice_network`; add `random_network`, `make_clamp`. |
| `coupled_learning.py` | `coupled_learning.py` (`free_phase`, `nudged_phase`, `local_update`, `train`) | Route the edge-local observable through `constitutive.edge_state` (not via `network`); fit stub signatures (`free_phase(network, inputs)->(state, out)`; `local_update(..., *, eta, beta, audit=None)`). |

**Tier 1 — elastic extension (NEW commons modules; no stub exists; 01 is the only source).** Promote 01's
vector/nonlinear substrate as new modules + new test modules + new `commons/README.md` rows:

| New commons module | 01 source | Notes |
|---|---|---|
| `spring_network.py` | `spring_network.py` | Energy/force/tangent-stiffness, smoothed tension–compression asymmetry `m(e)`, `triangulated_lattice`. The vector constitutive law. |
| `mechanical_solver.py` | `mechanical_solver.py` | `relax_mech` (damped Newton + line-search guard), `basin_jump`. The vector instance of the `relax` seam (the `solver.py` docstring already anticipates this). |
| `mechanical_learning.py` | `mechanical_learning.py` | The two-phase rule for `(k, ℓ)`: `free_phase_mech`, `nudged_phase_mech`, `local_update_mech`, `train_mech`. |

> The elastic family is an **interface extension**, so the 00 agent must accept three new stubs/modules and
> their README rows. It is flagged as such in the handoff (the agent may prefer to fold the vector solver
> into the existing `solver.relax` seam rather than a parallel `mechanical_solver.py`; this spec promotes
> 01's proven parallel-module structure and leaves that consolidation as an explicit agent decision).

### Tier 2 — provisional (promoted only to make Tier 1 testable; provenance = "01 coupled-learning slice — RECONCILE before canonical")

| Commons module | What 01 provides | What stays deferred / flagged |
|---|---|---|
| `tasks.py` | `Task`, `regression_task`, `allostery_task`, `task_error`, `verdict`; **additive (elastic):** `parity3_mech_task`, `two_sided_separation`, `verdict_b` | Reconcile `two_sided_separation` against self-assembly's canonical two-sided `separation`/`verdict` (`[[lessons-ledger#abs-metric-conflates-overlap]]`) — likely equivalent (01 already implements the two-sided form). |
| `baselines.py` | `adjoint_gradient`, `finite_difference_gradient`, `offline_train` (01's `gd_baseline`), `gradient_alignment`; **additive (elastic):** `mech_adjoint_gradient` (IFT), `gd_baseline_mech` | Merge **02's two-ceiling** (`ceilings.py`: representability vs learnability) — 01's `offline_train` is a single ceiling. |
| `audit.py` | 01's one-axis recorder mapped onto the stub `Auditor` (`record`, `breakdown`, `assert_all_physics_local`) | Upgrade to **04's two-axis** recorder *(source × write mechanism)* per `[[lessons-ledger#audit-is-two-axis]]`. 01's slice = the gradient-source axis only. |

**Test discipline for Tier 2:** un-skip each Tier-2 test **only** for the parts 01's slice exercises. Any
assertion that requires the other sibling's pattern (02's two ceilings, 04's write-mechanism axis) stays
present but skipped with a `# RECONCILE(00-agent): ...` marker so the gap is visible, not silently dropped.

### Deferred entirely (stays a stub this sweep)

- `harness.py` — the generic driver composes `tasks` + `baselines` + `audit`, all contested at Tier 2.
  Promote it in the *next* sweep, after the 00 agent reconciles Tier 2. (01's `experiment_a.py` is the
  reference template when that happens.)

## 4. Cross-repo handoff (the "check before merging" mechanism)

All artifacts land on the **local** branch `promote/01-coupled-learning` in the 00 repo, **committed but
not pushed**:

1. Generalized Tier-1 modules + un-skipped tests; new elastic modules + new tests; Tier-2 slices + partial
   tests.
2. `commons/README.md` provenance table filled: Tier 1 → `Ported by: 01 @<01-commit>`; Tier 2 → an explicit
   *RECONCILE* note naming the other sibling's canonical source; new elastic rows added.
3. This spec + the implementation plan (so the 00 agent reviews the full rationale where the work lives).
4. **`PROMOTION-01.md`** at the 00 repo root — the handoff doc: Tier 1 / Tier 2 / deferred inventory; the
   complete list of **open curation questions** for the 00 agent (§6); the **suggested `BULLETIN.md` delta**
   (not applied); and the exact verification commands.

The 00 agent reviews the diff against the stubs (its existing `.superpowers/sdd/` review flow applies),
makes the curation calls in §6, then merges to `master` and regenerates `BULLETIN.md` itself.

This branch does **not**: push to 00's remote, touch 00's `master`, edit `BULLETIN.md`, or modify any
sibling repo other than a harvest-discoverable pointer in 01 (§5).

## 5. "Report back to the commons" — three discoverable signals

1. The `promote/01-coupled-learning` branch (the reviewable diff).
2. `PROMOTION-01.md` (human/agent-readable handoff + curation questions + proposed bulletin delta).
3. A dated pointer in **01** (a line in a DEVLOG/findings note) so 00's `harvest.py` surfaces the promotion
   on the next automated sweep. (01 stays otherwise untouched; this is the only write back into 01.)

## 6. Open curation questions for the 00 agent (carried in `PROMOTION-01.md`)

1. **Audit axis.** Accept 01's one-axis recorder now and upgrade to 04's two-axis later, or block the
   `audit.py` promotion until the two-axis recorder is in? (01's slice is honest as the *source* axis.)
2. **Baselines ceiling.** Merge 02's two-ceiling `ceilings.py` into `baselines.py` now, or keep 01's single
   `offline_train` ceiling and track the merge separately?
3. **Tasks separation.** Is 01's `two_sided_separation` byte-for-meaning equivalent to self-assembly's
   canonical `separation`/`verdict`? If yes, mark canonical; if no, reconcile.
4. **Elastic structure.** Accept 01's parallel `mechanical_solver.py` / `spring_network.py` /
   `mechanical_learning.py`, or fold the vector solver into the single `solver.relax` seam (per that stub's
   stated aspiration) before merging?
5. **`harness.py` timing.** Confirm deferral to the post-Tier-2 sweep.

## 7. Acceptance criteria (verified before handoff)

In the 00 repo, on the branch:

- `python -m pytest -q` passes with the **Tier-1 + elastic + Tier-2-slice** tests now **active** (formerly
  module-skipped) and all still-stubbed commons tests (`harness`, the deferred Tier-2 assertions) still
  skipped; `harvest/` tests stay green.
- **Keystone reproduces** post-generalization: scalar `coupled_learning` and `mechanical_learning` updates
  align with the adjoint gradient (`sign-match → 1`, `ρ → 1` as β→0), matching 01's findings. Any numeric
  drift from generalization is recorded as a finding in `PROMOTION-01.md`, not silently accepted.
- **Audit reads 100% physics-local** for both headline (scalar + mechanical) training runs.
- `commons/README.md` provenance table complete and internally consistent with the tier labels.
- The branch is **local only**; 00 `master`, `BULLETIN.md`, and the 00 remote are untouched.

## 8. Non-goals

- No push, no PR, no merge to 00 `master`, no `BULLETIN.md` edit (all the 00 agent's calls).
- No promotion of `audit`/`baselines`/`tasks` as *canonical* (Tier 2 is explicitly provisional).
- No `harness.py` this sweep.
- No changes to 01 beyond a single harvest-discoverable pointer line.
- No re-running the 01 science or changing any 01 verdict.

## 9. Process

Full pipeline (cross-repo; defines candidate canonical shared code): this spec → `writing-plans` → execute.
Recommend **subagent-driven-development** for execution (it is how both 01 and 00 were built; fresh
implementer per module + a reviewer checking against the stub contract and the keystone), but the
implementation plan owns that choice.
