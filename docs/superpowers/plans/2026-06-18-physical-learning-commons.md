# Physical-Learning Commons Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Reshape the existing `00-shared-harness` repo from a code-only harness into the portfolio **commons** — a code commons + a knowledge commons + a lean harvest tool — joined by a human-triggered synergy loop.

**Architecture:** Three pillars in one repo. `commons/` holds the substrate-agnostic harness (the 8 already-scaffolded modules, moved unchanged; consumed by *port*, populated by *promotion*). `synthesis/` holds hand-curated knowledge docs (lessons ledger, verdict registry, pattern catalog, glossary, hypotheses). `harvest/` holds one lean tool that scans the co-located sibling repos for promotion candidates. `BULLETIN.md` is the advertise-down digest siblings read at session start. The only genuinely new code is `harvest/harvest.py`.

**Tech Stack:** Python 3, numpy, scipy, pytest. No new dependencies. Standard library only for the harvest tool (`os`, `json`).

## Global Constraints

- House code pattern: small focused modules; functions return data/numbers; runnable modules have a `main()` that prints a table + dumps JSON; one pytest module per source module.
- Reuse discipline: **port, don't import** — `commons/` code is copied + adapted by siblings, never cross-repo-imported.
- `commons/` modules stay interface **stubs** (raise `NotImplementedError`); they are filled by *promotion from a sibling*, not implemented ahead of the siblings. Their tests stay module-level `pytest.skip`.
- Observation is kept separate from interpretation in all `synthesis/` docs.
- GitHub repo is **private**; commits end with the `Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>` trailer.
- Tests must be deterministic — no reliance on the real `F:\` layout; use `tmp_path` fixtures.

---

### Task 1: Restructure into three pillars

**Files:**
- Create: `commons/` and `commons/tests/` (directories)
- Move: the 8 root modules → `commons/`; the 8 `tests/test_*.py` → `commons/tests/`
- Create: `commons/README.md`
- Modify: `conftest.py` (repo root)

**Interfaces:**
- Consumes: nothing (first task).
- Produces: the `commons/` pillar; a `conftest.py` that puts `commons/` and `harvest/` on `sys.path` so flat modules (`import solver`, `import harvest`) resolve under pytest.

- [ ] **Step 1: Create pillar directories and move the harness in (preserving git history)**

Run (from repo root, Git Bash):
```bash
mkdir -p commons/tests
git mv constitutive.py network.py solver.py coupled_learning.py tasks.py baselines.py audit.py harness.py commons/
git mv tests/test_constitutive.py tests/test_network.py tests/test_solver.py tests/test_coupled_learning.py tests/test_tasks.py tests/test_baselines.py tests/test_audit.py tests/test_harness.py commons/tests/
```
(The now-empty `tests/` directory disappears — git does not track empty dirs.)

- [ ] **Step 2: Rewrite `conftest.py` to expose both code pillars**

Replace the entire contents of `conftest.py` with:
```python
# Ensures each code pillar is importable so tests can import the flat modules
# (commons/solver.py, harvest/harvest.py, ...) regardless of pytest's import mode.
import os
import sys

_ROOT = os.path.dirname(__file__)
for _pillar in ("commons", "harvest"):
    _path = os.path.join(_ROOT, _pillar)
    if _path not in sys.path:
        sys.path.insert(0, _path)
```
(Listing `harvest` before it exists is harmless — a missing path on `sys.path` is ignored at import time.)

- [ ] **Step 3: Create `commons/README.md`**

Create `commons/README.md` with:
```markdown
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
```

- [ ] **Step 4: Verify the suite still collects green after the move**

Run: `python -m pytest -q`
Expected: `8 skipped` (the moved `commons/tests/test_*.py` still skip at module level).

- [ ] **Step 5: Commit**

```bash
git add -A
git commit -m "Restructure into commons/ pillar

