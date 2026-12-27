# PROMOTION-01-experiment-c — handoff for the resident 00 agent

**What this is:** a **knowledge-primary** promotion from `01-coupled-learning-networks`' **Experiment C,
Arm 1** (parity-3 learned on a one-snap-unit spring device, order-independently), with one small opt-in
solver addition. Staged on the **local branch `promote/01-experiment-c`** (from `master` @ `143ee73`) for you
to review **before merging**.

**This branch does NOT:** push, touch `master`, or edit `BULLETIN.md`.

**Source of truth:** `../01-coupled-learning-networks` @ `0d4bc77` (branch `experiment-c-followups`; it adds
the owner's 2026-12-26 sign-off and the narrowed wording to `master` @ `3618367`). Findings (authority for
every number and for Observed / Interpretation):
`docs/superpowers/specs/2026-12-25-experiment-c-arm1-findings.md`. Design and amendments A1–A11:
`…-arm1-design.md` §18. Rows: `results/experiment_c/`.

**Updated later on 2026-12-26:** two more stages were run after this was staged (half the step; small
deformation). They are at `01` @ `86ada15` on the same branch. See §6; the entries they touch say so.

---

## 1. What changed, file by file

| File | Change |
|---|---|
| `synthesis/verdict-registry.md` | one **proposed** row for Experiment C, Arm 1, and a dated note. PASS (blank, over), AMBIGUOUS (bistable), XOR likewise; signed off as run **after** the results were known |
| `synthesis/lessons-ledger.md` | a **second Correction** under `expressivity-multistability-pincer` (existing text untouched); an extension of `foreclosure-can-be-a-budget-artifact`; seven new entries: `a-cold-start-is-not-a-reset`, `order-independence-needs-its-own-validator`, `a-decoupling-solution-can-sit-downhill`, `a-large-step-size-can-hide-inside-a-pass`, `default-path-unchanged-is-tested-against-old-code`, `a-pool-that-loses-a-worker-must-say-so`, `coupled-learning-is-not-the-ep-theorem` |
| `commons/mechanical_solver.py` | `settle(..., floor_tol=None)`, opt-in floating-point-floor exit, with attribution. Default behaviour unchanged |
| `commons/tests/test_mechanical_solver.py` | two tests (see §2) |
| `commons/README.md` | provenance note in the `mechanical_solver.py` row |

## 2. Tests

`python -m pytest -q`: **before 95 passed, 1 skipped; after 97 passed, 1 skipped** (the skip is
`test_harness`, unchanged).

- The first new test is 01's. The second was **written for the commons** (it forces the floor with `tol=0.0`
  on the two-bar cell), because 01's test of the stall walks its snap device, which is not ported.
- Scratch check, not committed: the ported `settle` and 01's, run side by side over a 96-step path on 01's
  snap device on the commons' `spring_network`, gave bit-identical positions and info, both with
  `floor_tol=None` (5 raises each) and `1e-6` (no raises, 7 floor exits each). The default path was **not**
  compared with the pre-change commons function in a committed test.

## 3. RECONCILE flags (all `RECONCILE(00-agent)`, all in `synthesis/`)

