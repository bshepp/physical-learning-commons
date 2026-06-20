# 01 Coupled-Learning Promotion — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Promote 01's validated coupled-learning harness into `00/commons/` on the local branch `promote/01-coupled-learning`, generalized to the stub interface contract, with tests un-skipped and provenance filled — staged for the resident 00 agent to review before merging.

**Architecture:** This is a **PORT + GENERALIZE** plan, not greenfield. The **source of truth is 01's validated modules** at `../01-coupled-learning-networks/<module>.py` (concluded A PASS · B FORECLOSE). Each task reads the 01 source, rewrites it to satisfy the commons stub's interface (Target API below), replaces the stub body, un-skips (or creates) the test by porting 01's test guided by the keystone checks already documented in each `commons/tests/test_*.py`, and commits. Two tiers per the spec: **Tier 1** (canonical — 01 is the designated source) and **Tier 2** (provisional — promoted only to make the keystone testable, flagged for reconciliation).

**Tech Stack:** Python 3, numpy, pytest. No deep-learning framework (hand-written adjoints). 00's `conftest.py` already puts `commons/` and `harvest/` on `sys.path`, so commons modules import each other by **bare name** (`from constitutive import resistor_law`), exactly like 01's flat layout.

## Global Constraints

- **Working repo/branch:** all work happens in `00-shared-harness` on branch `promote/01-coupled-learning` (already created off clean `master` @ `497fec4`). **Never** push, never touch `master`, never edit `BULLETIN.md`. (Spec §4/§8.)
- **01 commit pinned for provenance:** 01 is at `master` @ `cc8d8be` — use this in the `Ported by` column.
- **Bare-name imports** within `commons/` (conftest handles `sys.path`).
- **One test module per source module** (portfolio house rule). Tests live in `commons/tests/test_<module>.py`.
- **Un-skip mechanism:** the existing `commons/tests/test_*.py` open with `pytest.skip("scaffold: ...", allow_module_level=True)`. "Write the failing test" = delete that skip block and write the real test body (the file's docstring already lists the keystone checks to implement).
- **Tier-2 partial-skip marker:** any test assertion that needs another sibling's not-yet-promoted pattern stays in the file but `pytest.mark.skip(reason="RECONCILE(00-agent): <what>")` on that one test — never silently dropped.
- **Audit invariant (do not break):** headline `train`/`train_mech` record `PHYSICS_LOCAL`; only `offline_train`/`gd_baseline_mech` record `OFFLINE_GRADIENT`. The keystone tests assert the headline run is 100% physics-local.
- **Keystone must survive generalization:** scalar + mechanical local updates align with the adjoint (`sign-match → 1`, `ρ → 1` as β→0). Any numeric drift vs 01's findings is recorded in `PROMOTION-01.md`, never smoothed over.
- **Commit message trailer (every commit):**
  ```
  Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_01DBgy7Nc4LFXDJaaDD5eNLy
  ```
- **Verify each task:** `cd` into the 00 repo; run the task's test, then `python -m pytest -q` to confirm no regression (still-stubbed commons tests remain skipped; `harvest/` stays green).

---

## File structure (what each task creates/modifies, all under `00-shared-harness/`)

| Task | Module (in `commons/`) | Test (in `commons/tests/`) | Tier |
|---|---|---|---|
| 1 | `constitutive.py` | `test_constitutive.py` (un-skip) | 1 |
| 2 | `network.py` | `test_network.py` (un-skip) | 1 |
| 3 | `solver.py` | `test_solver.py` (un-skip) | 1 |
| 4 | `audit.py` | `test_audit.py` (un-skip) | 2 |
| 5 | `tasks.py` | `test_tasks.py` (un-skip, partial) | 2 |
| 6 | `baselines.py` | `test_baselines.py` (un-skip, partial) | 2 |
| 7 | `coupled_learning.py` | `test_coupled_learning.py` (un-skip) | 1 |
| 8 | `spring_network.py` (**new**) | `test_spring_network.py` (**new**) | 1 (elastic) |
| 9 | `mechanical_solver.py` (**new**) | `test_mechanical_solver.py` (**new**) | 1 (elastic) |
| 10 | `mechanical_learning.py` (**new**) | `test_mechanical_learning.py` (**new**) | 1 (elastic) |
| 11 | `commons/README.md`, `PROMOTION-01.md` (**new**, repo root) | — | handoff |
| 12 | `../01-.../docs/.../DEVLOG` pointer; full-suite acceptance | — | report-back |

`harness.py` is **not** touched (stays a stub — spec §3 deferred).

---

## Target API (the contract every task shares — final signatures)

These are the generalized signatures. Where 01 differs, the transformation is named in the task. **The single biggest transformation, applied throughout:** 01 threads weights (`g` for conductances, `params`, or `(k, l)`) as explicit arguments; the commons **stores weights on the `Network`** (`network.weights`) and `relax`/`train` read/mutate them.

```python
# constitutive.py
class ConstitutiveLaw(Protocol):
    def conductance(self, dv, w): ...      # g(ΔV; w), vectorized
    def dconductance(self, dv, w): ...     # ∂g/∂ΔV (0 for linear), vectorized
def resistor_law() -> ConstitutiveLaw      # g = w, dg = 0
def poiseuille_law(C=1.0) -> ConstitutiveLaw
def linear_spring_law() -> ConstitutiveLaw # F = w·Δx
def edge_state(dv, w, law) -> ndarray      # edge-local observable = dissipated power w·dv**2

# network.py
@dataclass
class Network:  # n_nodes:int, edges:(E,2) int, weights:(E,) float, law, inputs:Seq[int], outputs:Seq[int]
def lattice_network(rows, cols, law, *, inputs=None, outputs=None, n_in=1, n_out=1) -> Network
def random_network(n_nodes, n_edges, law, *, inputs, outputs, seed=0) -> Network
def make_clamp(network, node_values: dict) -> dict   # {node_index: fixed_value}; unlisted float

# solver.py
def assemble_laplacian(edges, V, conductance_fn)
def solve_batched(edges, node_volts, floating, law, *, max_iter=60, tol=1e-11)
def relax(network, clamp, **kw)   # reads network.{n_nodes,edges,weights,law}; returns node_state

# audit.py
PHYSICS_LOCAL = "physics-local"; OFFLINE_GRADIENT = "offline-gradient"
class Auditor:
    def record(self, source, n_updates=1) -> None
    def breakdown(self) -> dict          # {source: count}
    def assert_all_physics_local(self) -> None

# tasks.py
@dataclass
class Task:  # name:str, inputs, targets  (+ optional fields ports need: rows, cols, ...)
def task_error(outputs, targets) -> float                 # NOTE: 01 signature kept (see Task 5)
def regression_task(rows=3, cols=3, n_in=2, n_out=1, n_samples=8, weights=(0.4,0.3), seed=0) -> Task
def allostery_task(rows=3, cols=3, ratio=0.5, n_samples=6, seed=1) -> Task
def verdict(local_error, baseline_error, sign_match, rho, tol=0.15, sm_thresh=0.95, rho_thresh=0.9) -> str
# additive (elastic, no stub):
def parity3_mech_task(rows=4, cols=4, d=0.3, seed=0)
def two_sided_separation(r, y) -> float
def verdict_b(local_sep, baseline_sep, floor, jump_rate, sign_match, rho, ...) -> str

# baselines.py
def adjoint_gradient(network, task)                        # weights from network.weights
def finite_difference_gradient(network, task, *, eps=1e-6) # ported from 01's test helper
def offline_train(network, task, *, epochs, lr, p_min=1e-3, p_max=10.0, audit=None)  # = 01 gd_baseline
def gradient_alignment(delta_local, neg_grad) -> dict      # {sign_match, rho, cosine}
# additive (elastic, no stub):
def mech_adjoint_gradient(net, k, l, patterns, d, targets)
def gd_baseline_mech(task, k0, l0, epochs, lr, k_min=1e-2, k_max=1e2, l_min=0.1, l_max=5.0, audit=None)

# coupled_learning.py
def free_phase(network, inputs)                            # -> (node_state, output_values)
def nudged_phase(network, inputs, target, beta, free_out=None)  # -> node_state
def local_update(network, free_state, nudged_state, *, eta, beta, audit=None)  # -> Δw (uses edge_state)
def train(network, task, *, epochs, eta, beta, p_min=1e-3, p_max=10.0, audit=None)  # mutates network.weights

# elastic family — ported near-verbatim from 01 (signatures unchanged from 01):
# spring_network.py: m,dm,d2m, SpringNetwork, dof, default_rest_lengths, bond_extensions, energy, forces, tangent_stiffness, triangulated_lattice
# mechanical_solver.py: relax_mech(net,k,l,clamp,x_init=None,max_iter=100,tol=1e-8), basin_jump(x_free,x_nudged,expected,factor=10.0)
# mechanical_learning.py: _input_clamp, readout, free_phase_mech, nudged_phase_mech, local_update_mech, train_mech
```

---

### Task 1: `constitutive.py` — the substrate seam

**Files:**
- Modify: `commons/constitutive.py` (replace stub bodies)
- Test: `commons/tests/test_constitutive.py` (un-skip)
- Read for port: `../01-coupled-learning-networks/network.py:10-31` (`Law`, `RESISTOR`, `poiseuille_law`)

**Interfaces:**
- Consumes: nothing (leaf module).
- Produces: `ConstitutiveLaw` protocol; `resistor_law()`, `poiseuille_law(C=1.0)`, `linear_spring_law()`; `edge_state(dv, w, law)`.

**Transformation:** 01 folds the law into `network.Law` (an object holding `phi`/`dphi`-style callables). Split it out here: each `*_law()` returns an object exposing `.conductance(dv, w)` and `.dconductance(dv, w)`. For the **resistor**, `conductance = w` (broadcast to `dv`'s shape), `dconductance = 0`. For **Poiseuille**, same linear form scaled by `C`. For **linear spring**, `conductance = w`, `dconductance = 0` (force `F = w·Δx`). `edge_state` returns the dissipated power `w * dv**2` (the edge-local learning observable).

- [ ] **Step 1: Write the failing test** — in `commons/tests/test_constitutive.py`, delete the `pytest.skip(...)` block and write:

```python
import numpy as np
from constitutive import resistor_law, poiseuille_law, linear_spring_law, edge_state

def test_resistor_is_linear():
    law = resistor_law()
    dv = np.array([2.0, -3.0]); w = np.array([0.5, 4.0])
    assert np.allclose(law.conductance(dv, w), w)          # g = w
    assert np.allclose(law.dconductance(dv, w), 0.0)       # linear

def test_poiseuille_scales_by_C():
    law = poiseuille_law(C=2.0)
    dv = np.array([1.0]); w = np.array([3.0])
    assert np.allclose(law.conductance(dv, w), 2.0 * 3.0)

def test_edge_state_is_dissipated_power():
    law = resistor_law()
    dv = np.array([2.0, -1.0]); w = np.array([0.5, 4.0])
    assert np.allclose(edge_state(dv, w, law), w * dv**2)  # [2.0, 4.0]
```

- [ ] **Step 2: Run test to verify it fails** — `python -m pytest commons/tests/test_constitutive.py -q` → FAIL (`NotImplementedError`).
- [ ] **Step 3: Implement** — replace the stub bodies per the Transformation above, porting the numeric forms from 01's `Law`/`RESISTOR`/`poiseuille_law`.
- [ ] **Step 4: Run** — `python -m pytest commons/tests/test_constitutive.py -q` → PASS.
- [ ] **Step 5: Commit** — `git add commons/constitutive.py commons/tests/test_constitutive.py && git commit` (msg: `promote(01): constitutive.py — split substrate law seam out of 01 network.Law` + trailer).

---

### Task 2: `network.py` — topology + weights + clamp spec

**Files:**
- Modify: `commons/network.py`
- Test: `commons/tests/test_network.py` (un-skip)
- Read for port: `../01-coupled-learning-networks/network.py:33-67` (`Network`, `grid_network`, `conductance_edges`)

**Interfaces:**
- Consumes: `constitutive.ConstitutiveLaw` (Task 1).
- Produces: `Network(n_nodes, edges, weights, law, inputs, outputs)`; `lattice_network(...)`; `random_network(...)`; `make_clamp(network, node_values)`.

**Transformation:** 01's `Network` does **not** store weights (they're threaded as `g`). Here, `Network.weights` holds the `(E,)` weight array. Port 01's `grid_network(rows, cols, n_in, n_out)` as `lattice_network` (keep the `n_in/n_out > rows` guard 01 added — see 01's `test_network`). Initialize `weights` to ones (or 01's default). `make_clamp` returns the boundary spec `relax` consumes: a dict `{node_index: fixed_value}`; document that unlisted nodes float. `random_network` builds a connected random graph with given I/O (port 01's edge-builder logic or a minimal connected generator).

