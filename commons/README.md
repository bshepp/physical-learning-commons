# Code Commons

The substrate-agnostic harness for physics-driven learning, shared across the
portfolio. **Consumed by *port, not import*** — a sibling copies + adapts a module
here (with attribution), because each project is an independent repo.

**Populated by promotion, not built ahead of the siblings.** The first real
implementation of a shared module usually arrives *from a sibling* (e.g. `01`
already wrote `solver.py`). Until a sweep promotes and generalizes that code, the
modules here are interface **stubs** (`raise NotImplementedError`) and their tests
are skipped. The stubs define the interface contract that promotions fill in.

| Module | Responsibility | Candidate source (per seed manifest) | Ported by |
|---|---|---|---|
| `constitutive.py` | Pluggable per-edge law `I = f(ΔV; w)` + `edge_state` (power) and `edge_energy_grad` (the learning signal) | stub — the substrate seam (cf. `self-assembly/stage2_solver.py` φ/dφ) | **`01` @cc8d8be — Tier 1 (canonical)** |
| `network.py` | Nodes/edges/weights, clamp spec, builders | stub · ref `self-assembly/stage2_diff_net.py` (topology/signed builders) | **`01` @cc8d8be — Tier 1 (canonical)** |
| `solver.py` | The `relax(network, clamp)` equilibrium seam | stub · port `self-assembly/stage2_solver.py` (`solve_batched`, `assemble_laplacian`) | **`01` @cc8d8be — Tier 1 (canonical)** |
| `coupled_learning.py` | Two-phase contrastive local update (keystone ρ=1.0 as β→0) | stub · port `self-assembly/eqprop_core.py` | **`01` @cc8d8be — Tier 1 (canonical)** |
| `tasks.py` | Allostery + regression + parity tasks, verdict/verdict_b | stub · port `self-assembly/stage1_network.py` (`parity3_data`, `separation`, `verdict`, `margin`) | **`01` @cc8d8be — Tier 1 (canonical)** · two-sided `separation` confirmed identical to `self-assembly`'s (2026-06-21) |
| `baselines.py` | Adjoint gradient + offline_train + alignment + elastic IFT adjoint + **two-ceiling menu** (`representability_ceiling` / `learnability_ceiling`) | port `self-assembly/stage2_grad.py` (IFT) + `02`'s `ceilings.py` | **`01` @cc8d8be + `02` @95868e7 — Tier 1 (canonical)** · **graduated 2026-06-22** — 02's two-ceiling menu merged (sgd→learnability, jacobian+de→representability), the RECONCILE is resolved · **2026-12-30:** opt-in `representability_ceiling(scale_free=, confirm_tol=)` — generalizes the arguments of `01`'s `mech_ceiling` (@0d4bc77); the raw-loss default under-converges on small-scale tasks; default path bit-identical, tested against `tests/data/baselines_at_143ee73.py` |
| `audit.py` | "Who computes the update?" two-axis provenance hook | stub · new (00) | **`04` @75d2748 — Tier 1 (canonical, two-axis)** · `01`'s one-axis `Auditor` kept as a thin adapter (one open `RECONCILE`: migrate callers vs keep shim) |
| `harness.py` | Generic driver: train, compare, emit verdict | stub · new (00) | — *(deferred **pending sibling input**: it generalizes every project's `experiment_*.py` driver. `03`'s driver family landed (2026-06-22: `experiment.py` + study drivers sharing one `cd_epoch` seam + pre-registered `classify_*` verdicts). `05` landed its **substrate** (`energy.py`) but **deliberately not** its driver (`experiment.py`/`headline_study.py`) this sweep, so the verdict-driver layer is still only `03`-deep. Its `baselines`/`ceilings` code dependency is now **resolved** (the two-ceiling menu landed 2026-06-22), so the wait narrows to the **verdict-driver layer**: `05`'s + `self-assembly`'s drivers + the remaining coupled-learning variants. Still parked — building from `01`+`03` alone would over-fit the integration layer)* |
| `spring_network.py` | **NEW (elastic):** 2D nonlinear spring energy/force/tangent-stiffness, smoothed tension–compression asymmetry, triangulated lattice | new (elastic extension) | **`01` @cc8d8be — Tier 1 (canonical, NEW)** |
| `mechanical_solver.py` | **NEW (elastic):** vector `relax_mech` (damped Newton + line-search guard; reports the measured stability margin `min_eig`), `settle` (LM-damped minimizer through indefinite regions; never returns a saddle), `basin_jump` | new (elastic extension) | **`01` @cc8d8be — Tier 1 (canonical, NEW)** · **solver-seam fix promoted 2026-12-24 from `01` @5b59004 + @e206ef0** (`settle`, `min_eig`) · opt-in `settle(floor_tol=…)` ported from `01` @0d4bc77 (Experiment C, staged 2026-12-26) |
| `mechanical_learning.py` | **NEW (elastic):** mechanical two-phase rule for `(k, ℓ)` (keystone ρ=1.0 as β→0); the free phase warm-starts, falls back to `settle`, and rejects non-minima | new (elastic extension) | **`01` @cc8d8be — Tier 1 (canonical, NEW)** · **solver-seam fix promoted 2026-12-24 from `01` @cf28568 + @64c0ec8 + @e206ef0** (`free_phase_mech(x_init, robust)`; `train_mech` returns `rescues`, `min_eig_history`). A port made before this date counts cold-start Newton failures as buckling — re-port |
| `energy.py` | **NEW (energy/chemical):** energy-based chemical net — replicator gradient flow on a free energy `F(x;w)`; dual-rail conserved-mass units, `coactivity = dF/dw` local signal, bundled `relax_ode` stiff-BDF seam, `hopfield_net` builder. The first **gradient-flow** substrate ⇒ EP is rigorous (05 keystone ρ=1.000) | new (energy/chemical extension; stiff seam ← `self-assembly/npp_cell2.py`) | **`05` @d23821d — Tier 1 (canonical, NEW)** · `relax_ode` **kept bundled this sweep** (mirrors `spring_network`; non-invasive — hoist to `solver.py` as a 2nd public seam once a *2nd* ODE/mass-action substrate consumes it, e.g. 05's driven net) |

> **Seed assets are on `main`.** Per `self-assembly/docs/PORTFOLIO_SEED_MANIFEST.md`, the
> candidate sources above were merged to **`main`** on 2026-06-19 (the Stage-2a verdict
> landed BOUNDARY) — port against `main`, not the old `phase2b-stage2a` branch. The solver
> math is final-review verified (IFT Jacobian vs finite-difference ~2e-10). Other seed port
> targets (not commons modules): `npp_cell2.py` (reduced-order cell) → template for `05`;
> `device_ablation.py` (non-ideality budget) → idiom for `02`; and the **miracle-test idiom**
> (emergent Δ vs reference Δ via sign-match + correlation, with a zero-nudge control) — the
> canonical who-computes-the-update verification template (see `synthesis/lessons-ledger.md`).
>
> **`01` (concluded) is now a prime promote-source** for the coupled-learning family — it has a full,
> reviewed implementation: `solver.py` + `coupled_learning.py` + `audit.py` + `tasks.py` (`verdict` *and*
> `verdict_b`), plus a **vector nonlinear `mechanical_solver.py` / `spring_network.py`** (damped Newton +
> line search, IFT adjoint) for elastic substrates. Prefer these for the coupled-learning modules when a
> promotion sweep runs.
>
> **`02`** (concluded; now remote-backed at `bshepp/memristive-crossbar`) is the promote-source for the
> **two-ceiling `baselines.py`** pattern (representability + learnability ceilings, `ceilings.py`), the
> **gateable-non-ideality device model** (`memristor.py`), and the half-co-located `error_site ×
> increment_site` audit record. **All seven portfolio repos now have private remotes** — port against the
> repo, not a stale local copy.

> **`01` (reopened 2026-11) has machinery that is not yet promoted** — available for port from `01` with
> attribution, and a natural promotion-branch handoff when `01`'s agent stages one: continuous-target
> mechanical tasks + `verdict_b0` / `verdict_b0_noise` / `verdict_b0_anneal` / `verdict_b3`; the converged
> L-BFGS ceiling `mech_ceiling`; the multi-start validator `experiment_b3.validate`; read-noise and anneal
> schedules in `train_mech`; the Walsh `parity_analysis`; and vectorized spring kernels (10–14× faster).
> The 2026-12-24 sweep promoted only the solver-seam **fix**, because the canonical code carried the
> defect; new features wait for the sibling.
>
> **2026-12-30 — `01`'s Experiment C handoff (merged).** Ported: the opt-in `settle(floor_tol=)`. Added in
> the commons after testing a flaw `01` flagged: `representability_ceiling(scale_free=, confirm_tol=)`.
> Offered and **not** ported (still in `01`, available with attribution): `mech_ceiling(free_states=,
> scale_free=, confirm_tol=)`, `ceiling_saturated`, `device_protocol.py`, `device_learning.py`,
> `snap_device.py`, and the resumable pool driver. `tests/data/` holds frozen copies of old functions so a
> test can ask for bit equality between an old default path and a new one.

When code is promoted, replace the stub with the generalized implementation, fill the
"Ported by" column, and un-skip its test.
