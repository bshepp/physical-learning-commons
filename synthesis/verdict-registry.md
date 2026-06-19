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