- [ ] **Step 1: Write the failing test** — delete the skip; write (mirroring 01's `test_network`):

```python
import numpy as np, pytest
from constitutive import resistor_law
from network import lattice_network, make_clamp, Network

def test_lattice_has_expected_nodes_and_weights():
    net = lattice_network(3, 3, resistor_law(), n_in=1, n_out=1)
    assert net.n_nodes == 9
    assert net.weights.shape[0] == net.edges.shape[0]
    assert np.all(net.weights > 0)

def test_lattice_rejects_too_many_io():           # the guard 01 added
    with pytest.raises(ValueError):
        lattice_network(3, 3, resistor_law(), n_in=5, n_out=5)

def test_make_clamp_maps_nodes_to_values():
    net = lattice_network(3, 3, resistor_law())
    clamp = make_clamp(net, {0: 1.0, 8: 0.0})
    assert clamp[0] == 1.0 and clamp[8] == 0.0
```

- [ ] **Step 2: Run → FAIL.**
- [ ] **Step 3: Implement** per Transformation.
- [ ] **Step 4: Run → PASS.**
- [ ] **Step 5: Commit** (`promote(01): network.py — Network carries weights; grid→lattice; make_clamp`).

---

### Task 3: `solver.py` — the `relax` equilibrium seam

**Files:**
- Modify: `commons/solver.py`
- Test: `commons/tests/test_solver.py` (un-skip; keystone checks already documented in the file)
- Read for port: `../01-coupled-learning-networks/solver.py` (full: `assemble_laplacian`, `solve_batched`, `relax`)

**Interfaces:**
- Consumes: `network.Network` (Task 2), `constitutive.ConstitutiveLaw` (Task 1).
- Produces: `assemble_laplacian(edges, V, conductance_fn)`; `solve_batched(edges, node_volts, floating, law, *, max_iter=60, tol=1e-11)`; `relax(network, clamp, **kw)`.

**Transformation:** 01's `relax(n_nodes, edges, clamp, phi=_ones, dphi=_zeros, **kw)` takes `n_nodes/edges/phi/dphi` explicitly. Generalize to `relax(network, clamp)`: pull `n_nodes`, `edges`, `weights`, `law` off `network`; pass `law.conductance`/`law.dconductance` where 01 passed `phi`/`dphi`; thread `network.weights` into the Laplacian assembly (01's `weight_fn` becomes `lambda dv: law.conductance(dv, weights)`). `solve_batched` takes the `law` object instead of bare `phi/dphi`. Keep the batched single-factorization-for-linear-law behavior intact.

