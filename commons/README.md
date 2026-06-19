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
| `constitutive.py` | Pluggable per-edge law `I = f(ΔV; w)` | stub — the substrate seam (cf. `self-assembly/stage2_solver.py` φ/dφ) | — |
| `network.py` | Nodes/edges/weights, clamp spec, builders | stub · ref `self-assembly/stage2_diff_net.py` (topology/signed builders) | — |
| `solver.py` | The `relax(...)` equilibrium seam | stub · port `self-assembly/stage2_solver.py` (`solve_batched`, `assemble_laplacian`) | — |
| `coupled_learning.py` | Two-phase contrastive local update | stub · port `self-assembly/eqprop_core.py` | — |
| `tasks.py` | Allostery + regression + parity tasks, verdict | stub · port `self-assembly/stage1_network.py` (`parity3_data`, `separation`, `verdict`, `margin`) | — |
| `baselines.py` | Adjoint gradient + GD baseline + alignment | stub · port `self-assembly/stage2_grad.py` (`output_jacobian`, IFT) | — |
| `audit.py` | "Who computes the update?" provenance hook | stub · new (00) | — |
| `harness.py` | Generic driver: train, compare, emit verdict | stub · new (00) | — |

> **Seed assets live on a branch.** Per `self-assembly/docs/PORTFOLIO_SEED_MANIFEST.md`,
> the candidate sources above sit on branch **`phase2b-stage2a`** (pushed to `origin`,
> **not yet merged to `main`**) — coordinate reuse against that branch until the Stage-2a
> verdict lands and it merges. The solver math is final-review verified (IFT Jacobian vs
> finite-difference ~2e-10). Two more seed idioms are port targets but not commons
> modules: `npp_cell2.py` (reduced-order cell) → template for `05`; `device_ablation.py`
> (non-ideality budget) → idiom for `02`.

When code is promoted, replace the stub with the generalized implementation, fill the
"Ported by" column, and un-skip its test.