Move the 8 harness modules + tests into commons/ (no code change); add
commons/README.md (port guide + provenance table); update conftest.py to put
commons/ and harvest/ on sys.path.

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>"
```

---

### Task 2: Harvest tool — repo discovery + per-repo scan

**Files:**
- Create: `harvest/harvest.py`
- Create: `harvest/tests/test_harvest.py`

**Interfaces:**
- Consumes: nothing from earlier tasks (pure stdlib).
- Produces:
  - `sibling_repos(commons_dir: str) -> list[str]` — absolute paths of sibling repos to harvest (other dirs in the portfolio folder, excluding the commons itself and skip-dirs, plus `../self-assembly`).
  - `scan_repo(repo_dir: str) -> dict` — `{"docs": [rel,...], "modules": [rel,...]}`, sorted; `docs` = `.md` files whose name contains a marker (`findings`/`devlog`/`design`) or whose parent dir is `specs`/`plans`; `modules` = top-level `.py` excluding `conftest.py` and `test_*`.
  - Module constants `_DOC_MARKERS`, `_DOC_DIRS`, `_SKIP`.

- [ ] **Step 1: Write the failing tests for discovery + scan**

Create `harvest/tests/test_harvest.py`:
```python
import os

import harvest


def _make_repo(base, name, files):
    """Create a repo dir `name` under `base` containing the given relative files."""
    root = os.path.join(base, name)
    for rel, body in files.items():
        full = os.path.join(root, *rel.split("/"))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(body)
    return root


def test_sibling_repos_excludes_self_and_includes_self_assembly(tmp_path):
    sci = tmp_path / "science-projects"
    portfolio = sci / "physical-learning-substrates"
    for n in ("00-commons", "01-foo", "02-bar"):
        (portfolio / n).mkdir(parents=True)
    (sci / "self-assembly").mkdir(parents=True)

    repos = harvest.sibling_repos(str(portfolio / "00-commons"))
    names = [os.path.basename(r) for r in repos]
    assert names == ["01-foo", "02-bar", "self-assembly"]


def test_scan_repo_categorizes_docs_and_modules(tmp_path):
    files = {
        "solver.py": "x = 1\n",
        "conftest.py": "\n",
        "tests/test_solver.py": "\n",
        "docs/superpowers/specs/2026-01-01-foo-design.md": "# design\n",
        "DEVLOG.md": "# devlog\n",
        "README.md": "# readme\n",
    }
    repo = _make_repo(str(tmp_path), "01-foo", files)
    result = harvest.scan_repo(repo)
    assert result["modules"] == ["solver.py"]
    assert os.path.join("docs", "superpowers", "specs", "2026-01-01-foo-design.md") in result["docs"]
    assert "DEVLOG.md" in result["docs"]
    assert "README.md" not in result["docs"]


def test_scan_repo_ignores_skip_dirs(tmp_path):
    files = {
        "stage2_solver.py": "\n",
        ".git/objects/findings.md": "# not real\n",
        "__pycache__/cache.py": "\n",
    }
    repo = _make_repo(str(tmp_path), "self-assembly", files)
    result = harvest.scan_repo(repo)
    assert result["modules"] == ["stage2_solver.py"]
    assert result["docs"] == []
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `python -m pytest harvest/tests/test_harvest.py -q`
Expected: FAIL — `ModuleNotFoundError: No module named 'harvest'`.

- [ ] **Step 3: Write `harvest/harvest.py` (discovery + scan)**

