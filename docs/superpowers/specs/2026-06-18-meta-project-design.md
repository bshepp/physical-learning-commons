# Design — 00 · The Physical-Learning Commons (meta-project)

**Date:** 2026-06-18
**Status:** DESIGN (approved; next step `writing-plans`).
**Source seed:** `../../../SEED.md` (project 00). Portfolio conventions: `../../../../README.md`.
**Supersedes:** the original `00-shared-harness` framing as a code-only harness. Per direction from the
user, `00` is the portfolio's **meta-project**: it *records, adapts, and synergizes* the common lessons
of `01`–`05` and the `self-assembly` parent line. The substrate-agnostic harness is now **one pillar** of
that larger charter, not the whole project.

> **Addendum (2026-06-21) — the write boundary evolved.** This design framed `00`↔sibling traffic as
> "pull model only" (see §11). In practice two authorized writes emerged: (1) `00` maintains each sibling's
> `CLAUDE.md` "commons" pointer; (2) a sibling contributes *up* via the **promotion-branch handoff** — it
> stages `promote/<NN>-<topic>` + a root `PROMOTION-<NN>.md` in this repo (local, unpushed, never touching
> `master`/`BULLETIN.md`) and the `00` agent reviews → merges (`--no-ff`) → advertises → deletes the branch.
> `01` (coupled-learning harness) and `02` (Stage 3–5 findings) landed this way. The live procedure is in
> `CLAUDE.md` ("the two hard rules" + "the synergy loop"); this spec is preserved as the original design record.

---

## 1. Scope & intent

`00` is the **commons** of the physical-learning-substrates portfolio — simultaneously:

- a **knowledge commons**: a living, hand-curated synthesis of cross-project lessons, verdicts, patterns,
  and vocabulary; and
- a **code commons**: the substrate-agnostic harness (solver / coupled-learning rule / audit hook) plus
  any tooling worth sharing, consumed by **port, not import** (portfolio convention).

The two halves are joined by a **synergy loop**: when a project produces something reusable — a module, a
solver, a finding — `00` pulls it *up*, generalizes/curates it, and **advertises** it *down* to the other
projects. Knowledge commons + code commons therefore naturally produce a third function, **coordination**.

**The charter verbs, made concrete:**
- **Record** — capture each cross-project lesson with its source and provenance.
- **Adapt** — translate a lesson from the substrate that produced it into the others (a finding in one
  becomes a *design lever* in another).
- **Synergize** — realize leverage: shared code (port), shared findings (cross-pollination), and
  cross-project hypotheses the commons is uniquely positioned to spot.

**Build scope (decided):** *lean commons* — all three pillars stand up now, but with minimal tooling and
hand-curated synthesis. Heavier automation (manifest schemas, auto-generated synthesis, cross-link graphs)
is deferred until `01`–`05` produce enough material to justify it. As of this writing the siblings are
still initializing, so there is little to harvest yet — `00` must be useful immediately (it can already
harvest `self-assembly`) and deepen as volume grows.

---

## 2. Identity & name

The repository is renamed **`physical-learning-commons`** (from `physical-learning-harness`, which named
only the code half). The local working directory stays `00-shared-harness` to match the portfolio's
`NN-` ordering convention; only the GitHub repo name changes. Rename is `gh repo rename` + a remote-URL
update — cheap and reversible. Visibility stays **private** (matches the sibling repos).

---

## 3. Architecture — three pillars

House code pattern throughout: small focused modules; functions return numbers; runnable modules have a
`main()` that prints a table + dumps JSON; one pytest module per source module; frequent commits.

```
physical-learning-commons/              (local dir: 00-shared-harness)
├── README.md                           # what the commons is + the synergy loop + how siblings use it
├── SEED.md                             # preserved
├── BULLETIN.md                         # advertise-down digest; siblings read it at session start
├── commons/                            # PILLAR 1 — CODE commons (substrate-agnostic; consumed by PORT)
│   ├── README.md                       #   port guide + provenance table (what came from where)
│   ├── constitutive.py                 #   the 8 scaffolded harness modules, MOVED here unchanged
│   ├── network.py
│   ├── solver.py
│   ├── coupled_learning.py
│   ├── tasks.py
│   ├── baselines.py
│   ├── audit.py
│   ├── harness.py
│   └── tests/                          #   test_*.py per module (skipped until promotion fills them)
├── synthesis/                          # PILLAR 2 — KNOWLEDGE commons (living, hand-curated docs)
│   ├── README.md
│   ├── lessons-ledger.md               #   record + adapt
│   ├── verdict-registry.md             #   the portfolio scoreboard
│   ├── pattern-catalog.md              #   recurring mechanisms
│   ├── glossary.md                     #   shared vocabulary
│   └── hypotheses.md                   #   cross-project open questions
├── harvest/                            # PILLAR 3 — TOOLING (lean)
│   ├── README.md
│   ├── harvest.py                      #   scans co-located siblings → promotion-candidate report
│   └── tests/test_harvest.py
├── docs/superpowers/{specs,plans}/     # this design lands in specs/
├── requirements.txt                    # numpy, scipy, pytest
├── conftest.py                         # makes commons/ and harvest/ importable in tests
└── .gitignore
```