- [ ] **Step 1: Write the failing test** — delete skip; implement the documented keystones (hand-solved divider midpoint, linear→single solve, all-clamped returns clamps, symmetric Laplacian). Example:

```python
import numpy as np
from constitutive import resistor_law
from network import lattice_network, make_clamp
from solver import relax

def test_series_divider_midpoint():
    # 3 nodes in series, equal weights, clamp ends 1.0 and 0.0 -> midpoint 0.5
    from network import Network
    net = Network(n_nodes=3, edges=np.array([[0,1],[1,2]]), weights=np.array([1.0,1.0]),
                  law=resistor_law(), inputs=[0], outputs=[2])
    V = relax(net, {0: 1.0, 2: 0.0})
    assert np.isclose(V[1], 0.5)

def test_all_clamped_returns_clamps():
    from network import Network
    net = Network(3, np.array([[0,1],[1,2]]), np.array([1.0,1.0]), resistor_law(), [0], [2])
    V = relax(net, {0: 1.0, 1: 0.3, 2: 0.0})
    assert np.isclose(V[0],1.0) and np.isclose(V[1],0.3) and np.isclose(V[2],0.0)
```

- [ ] **Step 2: Run → FAIL.**
- [ ] **Step 3: Implement** the generalized `relax`/`solve_batched`/`assemble_laplacian` (port 01's math).
- [ ] **Step 4: Run → PASS.**
- [ ] **Step 5: Commit** (`promote(01): solver.py — relax(network, clamp) seam reads weights/law off Network`).

---

### Task 4: `audit.py` — the provenance hook

**Files:**
- Modify: `commons/audit.py`
- Test: `commons/tests/test_audit.py` (un-skip)
- Read for port: `../01-coupled-learning-networks/audit.py` (full: `AuditLog`)

**Interfaces:**
- Consumes: nothing.
- Produces: `Auditor` with `record(source, n_updates=1)`, `breakdown() -> dict`, `assert_all_physics_local()`; constants `PHYSICS_LOCAL`, `OFFLINE_GRADIENT`.

**Transformation (Tier 2):** rename 01's `AuditLog`→`Auditor`, `summary`→`breakdown`, `assert_physics_local`→`assert_all_physics_local`, `record(provenance, n=1)`→`record(source, n_updates=1)`. Behavior identical (count by source; assert raises if any non-physics-local). This is the **gradient-source axis only** — add a module docstring note: `# RECONCILE(00-agent): one-axis; ledger audit-is-two-axis wants 04's (source × write-mechanism) recorder.`

```python
class Auditor:
    def __init__(self):
        self._counts = {}
    def record(self, source, n_updates=1):
        self._counts[source] = self._counts.get(source, 0) + n_updates
    def breakdown(self):
        return dict(self._counts)
    def assert_all_physics_local(self):
        bad = {s: c for s, c in self._counts.items() if s != PHYSICS_LOCAL}
        if bad:
            raise AssertionError(f"non-physics-local updates: {bad}")
```

- [ ] **Step 1: Write the failing test** — delete skip; write:

```python
import pytest
from audit import Auditor, PHYSICS_LOCAL, OFFLINE_GRADIENT

def test_breakdown_counts_by_source():
    a = Auditor(); a.record(PHYSICS_LOCAL, 5); a.record(OFFLINE_GRADIENT, 2)
    assert a.breakdown() == {PHYSICS_LOCAL: 5, OFFLINE_GRADIENT: 2}

def test_assert_all_physics_local_passes_and_fails():
    a = Auditor(); a.record(PHYSICS_LOCAL, 3); a.assert_all_physics_local()  # no raise
    a.record(OFFLINE_GRADIENT, 1)
    with pytest.raises(AssertionError):
        a.assert_all_physics_local()
```

- [ ] **Step 2: Run → FAIL.** **Step 3: Implement** (above). **Step 4: Run → PASS.**
- [ ] **Step 5: Commit** (`promote(01): audit.py — one-axis Auditor (Tier 2, flagged for two-axis reconcile)`).

---

### Task 5: `tasks.py` — task family + verdict (Tier 2 slice)

**Files:**
- Modify: `commons/tasks.py`
- Test: `commons/tests/test_tasks.py` (un-skip, partial)
- Read for port: `../01-coupled-learning-networks/tasks.py` (full)

**Interfaces:**
- Consumes: `network` (for task construction/sizing).
- Produces: `Task`; `task_error(outputs, targets)`; `regression_task(...)`; `allostery_task(...)`; `verdict(local_error, baseline_error, sign_match, rho, ...)`; additive `parity3_mech_task(...)`, `two_sided_separation(r, y)`, `verdict_b(...)`.

**Transformation (Tier 2):** port 01's versions **verbatim in behavior**. Note two deliberate divergences from the stub signatures, kept for internal consistency and flagged:
- stub `task_error(network, task)` vs 01 `task_error(outputs, targets)` → **keep 01's** (`outputs, targets`); add `# RECONCILE(00-agent): stub signature was (network, task).`
- stub `verdict(..., alignment, ...)` vs 01 `verdict(..., sign_match, rho, ...)` → **keep 01's** explicit `sign_match, rho`; flag likewise.
- `two_sided_separation` carries the empty-class guard 01 added (returns `-inf`). Add `# RECONCILE(00-agent): confirm equivalence to self-assembly canonical two-sided separation/verdict.`

- [ ] **Step 1: Write the failing test** — delete skip; port 01's `test_tasks` assertions. Include the two-sided separation sign test (positive when separable, negative on overlap) and a `verdict` PASS/FORECLOSE/AMBIGUOUS table. Any assertion needing self-assembly's canonical form → mark that single test `@pytest.mark.skip(reason="RECONCILE(00-agent): vs self-assembly canonical separation")`.
- [ ] **Step 2: Run → FAIL. Step 3: Implement (port). Step 4: Run → PASS** (skipped reconcile-tests reported as skipped).
- [ ] **Step 5: Commit** (`promote(01): tasks.py — task family + two-sided verdict/verdict_b (Tier 2)`).

---

### Task 6: `baselines.py` — offline adjoint controls (Tier 2 slice)

**Files:**
- Modify: `commons/baselines.py`
- Test: `commons/tests/test_baselines.py` (un-skip, partial)
- Read for port: `../01-coupled-learning-networks/baselines.py` (full) and 01's `tests/test_baselines.py` (for the FD cross-check helper).

**Interfaces:**
- Consumes: `network`, `solver`, `tasks`, `audit`.
- Produces: `adjoint_gradient(network, task)`; `finite_difference_gradient(network, task, *, eps=1e-6)`; `offline_train(network, task, *, epochs, lr, p_min, p_max, audit=None)`; `gradient_alignment(delta_local, neg_grad)`; additive `mech_adjoint_gradient(...)`, `gd_baseline_mech(...)`.

**Transformation (Tier 2):** `gd_baseline`→`offline_train` (weights read/mutate via `network.weights`; tag `OFFLINE_GRADIENT` when `audit` given). `adjoint_gradient(net, g, task)`→`adjoint_gradient(network, task)` (weights from network). **Promote `finite_difference_gradient` into the module** (01 keeps it in tests) so the keystone cross-check is a first-class commons asset. Keep `gradient_alignment` returning `{sign_match, rho, cosine}`. Add the elastic adjoints verbatim. Flag: `# RECONCILE(00-agent): merge 02's two-ceiling (representability vs learnability) ceilings.py.`

- [ ] **Step 1: Write the failing test** — delete skip; port 01's keystone: **adjoint vs finite-difference** agreement (`max err < 1e-6`) for the scalar resistor, and the **mechanical IFT adjoint vs central-difference** for both `k` and `ℓ` (use `d=0.1` per 01's finding that alternating-sign patterns crash at `d=0.3`). Example skeleton:

