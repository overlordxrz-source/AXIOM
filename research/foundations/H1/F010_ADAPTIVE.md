# F010 · The optimal adaptive reader, bracketed on grids (forecast written before any code ran)

Model of [F010_COMPLETE](F010_COMPLETE.md) after its normal form: sorted prices 0 ≤ a₁ ≤ … ≤ aₙ ≤ 1, weights λᵢ = 2^(−i−1); after a challenge t the decoder chooses a slot j and pays Σ_{i≤j} λᵢ (aᵢ − t)⁺ + Σ_{i>j} λᵢ (t − aᵢ)⁺; regret is the worst case over worlds consistent with what was stored. [F010_RELATIONAL](F010_RELATIONAL.md) left open **A(n,K)**: the least worst regret when K prices are read one at a time, each index chosen after seeing the earlier values. Known: A(n,K) ≤ B(n,K) = max((1 − v₀)·U(n,K), U(n,K+1)) by the reviewer's reader, and A(n,1) = U(n,1) because the first read sees nothing.

**Computation ([f010_adaptive.py](../../../experiments/f010_adaptive.py), exact rationals).** Restrict worlds to the grid {0, 1/G, …, 1} and t to steps of 1/(2G), and solve the reading game exactly by minimax over information states. Restricting the adversary can only help the reader, so the grid value A_G is a **lower bound** on the continuous A (as G grows it should rise toward it). The reviewer's reader is evaluated on the same grid as a control.

**Forecasts**
* D1 (.99, control) A_G ≤ (reviewer's reader on the same grid) ≤ B for every pair computed with K ≥ 2. A violation is a bug. *(Amended after a smoke run at G = 4 only: the reviewer's reader and B are defined for 2 ≤ K < n; at K = 1, B(3,1) = .058 is below the grid value .070, as it may be, since B is not a bound there.)*
* D2 (.95, control) for K = 1, A_G equals the fixed reader's grid value (adaptivity cannot act on the first read).
* D3 (.50) for (3,2), (4,2), (4,3) the optimal grid reader is *no better* than the reviewer's reader on the same grid, at the largest G computed. Then that reader is a candidate optimum.
* D4 (.40) A_G at the largest G is within 5% of B for all three pairs.

## Result ([raw](../../../results/F010h/adaptive_grid.json), exit 0; not yet independently reviewed)

On every grid computed, the reviewer's reader equals the exact grid optimum A_G, and A_G ≤ B (D1, D3 hit). With one read, adaptive equals fixed (D2 hit). Largest grids: (3,2) G = 24: A_G = 19/768 (.02474) vs B = 1/40; (4,2) G = 14: 3/112 (.02679) vs B = .02885, 7% below (D4 missed); **(4,3) G = 10: A_G = 1/80 = B** (G = 14 gives 11/896, a weaker lower bound: the grids are not nested, and any grid's value is a valid lower bound) [corrected minutes after writing: the first version said G = 10 and 14 both gave 1/80]. Since the grid value is a lower bound on the continuous value (a continuous strategy restricted to grid worlds and grid t is a grid strategy), and B is a proven upper bound, **A(4,3) = 1/80 exactly**, subject to review of that argument. Elsewhere the reviewer's reader is the best found and a candidate optimum.