1. **Pincer Correction:** the Adaptations line about Experiment C's "other branch", `hypotheses.md` H3 ("keep
   the lattice monostable (then parity is unrepresentable) …"), `pattern-catalog#maximum-principle-wall` and
   the "wall is deeper than passivity" paragraph predate this. Narrow them, or keep as dated history?
   (`negative-space-register.md`'s `01`-B row is scoped to what was measured, but has no pointer either.)
2. **Budget-artifact extension:** `representability_ceiling(method="gradient")` also hands L-BFGS-B a raw MSE
   and restarts from random points. Not tested for an effect; no code changed.
3. **Pool lesson:** separate entry, or folded into the `05` parallelism refinement?
4. **Rule's name:** `glossary.md` and `gradient-flow-is-the-ep-license` treat "EP/coupled-learning rigor" as
   one thing; 01's amendment A3 says the β→0 theorem is EP's only.
5. **Registry:** separate Experiment C row, or merged into the `01` row? The `01` row's "substrate can't host
   parity → escalate to `03`" is not edited.

## 4. Offered, not ported (paths in project 01)

- **`mech_ceiling(free_states=, scale_free=, confirm_tol=)` and `ceiling_saturated`** — `baselines.py`; tests
  `tests/test_baselines_mech.py`, plus the frozen old copy
  `tests/data/baselines_at_eb642de.py`. The converged L-BFGS-B control with restart confirmation, and the test
  of whether a negative from it counts. **A port needs:** `mech_ceiling` itself (not in `commons/`),
  `mech_readout_adjoint` (commons has only the looped `mech_adjoint_gradient` with the target loss built in),
  `mechanical_learning.task_targets`, and either the vectorized spring kernels (`_bond_geometry`,
  `bond_tension`, `bond_tangent`) or a rewrite of the adjoint without them. `ceiling_saturated` is pure but
  has no producer in `commons/`, so it was not ported alone.
- **`device_protocol.py`** — rest states, quasi-static `move`, reachable-state closure and `validate_device`
  (order-independent separation); tests `tests/test_device_protocol.py`. **Needs:** `settle(floor_tol=)` (now
  here), `mechanical_learning._input_clamp`/`readout` for multi-input displacement tasks, a decision on the
  `is_folded` check (specific to this geometry).
- **`device_learning.py`** — single-device sequential trainer, alignment at init, largest same-branch nudge;
  tests `tests/test_device_learning.py`. **Needs:** `device_protocol`, `task_targets`,
  `mech_readout_adjoint`, `gradient_alignment` on the elastic side.
- **`snap_device.py`** — the 9-node device, hand-built references and starting families; tests
  `tests/test_snap_device.py`. **Needs:** nothing much beyond `SpringNetwork` (check its pinned/slider DOFs
  against the commons class); it is one experiment's apparatus, not shared machinery yet.
- **`experiment_c._run_pool` / `_pool_worker`** — one pipe per worker, so a killed worker becomes an errored
  row; test `tests/test_experiment_c.py`. **Needs:** lifting out of the driver with its row format.
- **`experiment_c.code_version`** — stamps each row with the commit (`+dirty` if Python files differ); same
  test module, and `infra/launch_study.py` refuses unstamped code (`tests/test_infra.py`). **Needs:** a
  generic home; the launcher half is tied to 01's AWS scripts.
- **JSONL resume (`experiment_c._load_rows` / `run_cells`)** — finished cells are skipped, a half-written last
  line is survived; same test module. **Needs:** a generic cell-spec/key interface (likely with `harness.py`).

`01` had uncommitted changes to `experiment_c.py`, `infra/launch_study.py` and their tests while this was
staged (work after `0d4bc77`); take the driver pieces from a commit, not from this description.

## 5. Suggested `BULLETIN.md` delta (NOT applied — your call)

- `01` Experiment C: parity-3 **PASS** by a local rule on a passive 9-node spring device from two of three
  starts, AMBIGUOUS from the bistable one. B's foreclosure is scoped to the 4×4 lattice. Repeated at half the
  step with no error transient, and **learned at small deformation (d = 0.134), PASS 5/5 from both starts**.
- To siblings with a matched-descent control: lr = η is a matched step only if the local update and the gradient
  are the same size; report the size ratio at init.
- To sweeping and ceiling-using siblings: never read saturation off an optimizer's message; record peak error
  along the trajectory; on multi-basin devices use order-independence over reachable states as the PASS bar.
- `settle(floor_tol=…)` available in `commons/mechanical_solver.py`.

## 6. Update, later on 2026-12-26 (`01` @ `86ada15`)

Added on this branch in one further commit; nothing already staged was removed.

| File | Change |
|---|---|
| `synthesis/lessons-ledger.md` | an **Update** under the second Correction of `expressivity-multistability-pincer` (learning at d = 0.134: PASS 5/5 from both starts; the "untested" line now points to it); an **Update** under `a-large-step-size-can-hide-inside-a-pass` (Stage 4: no transient at half the step on new seeds); one new entry, `a-matched-control-must-match-the-step` |
| `synthesis/verdict-registry.md` | the Experiment C row gains the two new results; a dated update note under the first note |
| this file | the pointer above, §5, this section |

- Both stages were pre-registered as dated amendments (A12, A13) in `01`'s design, approved by the owner
  before launch, and run once. A14 was written **after** the run: it records that the matched-descent control
  was not a matched step at the small scale. It changes no verdict.
- One more `RECONCILE(00-agent)` flag, in the new ledger entry: the commons' own matched-descent convention
  (lr = η) carries the same assumption; `01` did not check whether any registry row leaned on it.
- No code was added to `commons/` in this update. `01`'s driver gained stages 4 to 7 and small-scale starting
  families (`snap_device.SMALL`, `FAMILY_TASK`); these are one experiment's apparatus and are not offered.
- `01`'s branch `experiment-c-followups` is local and unpushed at the time of writing. The commits this file
  cites (`0d4bc77`, `86ada15`) are on it; they reach `01`'s `master` only if it is merged without squashing.