```python
import numpy as np
from constitutive import resistor_law
from network import lattice_network
from tasks import regression_task
from baselines import adjoint_gradient, finite_difference_gradient

def test_adjoint_matches_finite_difference():
    net = lattice_network(3, 3, resistor_law())
    task = regression_task()
    g_adj = adjoint_gradient(net, task)
    g_fd  = finite_difference_gradient(net, task, eps=1e-6)
    assert np.max(np.abs(g_adj - g_fd)) < 1e-6
```

- [ ] **Step 2: Run → FAIL. Step 3: Implement (port). Step 4: Run → PASS.**
- [ ] **Step 5: Commit** (`promote(01): baselines.py — adjoint+FD+offline_train+alignment, elastic adjoints (Tier 2)`).

---

### Task 7: `coupled_learning.py` — the two-phase rule (the keystone)

**Files:**
- Modify: `commons/coupled_learning.py`
- Test: `commons/tests/test_coupled_learning.py` (un-skip)
- Read for port: `../01-coupled-learning-networks/coupled_learning.py` (full) and 01's `tests/test_coupled_learning.py` (keystone β-sweep).

**Interfaces:**
- Consumes: `solver.relax`, `constitutive.edge_state`, `network.Network`, `tasks` (a task to train), `baselines.adjoint_gradient` + `gradient_alignment` (keystone), `audit.Auditor`.
- Produces: `free_phase(network, inputs) -> (state, out)`; `nudged_phase(network, inputs, target, beta, free_out=None) -> state`; `local_update(network, free_state, nudged_state, *, eta, beta, audit=None) -> Δw`; `train(network, task, *, epochs, eta, beta, p_min, p_max, audit=None)`.

