# Glossary

Canonical definitions so every repo in the portfolio uses terms identically.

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
  energy/Lyapunov function. This structure is what licenses equilibrium-propagation rigor:
  the local contrast **is** the true gradient (ρ→1 as β→0). *(Qualified 2026-12-30, from `01`: the theorem
  is for EP's soft force on the output. Coupled learning clamps the output part-way to the target; its
  alignment has been ρ→1 wherever the portfolio measured it, and that is a measurement, not the theorem —
  see `lessons-ledger#coupled-learning-is-not-the-ep-theorem`.)* A *driven* / non-variational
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
- **In-fabric / half-co-located / fully-co-located** — where the update is computed. *In-fabric* (fully
  co-located): each element forms its own update from quantities at its own terminals and applies it by a
  physical write. *Half-co-located*: the read and the write are physical, but a host computes the error or
  gradient (e.g. the sign of one off-array gradient read). On the two-axis audit the first is
  `(physical, physical)`, the second `(cpu, physical)`.
- **Inference-grade** — a build or verdict whose weights are physical but whose gradient is computed off
  the array: `(cpu, physical)`. A real, useful object (an analog inference accelerator that can be
  trained in the loop), and **not** a co-located learner. `08`'s Phase-1 and Phase-1c PASSes are
  inference-grade; `09` is inference by construction.
- **Transfer gate / transfer verdict** — a pre-registered sim gate, run before any purchase, asking
  whether an idealized PASS survives a device model: Phase 0 isolates read noise in the training
  relaxations; Phase 1 applies the full non-ideality stack. A Phase-0 PASS licenses Phase 1, nothing more
  (see `lessons-ledger#non-idealities-interact`).
- **Rescue vs instability** — a *rescue* is a relaxation that Newton failed from its start point and a
  damped minimizer then solved: a solver event. An *instability* is a relaxation with no stable
  equilibrium to find: a physical event. Count them separately, and measure stability (the smallest
  Hessian eigenvalue) rather than inferring it from failures (see
  `lessons-ledger#stability-is-measured-not-inferred`).
- **Hysteretic readout** — on a substrate with several equilibria per input, a readout that depends on
  which basin the history selected rather than on the configuration alone. A separation that exists only
  along the trained trajectory, and vanishes when each state is re-found from independent starts, is
  hysteretic, not learned structure.
- **Order-independence (of a readout)** — a trained device's output for an input is the same whichever
  input came before it. On a substrate with more than one equilibrium this is a separate property from
  separation and needs its own validator: drive the device along input sequences. A cold start from the
  as-built shape is not a reset (`lessons-ledger#order-independence-needs-its-own-validator`,
  `lessons-ledger#a-cold-start-is-not-a-reset`).
- **Matched step** — an offline-descent control whose rate is set from the measured size ratio of the local
  update to the gradient at init, as opposed to the nominal `lr = η`
  (`lessons-ledger#a-matched-control-must-match-the-step`).