Create `harvest/harvest.py`:
```python
"""Harvest — scan the co-located sibling projects for promotion candidates.

The 'harvest-up' half of the commons synergy loop (see
docs/superpowers/specs/2026-06-18-meta-project-design.md, section 4). Given the
sibling project repositories, surface the files worth a human's attention when
deciding what to promote into the commons:

  * docs    — findings / spec / plan / DEVLOG / design markdown (where lessons live)
  * modules — top-level Python modules (candidate reusable code)

It surfaces candidates and makes NO judgment about what to promote; that is the
curate step (human + agent). Output: a table on stdout + harvest_results.json.

House pattern: functions return data; main() prints a table and dumps JSON.
"""
from __future__ import annotations

import json
import os

# Substrings in a .md filename that flag a lesson-bearing document.
_DOC_MARKERS = ("findings", "devlog", "design")
# A .md file whose immediate parent directory is one of these is lesson-bearing.
_DOC_DIRS = ("specs", "plans")
# Directories never worth scanning / never a sibling repo.
_SKIP = {".git", "__pycache__", ".pytest_cache", ".venv", "venv", "env", ".idea", ".vscode"}


def sibling_repos(commons_dir):
    """Default list of sibling repo paths to harvest, relative to the commons.

    Siblings are the other project dirs in the commons's parent (the portfolio
    folder), excluding the commons itself and skip-dirs, plus the self-assembly
    parent line one level up. Missing paths are omitted.
    """
    commons_dir = os.path.abspath(commons_dir)
    portfolio = os.path.dirname(commons_dir)
    repos = []
    for name in sorted(os.listdir(portfolio)):
        path = os.path.join(portfolio, name)
        if os.path.isdir(path) and path != commons_dir and name not in _SKIP:
            repos.append(path)
    self_assembly = os.path.join(os.path.dirname(portfolio), "self-assembly")
    if os.path.isdir(self_assembly):
        repos.append(self_assembly)
    return repos


def scan_repo(repo_dir):
    """Categorize a repo's files into lesson-bearing docs and top-level modules."""
    repo_dir = os.path.abspath(repo_dir)
    docs, modules = [], []
    for dirpath, dirnames, filenames in os.walk(repo_dir):
        dirnames[:] = [d for d in dirnames if d not in _SKIP]
        parent = os.path.basename(dirpath)
        for fn in filenames:
            rel = os.path.relpath(os.path.join(dirpath, fn), repo_dir)
            low = fn.lower()
            if low.endswith(".md"):
                if any(m in low for m in _DOC_MARKERS) or parent in _DOC_DIRS:
                    docs.append(rel)
            elif low.endswith(".py") and dirpath == repo_dir:
                if fn != "conftest.py" and not low.startswith("test_"):
                    modules.append(rel)
    return {"docs": sorted(docs), "modules": sorted(modules)}
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `python -m pytest harvest/tests/test_harvest.py -q`
Expected: PASS (3 passed).

- [ ] **Step 5: Commit**

```bash
git add harvest/harvest.py harvest/tests/test_harvest.py
git commit -m "Add harvest tool: sibling discovery + per-repo scan

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>"
```

---

### Task 3: Harvest tool — aggregation, report, CLI

**Files:**
- Modify: `harvest/harvest.py` (append functions)
- Modify: `harvest/tests/test_harvest.py` (append tests)

**Interfaces:**
- Consumes: `scan_repo`, `sibling_repos` from Task 2.
- Produces:
  - `harvest(repos: list[str]) -> dict` — `{repo_basename: scan_repo(repo)}`.
  - `format_report(report: dict) -> str` — a plain-text table with a row per repo (`repo`, `docs` count, `modules` count).
  - `main() -> None` — computes the commons dir from `__file__`, harvests the default siblings, prints the table, writes `harvest_results.json` at the repo root.

- [ ] **Step 1: Write the failing tests for aggregation + report**

Append to `harvest/tests/test_harvest.py`:
```python
def test_harvest_aggregates(tmp_path):
    a = _make_repo(str(tmp_path), "01-foo", {"solver.py": "\n"})
    b = _make_repo(str(tmp_path), "02-bar", {"DEVLOG.md": "\n"})
    report = harvest.harvest([a, b])
    assert set(report) == {"01-foo", "02-bar"}
    assert report["01-foo"]["modules"] == ["solver.py"]
    assert report["02-bar"]["docs"] == ["DEVLOG.md"]


def test_format_report_lists_repos_and_counts():
    report = {"01-foo": {"docs": [], "modules": ["solver.py"]}}
    text = harvest.format_report(report)
    assert "01-foo" in text
    assert "1" in text  # one module
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `python -m pytest harvest/tests/test_harvest.py -q`
Expected: FAIL — `AttributeError: module 'harvest' has no attribute 'harvest'`.

- [ ] **Step 3: Append the aggregation, report, and CLI code**