**Transformation:** drop explicit `g/params/law` (now on `network`). Replace 01's inline edge-power (`edge_drops` + `params*drop**2`) with `constitutive.edge_state(dv, network.weights, network.law)` so the rule reads the edge observable **only** through the seam. `local_update` returns Δw and tags `audit.record(PHYSICS_LOCAL, n_edges)` when `audit` given. `train` mutates `network.weights` (clip to `[p_min, p_max]`).

- [ ] **Step 1: Write the failing test** — delete skip; port the four keystones:
  1. `test_training_reduces_error` — `train` on `regression_task` lowers `task_error`.
  2. `test_local_update_aligns_with_true_gradient_as_beta_shrinks` — over `β ∈ {5,1,0.1,0.01,0.002}`, `gradient_alignment(Δw_local, −adjoint_gradient)` → `rho→1`, and at the smallest β `sign_match == 1.0`.
  3. `test_zero_nudge_zero_update` — β-control: nudge 0 ⇒ Δw ≈ 0 (the miracle-test control).
  4. `test_headline_run_is_100pct_physics_local` — after `train(..., audit=Auditor())`, `audit.assert_all_physics_local()` passes and `breakdown()` is `{PHYSICS_LOCAL: N}`.

```python
def test_local_update_aligns_as_beta_shrinks():
    import numpy as np
    from constitutive import resistor_law
    from network import lattice_network
    from tasks import regression_task
    from baselines import adjoint_gradient, gradient_alignment
    from coupled_learning import free_phase, nudged_phase, local_update
    net = lattice_network(3,3, resistor_law()); task = regression_task()
    neg_grad = -adjoint_gradient(net, task)
    rhos = []
    for beta in (5.0, 1.0, 0.1, 0.01, 0.002):
        # accumulate Δw over the task's patterns at this β (port 01's loop)
        dW = ...  # per 01 test
        rhos.append(gradient_alignment(dW, neg_grad)["rho"])
    assert rhos[-1] > 0.999 and rhos[-1] >= rhos[0]
```

