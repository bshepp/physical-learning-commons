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
