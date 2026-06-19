# Verdict Registry

The portfolio scoreboard. Each project pre-registers PASS / BOUNDARY / FORECLOSE
conditions; this table tracks them and their resolution. Status is one of
`initializing` / `in-progress` / `PENDING` / `PASS` / `BOUNDARY` / `FORECLOSE`
(a verdict may be *theorem*-backed or *empirical*).

| Project | Task | PASS condition | BOUNDARY / FORECLOSE condition | Status |
|---|---|---|---|---|
| **seed · self-assembly** (co-located ionic) | parity-3 (dual-role ionic net) | a passive dual-role network learns parity-3 | passive monotone single-rail forecloses (maximum-principle *theorem*); signed/differential rescue sat at a cusp, 6× dynamic range inert | **FORECLOSE** single-rail (theorem) · differential **PENDING** (AWS sweep) |
| 01 coupled-learning-networks | allostery + regression | local rule ≤ baseline×(1+tol) AND grad-alignment high as β→0 | learns but misses baseline / can't reduce error locally | initializing |
| 02 memristive-crossbar | parity-3 | differential crossbar + in-situ rule learns above device floor | only with unrealizable device range/linearity | initializing |
| 03 energy-based-ising | parity-3 | relaxation solves parity AND a physical rule learns couplings | computes (hand-set J) but no physical rule learns them | initializing |
| 04 photonic-mzi-mesh | task TBD by its spec | in-situ/medium-driven rule trains; update on-chip-realizable | computes well but training needs CPU gradients | initializing |
| 05 chemical-reaction-network | parity-3 / friendlier | CRN dynamics compute AND a chemical rule adapts rates | computes (hand-set rates) but no chemical rule learns / unreachable dynamics | initializing |

**The recurring distinction:** an offline optimizer finding good weights is
*representability*; a physics-native rule finding them is *learning*. The registry
makes that distinction the portfolio's shared memory.

**The seed anchor.** `self-assembly` (the parent line) is the one node with a concluded
result: it established *why* every escape project exists — the parity wall is a property
of **passive, monotone** substrates, not of co-located learning. Passive siblings (`01`
flow/resistor, `02` single-rail) inherit it; `03`/`04`/`05` escape by construction. See
[[lessons-ledger#parity-wall-is-passivity-not-co-location]].

**Live dependency (tracked).** `self-assembly`'s Stage-2a *differential* verdict is
**PENDING** (large AWS sweep over bend-strength `lam`, width `H`, 8-seed robustness). A
`FORECLOSE` strengthens the premise (passive nets really can't); a `DEMONSTRATED` would
*partly retract* it (a passive differential network suffices) and reshuffle priorities.
The seed flags `00` via the user when it lands — see
`self-assembly/docs/PORTFOLIO_SEED_MANIFEST.md` §3.