Append to `harvest/harvest.py`:
```python
def harvest(repos):
    """Scan each repo; return {repo_basename: scan_repo(repo)}."""
    return {os.path.basename(os.path.abspath(r)): scan_repo(r) for r in repos}


def format_report(report):
    """Render the harvest report as a plain-text table."""
    lines = [f"{'repo':<34}{'docs':>5}{'modules':>9}", "-" * 48]
    for name in sorted(report):
        r = report[name]
        lines.append(f"{name:<34}{len(r['docs']):>5}{len(r['modules']):>9}")
    return "\n".join(lines)


def main():
    commons_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    repos = sibling_repos(commons_dir)
    report = harvest(repos)
    print(format_report(report))
    out = os.path.join(commons_dir, "harvest_results.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `python -m pytest harvest/tests/test_harvest.py -q`
Expected: PASS (5 passed).

- [ ] **Step 5: Smoke-test the CLI against the real portfolio**

Run: `python harvest/harvest.py`
Expected: a table listing the real sibling repos (`01-coupled-learning-networks`, ... and `self-assembly`) with doc/module counts, then `wrote .../harvest_results.json`. (`harvest_results.json` is already git-ignored by `*_results.json`.)

- [ ] **Step 6: Commit**

```bash
git add harvest/harvest.py harvest/tests/test_harvest.py
git commit -m "Harvest tool: aggregation, report table, and CLI main()

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>"
```

---

### Task 4: Seed the knowledge commons (synthesis/)

**Files:**
- Create: `synthesis/README.md`, `synthesis/lessons-ledger.md`, `synthesis/verdict-registry.md`, `synthesis/pattern-catalog.md`, `synthesis/glossary.md`, `synthesis/hypotheses.md`

**Interfaces:**
- Consumes: nothing (documentation).
- Produces: the knowledge-commons pillar, seeded with the lessons/patterns/verdicts already identified. No tests (docs).

- [ ] **Step 1: Create `synthesis/README.md`**
```markdown
# Knowledge Commons

The living, hand-curated synthesis of cross-project lessons. Updated during a
**sweep** (see `../docs/superpowers/specs/2026-06-18-meta-project-design.md`).

| Doc | Purpose |
|---|---|
| `lessons-ledger.md` | Record + adapt: each cross-project lesson, its source, and per-substrate translations |
| `verdict-registry.md` | The scoreboard: every project's pre-registered verdicts and their resolution |
| `pattern-catalog.md` | Recurring mechanisms abstracted across substrates |
| `glossary.md` | Shared vocabulary so all six repos use terms identically |
| `hypotheses.md` | Cross-project open questions the commons is positioned to spot |

**Discipline:** keep *Observed* separate from *Interpretation*. A clean "no" is a
valid result — record foreclosures as carefully as passes.
```

- [ ] **Step 2: Create `synthesis/lessons-ledger.md` (with the noise-as-resource seed entry)**
```markdown
# Lessons Ledger

Each entry records one cross-project lesson. Keep **Observed** (raw finding) apart
from **Interpretation** (what it means). **Adaptations** translate the lesson into
the other substrates.

---

## noise-as-resource

- **Source:** `self-assembly` — device-ablation analysis (`device_ablation.py`,
  phase-2 findings).
- **Observed:** read/measurement noise did not monotonically degrade the dual-role
  network; within a band it improved generalization (regularized).
- **Interpretation:** stochasticity can be a *resource* for learning, not only a
  defect to be minimized.
- **Adaptations:**
  - `03 energy-based-ising` — noise is first-class: p-bits and Boltzmann sampling
    *use* it; anneal schedules trade exploration for exploitation.
  - `02 memristive-crossbar` — test whether read noise helps or binds the in-situ
    update before treating it purely as a non-ideality.
  - `05 chemical-reaction-network` — open question: does reaction stochasticity
    (low copy number) play the same regularizing role?
