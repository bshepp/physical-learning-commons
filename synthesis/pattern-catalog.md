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