Each pillar has one clear purpose and can be understood independently: `commons/` is code to port,
`synthesis/` is docs to read, `harvest/` is the tool that feeds the loop.

---

## 4. The synergy loop (the heart)

Four phases, **human-triggered** as a "sweep" (run at sibling milestones — `00` is not a daemon and does
not run continuously):

1. **Harvest (up).** `harvest.py` scans the co-located siblings (`../01-*` … `../05-*` and
   `../../self-assembly`) for findings/spec docs, DEVLOGs, and new/changed modules, and emits a
   *candidate-promotions report* (table + JSON). It surfaces candidates; it makes no judgment.
2. **Curate (in `00`).** The agent + the user decide what is a genuine lesson or a reusable asset.
   Lessons are recorded and adapted in `synthesis/`; code/tooling is generalized into `commons/` **with
   provenance** (e.g. "generalized from `01/solver.py`, itself ported from `self-assembly/stage2_solver.py`").
3. **Advertise (down).** `BULLETIN.md` is regenerated — a concise digest of *what is newly available* and
   *who should adopt what*.
4. **Adopt (in sibling).** The sibling's agent reads `BULLETIN.md` at session start and **ports** the
   relevant `commons/` module or applies the lesson, recording the adoption on its side.

The loop is deliberately asymmetric to physical reality: `00` can *read* the co-located siblings (harvest)
but cannot *write* to them (see §7).

---

## 5. Knowledge commons — the artifacts (Pillar 2)

All hand-curated markdown. Observation is kept separate from interpretation, per portfolio convention.

### `lessons-ledger.md` (record + adapt)
One entry per cross-project lesson:

| Field | Meaning |
|---|---|
| `id` | stable short slug |
| `title` | one line |
| `source` | originating project + document |
| `Observed` | the raw finding (no interpretation) |
| `Interpretation` | what it means (kept separate) |
| `Adaptations` | per-substrate translations: how the lesson plays in each other project |

*Worked example (seed entry): noise-as-resource.* `self-assembly` device ablation **observed** that read
noise regularized the dual-role network. **Interpretation:** stochasticity can aid, not just degrade,
learning. **Adaptations:** `03` treats noise as a first-class resource (p-bits / Boltzmann sampling);
`02` should test whether read noise helps or binds; `05` open question for reaction stochasticity.

### `verdict-registry.md` (the scoreboard)
Every project's **pre-registered** verdicts and their resolution — `PASS` / `BOUNDARY` / `FORECLOSE`.
Because the portfolio treats a clean "no" as a valid, valuable result, this registry is the portfolio's
memory of what has been *ruled out*, and the central place the representability-vs-learnability distinction
is tracked.

### `pattern-catalog.md` (recurring mechanisms)
Abstracted patterns that recur across substrates, each with: what it is, where it appears, how it
generalizes. Initial entries:
- **The two-phase contrastive family** — coupled learning (`01`) ≈ contrastive divergence (`03`) ≈ in-situ
  adjoint (`02`/`04`) ≈ chemical feedback (`05`): all local, two-state, equilibrium-propagation-flavored.
- **The maximum-principle wall + escape routes** — passive monotone substrates cannot do parity; escapes:
  signed/non-monotone by construction (`03`/`04`/`05`), differential pair (`02`), friendly-task demo (`01`).
- **The audit hook** — *who computes the update?* as a logged, checkable fact (`physics-local` vs
  `offline-gradient`).
- **noise-as-resource** (cross-link to the ledger entry).
- **port, don't import** — the portfolio's reuse discipline.

### `glossary.md` (shared vocabulary)
Canonical definitions so all six repos use terms identically: dual-role / co-located, the audit question,
parity wall, representability vs learnability, free/nudged phase, foreclosure, etc.

### `hypotheses.md` (cross-project open questions)
Hypotheses the commons is uniquely positioned to spot by seeing all projects at once — e.g. "does the
β→0 gradient-alignment result from `01` predict the contrastive-divergence behavior in `03`?"

