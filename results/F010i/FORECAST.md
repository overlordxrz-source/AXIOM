# F010i · One-world lower bound for the adaptive reader (forecast written before any code ran, 2026-12-17)

**Argument (from the F010 adaptive review, attack point 1).** In a fixed world w a deterministic adaptive reader follows one path and reads some set R (|R| = K). Every world that agrees with w on R produces the same reads, so the reader's leaf is exactly the fibre F(w,R). Hence A(n,K) ≥ LB1 := sup_w min_{|R|=K} reg(F(w,R)), where reg is the worst regret over t of the best slot. For fixed j and t the cost is convex in the unread coordinates, so its maximum over the fibre (a polytope of sorted vectors in gaps) is attained at a vertex: within each gap, a prefix of the unread coordinates sits at the lower end and the rest at the upper end. Evaluating t on a finite set only lowers the bound.

**Observed before forecasting (formula only):** v₀ depends only on d = n − K: 1/5, 3/13, 7/29, 15/61 = (2^d − 1)/(2^(d+2) − 3); for fixed d, B(n,K) halves as K grows by one.

**Forecasts**
* L1 (.99, control) LB1 ≤ B for every pair computed (B is an upper bound; checked by hand for (3,2), (4,2), (4,3)); and LB1 reproduces the reviewer's witnesses: 1/40 at (3,2), 1/80 at (4,3).
* L2 (.65) With worlds whose prices lie in {0, v₀, 1}, LB1 = B for every 2 ≤ K < n ≤ 7. Then the reviewer's reader is optimal for all those pairs, and a general proof should follow the witness pattern.
* L3 (.50) If L2 holds, the maximizing world has the form 0 = a₁ = … , a_{K−1} = a_K = v₀ (or a_K = v₀ alone), the rest 1: a pattern visible for all pairs.
* Stop rule: if LB1 < B at some pair even on a richer price set (a grid of step 1/(4·den v₀)), the one-world argument is not enough there; record the gap, do not claim A = B.

## Added before the (5,4) game run (after seeing L2's partial miss; exploratory, not counted)
* L4 (.55) The full grid game at (5,4), G = 5 and G = 10 (both contain v₀ = 1/5), gives A_G = B(5,4) = 1/160. Then the one-world bound is merely weak at K ≥ 4 (the adversary needs several worlds). If A_G < 1/160 on both grids, that is only a lower bound, so it does NOT show a better reader exists. A better reader would have to be exhibited on the continuum.

## Scoring (2026-12-17)
* L1 hit (every LB1 ≤ B; witnesses reproduced).
* L2 **missed**: equality for K = 2, 3 (all n ≤ 7, extended to 8), but LB1 = 0 at K ≥ 4 on {0, v₀, 1}.
* L3 hit for K = 2, 3: maximizing world (0, v₀ × (K−1), 1 × (n−K)).
* Stop rule fired at K ≥ 4: on richer grids, (5,4) gives 7/1280 (1/10) and 3/512 (1/20 and dyadic) < 1/160. Gap recorded; A = B not claimed for K ≥ 4.
* L4 **missed**: full game at (5,4) gives 3/640 (G = 5) and 7/1280 (G = 10), both below the reviewer's reader on the same grids.
Brier over L1–L4 (.99 hit, .65 miss, .50 hit, .55 miss) = (.0001 + .4225 + .25 + .3025)/4 = .244.
