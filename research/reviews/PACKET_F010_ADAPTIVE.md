# Review packet · F010 adaptive reader, A(4,3) = 1/80

**Claim.** In F010's normal-form model ([F010_COMPLETE](../foundations/H1/F010_COMPLETE.md), [F010_RELATIONAL](../foundations/H1/F010_RELATIONAL.md)), the least worst-case regret A(n,K) of a reader that reads K of n sorted prices adaptively satisfies A(4,3) = 1/80 exactly. Also, on every grid computed, the earlier reviewer's reader equals the exact grid optimum (a candidate optimum, not proved). Note: [F010_ADAPTIVE](../foundations/H1/F010_ADAPTIVE.md).

|Step|File|Claim|Replay|Expected|
|---|---|---|---|---|
|1 Grid solver|experiments/f010_adaptive.py|exact minimax over information states, rationals|run it into SCRATCH per its usage (check the source for arguments)|matches results/F010h/adaptive_grid.json|
|2 Lower bound|F010_ADAPTIVE.md|A_G ≤ A (continuous)|argument only|—|
|3 Upper bound|F010_RELATIONAL.md and its review|A(n,K) ≤ B(n,K) = max((1−v₀)U(n,K), U(n,K+1)), B(4,3) = 1/80|check derivation and value|1/80|
|4 Controls|adaptive_grid.json|K = 1 adaptive = fixed; reviewer's reader ≥ A_G|recompute|as stated|

**Attack points.**
1. The lower-bound argument. Does restricting worlds to the grid and challenges t to half-steps really give A_G ≤ A? A grid reader knows the world is on the grid: could the *continuous* reader be unable to replicate a grid strategy (e.g. because a continuous reader must also handle off-grid worlds, so its regret on grid worlds is at least A_G — check the direction carefully)? Is the worst case over t on half-steps attained or can it only be lower?
2. Is the solver exact (rational arithmetic, all information states, all index choices, all slot choices)? Recompute A_10(4,3) and A_6(3,2) by an independent implementation (even brute force on the smallest grids).
3. Is B(4,3) = 1/80 correctly computed from the formulas, and is B proven as an upper bound for (n,K) = (4,3) (the note says B holds for 2 ≤ K < n)? Locate the proof and its review.
4. Non-nested grids: G = 14 gives 11/896 < 1/80. Is that consistent with A_G being a lower bound (yes if any grid gives a lower bound), and does G = 10 attaining exactly 1/80 = B suffice, or is there a subtlety (e.g. the half-step challenge set at G = 10)?
5. Wording: "exactly", "candidate optimum", and whether any claim exceeds the computation.