---

## 6. Code commons — populated *by promotion* (Pillar 1)

`commons/` holds the **generalized, canonical** version of shared code, consumed by **port, not import**
(each project is an independent repo; a sibling copies + adapts a `commons/` module with attribution).

**Key consequence — `00` does not implement ahead of the siblings.** The first real implementation of a
shared module typically arrives *from a sibling* (`01` has already written `solver.py`). So `commons/`
modules remain interface **stubs** until a sweep **promotes** a sibling's working implementation up and
generalizes it. This is the honest lean path: `00` does not speculatively build code the siblings haven't
yet proven they need in a shared form. The 8 modules scaffolded in the previous (harness-only) commit move
into `commons/` unchanged and serve as the interface contract that promotions fill in.

`commons/README.md` carries a **provenance table**: for each module, where the canonical version came from
and which projects have ported it.

---

## 7. Integration dependency & limits (being explicit)

`00` **cannot push commits into sibling repos** — they are separate repositories. Therefore the
"advertise-down" half is a **pull model**: siblings read `00`'s `BULLETIN.md`. For that to happen, each
sibling needs a one-line pointer (in its `README` / `CLAUDE.md` / session-start) telling its agent to check
the commons bulletin.

`00` will **generate a ready-to-paste snippet** for siblings to include, but actually wiring it into each
sibling repo is a **per-project action** the user or that sibling's agent takes. The spec states this as a
known dependency rather than pretending the advertisement is automatic.

---

## 8. Testing strategy

TDD; numpy + scipy + pytest (matching the portfolio); no heavy new dependencies.

| Test module | Key checks |
|---|---|
| `harvest/tests/test_harvest.py` | scans a fixture tree of fake sibling repos; finds findings/DEVLOG docs + new modules; report shape + JSON dump correct; ignores `.git`/`__pycache__` |
| `commons/tests/test_*.py` | **skipped** (module-level) until a promotion fills the corresponding module; the keystone checks from the harness design are retained as the skipped contract |

`synthesis/` is documentation and carries no tests. The harvest tool is the only genuinely new code in this
build, so it is the focus of the test effort.

---

## 9. Cadence

`00` is updated **on demand**, as a user-triggered sweep at sibling milestones — not a continuous process.
A sweep is: run `harvest.py` → curate candidates → update `synthesis/` and/or `commons/` → regenerate
`BULLETIN.md` → commit. This keeps the commons honest (it reflects deliberate curation, not noise) and
matches the "match effort to stakes" discipline.

---

## 10. Migration — what changes vs. what is already pushed

The previous commit scaffolded the 8 harness modules + tests at the repo root. This design:

- **moves** the 8 modules and their tests into `commons/` (no code rewrite);
- **updates** `conftest.py` so `commons/` and `harvest/` are importable under pytest;
- **rewrites** `README.md` around the commons (the synergy loop + how siblings use it);
- **adds** `synthesis/` (5 docs, seeded with the lessons/verdicts/patterns already identified),
  `harvest/` (the tool + tests), and `BULLETIN.md`;
- **renames** the GitHub repo to `physical-learning-commons`.

Everything already built is reused — re-framed as the code pillar.

---

## 11. Out of scope / deferred

- **Automation-heavy synthesis** — manifest schema each project emits, scanners that auto-generate
  synthesis docs, a cross-link/graph view. Deferred until harvest volume justifies it (Approach C).
- **`00` writing into sibling repos** — out of scope by design (separate repos; pull model only).
  *(Superseded 2026-06-21 — see the addendum at the top: the per-sibling `CLAUDE.md` pointer and the
  sibling→`00` promotion-branch handoff are now authorized. The `00`→sibling-content boundary still holds.)*
- **Implementing `commons/` modules from scratch in `00`** — deferred to promotion-from-sibling; `00` does
  not race the siblings to implement shared code.
- **Continuous / scheduled sweeps** — sweeps are human-triggered for now.

---

## 12. References

- Portfolio conventions and the throughline: `../../../../README.md`.
- Project seeds: `../../../SEED.md` (00) and `../../../../0{1..5}-*/SEED.md`.
- `01` design (the harness's first inline implementation, the first promotion source):
  `../../../../01-coupled-learning-networks/docs/superpowers/specs/2026-06-18-coupled-learning-networks-design.md`.
- Parent line: `F:\science-projects\self-assembly` (the `stage2_solver` / `stage1_network` /
  `device_ablation` / `npp_cell2` reuse assets and the foreclosure context).