- **Links:** [[pattern-catalog#noise-as-resource]]
```

- [ ] **Step 3: Create `synthesis/verdict-registry.md`**
```markdown
# Verdict Registry

The portfolio scoreboard. Each project pre-registers PASS / BOUNDARY / FORECLOSE
conditions; this table tracks them and their resolution. Status is one of
`initializing` / `in-progress` / `PASS` / `BOUNDARY` / `FORECLOSE`.

| Project | Task | PASS condition | BOUNDARY / FORECLOSE condition | Status |
|---|---|---|---|---|
| 01 coupled-learning-networks | allostery + regression | local rule ≤ baseline×(1+tol) AND grad-alignment high as β→0 | learns but misses baseline / can't reduce error locally | initializing |
| 02 memristive-crossbar | parity-3 | differential crossbar + in-situ rule learns above device floor | only with unrealizable device range/linearity | initializing |
| 03 energy-based-ising | parity-3 | relaxation solves parity AND a physical rule learns couplings | computes (hand-set J) but no physical rule learns them | initializing |
| 04 photonic-mzi-mesh | task TBD by its spec | in-situ/medium-driven rule trains; update on-chip-realizable | computes well but training needs CPU gradients | initializing |
| 05 chemical-reaction-network | parity-3 / friendlier | CRN dynamics compute AND a chemical rule adapts rates | computes (hand-set rates) but no chemical rule learns / unreachable dynamics | initializing |

**The recurring distinction:** an offline optimizer finding good weights is
*representability*; a physics-native rule finding them is *learning*. The registry
makes that distinction the portfolio's shared memory.
```

- [ ] **Step 4: Create `synthesis/pattern-catalog.md`**
```markdown
# Pattern Catalog

Recurring mechanisms abstracted across substrates.

## the-audit-question
*Who computes the update?* Every project must state, per weight change, whether the
substrate's own physics produced it (`physics-local`) or a CPU optimizer did
(`offline-gradient`, allowed only as a baseline). See [[glossary#audit-question]].

## two-phase-contrastive-family
One family underlies the learning rules: clamp/observe a free state, perturb toward
a target, update from the *local difference*. Instances: coupled learning (01),
contrastive divergence (03), in-situ adjoint (02/04), chemical feedback (05). All
are equilibrium-propagation-flavored and local.

## maximum-principle-wall
Passive, monotone substrates obey a maximum principle → output monotone in every
input → cannot do parity. **Escape routes:** signed/non-monotone by construction
(03 spins, 04 amplitudes, 05 kinetics); differential pair (02); or demonstrate the
mechanism on a friendly, representable task instead (01).

## noise-as-resource
Stochasticity can aid learning. See the ledger entry [[lessons-ledger#noise-as-resource]].

## port-dont-import
Each project is an independent repo; shared code is copied + adapted with
attribution, never cross-repo-imported. Keeps every project self-contained.
```

- [ ] **Step 5: Create `synthesis/glossary.md`**
```markdown
# Glossary

Canonical definitions so all six repos use terms identically.

- **Dual-role / co-located** — the signal being processed is the same physical
  event that reshapes the processor; compute and weight-update are one.
- **The audit question** — "who computes the update?" If a CPU optimizer does, the
  substrate is a peripheral, not a learner.
- **Physics-local** — a weight change derivable only from quantities physically
  present at the element. **Offline-gradient** — a change from a CPU optimizer
  (allowed only as a baseline).
- **Parity wall / maximum-principle wall** — the foreclosure of parity on passive
  monotone substrates.
- **Representability vs learnability** — can the substrate *express* the target
  (offline optimizer reaches it) vs can a *physical rule* reach it.
- **Free phase / nudged phase** — the two relaxations of the contrastive rule:
  inputs clamped/outputs free, then outputs nudged a small step β toward target.
- **Foreclosure** — a rigorously argued "no"; a valid, cheap result.
```

- [ ] **Step 6: Create `synthesis/hypotheses.md`**
```markdown
# Cross-Project Hypotheses

Open questions the commons is uniquely positioned to spot by seeing all projects at
once. Each should eventually graduate to a project's spec or to the verdict registry.

- **H1 (gradient alignment transfers):** if `01` confirms the local coupled-learning
  update aligns with the true gradient as β→0, the same β→0 limit should predict
  contrastive-divergence behavior in `03`. Test by comparing alignment curves.
- **H2 (noise band is substrate-general):** if `self-assembly`'s regularizing noise
  band reappears in `02` and `03`, "noise-as-resource" is a substrate-general law,
  not an ionic accident.
- **H3 (the two-phase rule needs a unique equilibrium):** substrates with
  multistability (e.g. buckling elastic networks, 01-Experiment-B) may break the
  contrastive difference. Watch for it anywhere relaxation has multiple basins.
```

- [ ] **Step 7: Commit**
```bash
git add synthesis/
git commit -m "Seed the knowledge commons (synthesis/)

Lessons ledger (noise-as-resource seed), verdict registry, pattern catalog,
glossary, cross-project hypotheses.

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>"
```

---

### Task 5: Create the advertise-down bulletin

**Files:**
- Create: `BULLETIN.md` (repo root)

**Interfaces:**
- Consumes: nothing.
- Produces: `BULLETIN.md` — the digest siblings read at session start, plus the ready-to-paste adoption pointer for siblings to wire into their own repos.

- [ ] **Step 1: Create `BULLETIN.md`**
```markdown
# Commons Bulletin

> Sibling agents: **read this at the start of a session.** It lists what the
> physical-learning commons currently offers and what (if anything) your project
> should adopt. Regenerated each sweep.

**Last sweep:** initial (portfolio bootstrapping).

## Available now
- **Knowledge commons** (`synthesis/`) — lessons ledger, verdict registry, pattern
  catalog, glossary, hypotheses. Read the glossary so we share vocabulary.
- **Code commons** (`commons/`) — interface **stubs** only; no implementation has
  been promoted yet. Nothing to port until a sweep fills a module.

## Recommended adoptions
_None yet — the siblings are still initializing, so there is nothing harvested to
promote. This section fills in once a sweep promotes code or a lesson._

## How to wire your repo into the bulletin (one-time, per sibling)
Paste this pointer into your project's `README.md` or session-start notes:

> **Commons:** before starting work, read
> `../00-shared-harness/BULLETIN.md` and `../00-shared-harness/synthesis/glossary.md`.
> Report reusable findings/modules so the commons can harvest them.
```

- [ ] **Step 2: Commit**
```bash
git add BULLETIN.md
git commit -m "Add commons BULLETIN.md (advertise-down digest + adoption pointer)

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>"
```

---

### Task 6: Rewrite the root README around the commons

**Files:**
- Modify: `README.md` (repo root) — full replacement

**Interfaces:**
- Consumes: the pillar structure from Tasks 1–5.
- Produces: a README that frames `00` as the commons (not just the harness).

- [ ] **Step 1: Replace `README.md` with the commons framing**

Replace the entire contents of `README.md` with:
```markdown
# Physical-Learning Commons

The **meta-project** of the physical-learning-substrates portfolio: it *records,
adapts, and synergizes* the common lessons of `01`–`05` and the `self-assembly`
parent line. It is simultaneously a **knowledge commons** and a **code commons**,
joined by a human-triggered synergy loop.

This is project `00`. The portfolio's throughline question — asked of every project
— is **_who computes the update?_** (the substrate's own physics, or a CPU?).

## Three pillars

| Pillar | Path | What it is |
|---|---|---|
| **Code commons** | `commons/` | The substrate-agnostic harness (solver, coupled-learning rule, audit hook). Consumed by *port, not import*; populated by *promotion* from siblings. |
| **Knowledge commons** | `synthesis/` | Living, hand-curated lessons ledger, verdict registry, pattern catalog, glossary, hypotheses. |
| **Harvest tooling** | `harvest/` | A lean scanner that surfaces promotion candidates from the co-located sibling repos. |

`BULLETIN.md` is the advertise-down digest each sibling reads at session start.

## The synergy loop (human-triggered sweeps)

1. **Harvest (up)** — `python harvest/harvest.py` scans the co-located siblings for
   findings docs and candidate modules.
2. **Curate** — a human + agent decide what is a real lesson or reusable asset;
   lessons go to `synthesis/`, code is generalized into `commons/` with provenance.
3. **Advertise (down)** — regenerate `BULLETIN.md`.
4. **Adopt** — each sibling reads the bulletin and *ports* the module or applies the
   lesson.

`00` reads the siblings (they are co-located on disk) but cannot write to them
(separate repos), so adoption is a pull model.

## Status

Portfolio bootstrapping. `synthesis/` is seeded; `commons/` modules are interface
stubs awaiting the first promotion; `harvest/` is functional.

## Running

```bash
pip install -r requirements.txt
python -m pytest -q        # harvest tests pass; commons tests skip (awaiting promotion)
python harvest/harvest.py  # run a harvest sweep (prints a table + writes JSON)
```

## Method discipline

Compute first; foreclosure is a valid outcome; observation kept separate from
interpretation; pre-registered verdicts. See `../README.md` for portfolio
conventions, `SEED.md` for this project's brief, and
`docs/superpowers/specs/` for the design.
```

- [ ] **Step 2: Verify the full suite is green**

Run: `python -m pytest -q`
Expected: `5 passed, 8 skipped` (harvest tests pass; commons stubs skip).

- [ ] **Step 3: Commit**
```bash
git add README.md
git commit -m "Rewrite README around the commons (three pillars + synergy loop)

Co-Authored-By: Claude Opus 4.8 (1M context) <noreply@anthropic.com>"
```

---

### Task 7: Rename the GitHub repo and push

**Files:** none (remote + local git config only).

**Interfaces:**
- Consumes: all prior commits.
- Produces: the repo published at `bshepp/physical-learning-commons`, fully synced.

- [ ] **Step 1: Rename the GitHub repo**

Run: `gh repo rename physical-learning-commons --yes`
Expected: confirms the rename of `bshepp/physical-learning-harness` → `bshepp/physical-learning-commons` and updates the local `origin` remote.

- [ ] **Step 2: Ensure the local remote points at the new name**

Run:
```bash
git remote set-url origin git@github.com:bshepp/physical-learning-commons.git
git remote -v
```
Expected: `origin` shows `physical-learning-commons` (fetch + push).

- [ ] **Step 3: Push all commits**

Run: `git push -u origin master`
Expected: all task commits land on `origin/master`; branch is up to date.

- [ ] **Step 4: Verify the remote state**

Run: `gh repo view bshepp/physical-learning-commons --json name,visibility,defaultBranchRef -q '.name, .visibility, .defaultBranchRef.name'`
Expected: `physical-learning-commons`, `PRIVATE`, `master`.

---

## Self-Review

**1. Spec coverage:**
- §2 identity/rename → Task 7. ✓
- §3 three-pillar structure → Tasks 1 (commons), 4 (synthesis), 2–3 (harvest); README in Task 6. ✓
- §4 synergy loop → harvest tool (Tasks 2–3) + BULLETIN (Task 5) + README documents the loop (Task 6). ✓
- §5 knowledge artifacts (5 docs + schemas + noise-as-resource example) → Task 4. ✓
- §6 code commons populated by promotion (stubs, provenance table) → Task 1 (move + commons/README provenance table). ✓
- §7 integration dependency (paste-in pointer) → Task 5 (BULLETIN adoption pointer). ✓
- §8 testing (harvest tested; commons skipped) → Tasks 2,3 tests; Task 1/6 verify skips. ✓
- §9 cadence (human-triggered) → documented in README (Task 6) + BULLETIN (Task 5). ✓
- §10 migration → Task 1. ✓

**2. Placeholder scan:** No "TBD/TODO" left as work items. (`04`'s "task TBD by its spec" in the verdict registry is *accurate seed content* — that project genuinely has no task yet — not a plan placeholder. The BULLETIN "None yet" is intended live state.)

**3. Type consistency:** `sibling_repos`, `scan_repo`, `harvest`, `format_report`, `main` used consistently across Tasks 2–3 and matched in the Interfaces blocks. `scan_repo` returns `{"docs", "modules"}` everywhere. conftest puts `commons/` + `harvest/` on path, matching the `import harvest` / `import solver` usage.
