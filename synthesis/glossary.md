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
- **Gradient-flow substrate / EP-license** — a substrate whose dynamics *descend* an
  energy/Lyapunov function. This structure is what licenses EP/coupled-learning rigor:
  the local contrast **is** the true gradient (ρ→1 as β→0). A *driven* / non-variational
  steady state (sustained source, non-reciprocal coupling) voids the guarantee — the local
  update is then merely *correlated* with the gradient (a heuristic), even at 100%
  physics-local. "Gradient flow?" is the gate to check before trusting a contrastive update
  (see `lessons-ledger#gradient-flow-is-the-ep-license`).
- **Positive control** — when a measurement reads a FORECLOSE (e.g. a network alignment at
  chance), re-run the *same* rule on a system where it is *proven* to work (e.g. EP on a
  linear net, which must recover the gradient as β→0). If the control also fails, the bug is
  in the harness, not the substrate (see `lessons-ledger#network-foreclose-needs-a-positive-control`).
- **Foreclosure** — a rigorously argued "no"; a valid, cheap result. Distinguish a *real*
  foreclosure (no solution / theorem- or sweep-backed) from a **budget or harness artifact**
  (the offline ceiling under-trained, or its scoring crashed): before recording FORECLOSE off
  a ceiling, scale its budget with problem size and confirm the measurement apparatus itself is
  sound (see `lessons-ledger#foreclosure-can-be-a-budget-artifact`).