- [ ] **Step 2: Run → FAIL. Step 3: Implement (port + edge_state seam). Step 4: Run → PASS** (ρ→1, sign-match 1.0; if any number drifts from 01's table, note it for `PROMOTION-01.md`).
- [ ] **Step 5: Commit** (`promote(01): coupled_learning.py — two-phase rule via edge_state seam; keystone reproduces`).

---

### Task 8: `spring_network.py` — vector elastic substrate (NEW)

**Files:**
- Create: `commons/spring_network.py`
- Create: `commons/tests/test_spring_network.py`
- Read for port: `../01-coupled-learning-networks/spring_network.py` (full) and 01's `tests/test_spring_network.py`.

**Interfaces:**
- Consumes: nothing (numpy only).
- Produces: `m, dm, d2m`; `SpringNetwork`; `dof, default_rest_lengths, bond_extensions, energy, forces, tangent_stiffness, triangulated_lattice` (signatures unchanged from 01).

**Transformation:** near-verbatim copy; adjust only imports to bare-name. This is the vector constitutive law (no `constitutive.py` dependency — keep 01's self-contained form).

- [ ] **Step 1: Write the failing test** — create the file; port 01's FD checks: `forces == -∂energy/∂x` and `tangent_stiffness == ∂²energy/∂x²` via finite differences, for **symmetric (`α=1`) and asymmetric `α`**; plus lattice rigidity (`H_ff` full-rank after pinning).
- [ ] **Step 2: Run → FAIL** (module/import missing). **Step 3: Implement (copy+adapt). Step 4: Run → PASS.**
- [ ] **Step 5: Commit** (`promote(01): spring_network.py (NEW) — vector elastic substrate, FD-checked`).

---

### Task 9: `mechanical_solver.py` — vector `relax` (NEW)

**Files:**
- Create: `commons/mechanical_solver.py`
- Create: `commons/tests/test_mechanical_solver.py`
- Read for port: `../01-coupled-learning-networks/mechanical_solver.py` + 01's test.

**Interfaces:**
- Consumes: `spring_network` (Task 8).
- Produces: `relax_mech(net, k, l, clamp, x_init=None, max_iter=100, tol=1e-8)`; `basin_jump(x_free, x_nudged, expected, factor=10.0)`.

**Transformation:** near-verbatim. **Preserve the line-search for-else `RuntimeError` exhaustion guard** (01 fix abdf542) and `tol=1e-8` (the 1e-9 floor regression). Crash-tolerance is intentional — keep the narrow `RuntimeError` semantics.

- [ ] **Step 1: Write the failing test** — port: `relax_mech` reaches equilibrium on a small pinned lattice (residual `< tol`); `basin_jump` flags a snap-through. **Step 2: FAIL. Step 3: Implement. Step 4: PASS.**
- [ ] **Step 5: Commit** (`promote(01): mechanical_solver.py (NEW) — damped-Newton relax + line-search guard`).

---

### Task 10: `mechanical_learning.py` — the mechanical two-phase rule (NEW; mechanical keystone)

**Files:**
- Create: `commons/mechanical_learning.py`
- Create: `commons/tests/test_mechanical_learning.py`
- Read for port: `../01-coupled-learning-networks/mechanical_learning.py` + 01's test.

**Interfaces:**
- Consumes: `spring_network`, `mechanical_solver`, `tasks.parity3_mech_task`, `baselines.mech_adjoint_gradient` + `gradient_alignment`, `audit.Auditor`.
- Produces: `_input_clamp, readout, free_phase_mech, nudged_phase_mech, local_update_mech, train_mech` (signatures unchanged from 01).

**Transformation:** near-verbatim. Keep: warm-started nudged phase (no cold-restart fallback — regression 0a49333), per-pattern `except RuntimeError` counting instability into `jump_rate`, weight clips `k∈[1e-2,1e2] ℓ∈[0.1,5]`.

- [ ] **Step 1: Write the failing test** — port the **mechanical keystone**: `local_update_mech` aligns with `−mech_adjoint_gradient` as β→0 (`ρ→1`, `sign_match→1`) at `d=0.1`; and `train_mech(..., audit=Auditor())` → `assert_all_physics_local()` passes. (Use a single/small directional task per 01's finding that `eta=2.0` destabilizes tiny tasks; reproduce 01's working test config.)
- [ ] **Step 2: FAIL. Step 3: Implement. Step 4: PASS** (note any drift for `PROMOTION-01.md`).
- [ ] **Step 5: Commit** (`promote(01): mechanical_learning.py (NEW) — mechanical keystone reproduces, 100% physics-local`).

---

### Task 11: Provenance + handoff doc

**Files:**
- Modify: `commons/README.md` (the "Ported by" table)
- Create: `PROMOTION-01.md` (00 repo root)

**Interfaces:** Consumes: the completed branch state. Produces: the review artifacts the 00 agent reads.

- [ ] **Step 1:** Update `commons/README.md`: for each promoted module set `Ported by` = `01 @cc8d8be` (Tier 1) or `01 @cc8d8be — PROVISIONAL, see PROMOTION-01.md` (Tier 2: audit/baselines/tasks). Add three new rows for `spring_network.py`, `mechanical_solver.py`, `mechanical_learning.py` (elastic extension, `Ported by: 01`). Leave `harness.py` as stub.
- [ ] **Step 2:** Write `PROMOTION-01.md` containing: (a) Tier 1 / Tier 2 / deferred inventory; (b) the **open curation questions** verbatim from spec §6; (c) any **numeric drift** noted in Tasks 7/10 (or "none — keystones reproduced exactly"); (d) the **suggested `BULLETIN.md` delta** (NOT applied) — e.g. mark 01's coupled-learning modules promoted to `commons/`, note Tier-2 reconciles outstanding; (e) **verification commands** (below); (f) explicit statement: branch is local-only, master/BULLETIN/remote untouched.
- [ ] **Step 3: Commit** (`promote(01): provenance table + PROMOTION-01 handoff for 00-agent review`).

---

### Task 12: Report-back pointer + acceptance verification

**Files:**
- Modify (in **01**): append a dated line to a harvest-discoverable note, e.g. `../01-coupled-learning-networks/docs/superpowers/specs/2026-06-19-experiment-b-findings.md` **or** a new `../01-coupled-learning-networks/DEVLOG.md` — a one-liner: "2026-06-20: coupled-learning + elastic harness promoted to commons (`00` branch `promote/01-coupled-learning`); awaiting 00-agent review." (This is the only write into 01.)

**Interfaces:** Consumes: everything. Produces: the acceptance gate + report-back signal.

- [ ] **Step 1: Full-suite acceptance** — in 00: `python -m pytest -q`. Expected: Tier-1 + elastic + Tier-2-slice tests **pass**; `harness` test + any `# RECONCILE` tests **skipped**; `harvest/` green. Record the pass/skip counts.
- [ ] **Step 2: Keystone confirmation** — confirm Task 7 and Task 10 keystone numbers match 01 (sign-match→1, ρ→1; audit 100% physics-local). Any drift already captured in `PROMOTION-01.md`.
- [ ] **Step 3: Branch hygiene** — `git -C 00 log --oneline master..promote/01-coupled-learning` shows only this sweep's commits; `git -C 00 status` clean; confirm **not pushed** (`git -C 00 branch -vv` shows no upstream) and `master`/`BULLETIN.md` untouched.
- [ ] **Step 4:** Commit the 01 pointer **in the 01 repo** (msg: `docs: note commons promotion of coupled-learning harness (00 review pending)` + trailer). (01 commit is in-repo, not pushed.)
- [ ] **Step 5:** Final report to the user: branch ready for the resident 00 agent; summarize Tier 1/2, drift (if any), and the open curation questions.

---

## Self-Review

**Spec coverage:** §2 tension → two-tier structure across Tasks 1–10. §3 Tier 1 → Tasks 1,2,3,7 + elastic 8,9,10; Tier 2 → Tasks 4,5,6 (flagged); deferred `harness` → untouched (stated). §4 handoff (branch/README/PROMOTION-01) → Tasks 11; §5 report-back → Task 12. §6 curation questions → Task 11 Step 2(b). §7 acceptance → Task 12 Steps 1–3. §8 non-goals → Global Constraints + Task 12 Step 3. ✔ All spec sections map to tasks.

**Placeholder scan:** Task 7's test skeleton has a `dW = ...  # per 01 test` — this is an explicit "port 01's accumulation loop" directive, not a gap (the source is named). All other steps name exact files/signatures. No `TBD`/`TODO`/"add error handling".

**Type consistency:** signatures in every task's Produces block match the Target API table; weight-on-`Network` transformation applied uniformly (Tasks 2,3,6,7). `Auditor`/`record`/`breakdown`/`assert_all_physics_local` consistent (Tasks 4,7,10). `gradient_alignment(...)["rho"]` / `["sign_match"]` consistent (Tasks 6,7,10).

---
