# Code Commons

The substrate-agnostic harness for physics-driven learning, shared across the
portfolio. **Consumed by *port, not import*** — a sibling copies + adapts a module
here (with attribution), because each project is an independent repo.

**Populated by promotion, not built ahead of the siblings.** The first real
implementation of a shared module usually arrives *from a sibling* (e.g. `01`
already wrote `solver.py`). Until a sweep promotes and generalizes that code, the
modules here are interface **stubs** (`raise NotImplementedError`) and their tests
are skipped. The stubs define the interface contract that promotions fill in.

| Module | Responsibility | Canonical source | Ported by |
|---|---|---|---|
| `constitutive.py` | Pluggable per-edge law `I = f(ΔV; w)` | stub (awaiting promotion) | — |
| `network.py` | Nodes/edges/weights, clamp spec, builders | stub | — |
| `solver.py` | The `relax(...)` equilibrium seam | stub (cf. `01/solver.py`) | — |
| `coupled_learning.py` | Two-phase contrastive local update | stub | — |
| `tasks.py` | Allostery + regression tasks, verdict | stub | — |
| `baselines.py` | Adjoint gradient + GD baseline + alignment | stub | — |
| `audit.py` | "Who computes the update?" provenance hook | stub | — |
| `harness.py` | Generic driver: train, compare, emit verdict | stub | — |

When code is promoted, fill its row (canonical source + which siblings ported it)
and replace the stub with the generalized implementation + un-skip its test.
