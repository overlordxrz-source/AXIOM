# F010 · What relations buy over raw prices: at most a factor 7/3, and it can beat one extra number

**Status: hand proof plus exact check; NOT independently reviewed (2026-12-17).** Same model as [F010_COMPLETE](F010_COMPLETE.md). Prices are shifted by 1 into [0,1]. No priority claim.

Let U(n,k) be the least worst-case regret over **all** encoders, continuous or not, whose message depends on only k chosen prices, 1 ≤ k < n. M = 2^(k+2), λ_p = 1/M with p = k+1, W = Σ_{i≥p} λᵢ, W′ = W − λ_p.

**Theorem.**
1. U(n,k) = 1/(M + 1/W), attained by storing the k cheapest prices.
2. The gain from relations is U/V = (3M − 8 + 1/W)/(M + 1/W) < 7/3, and 7/3 is approached as k and n−k grow.
3. V(n,k) < U(n,k+1) exactly when M − 8 > 1/W′ − 1/W (for n ≥ k+2). So in all those cases **k relational numbers beat k+1 raw prices**. These are exactly the pairs left open by F010_INTERMEDIATE: k ≥ 3 and n−k ≥ 3, except (6,3).

**Proof.** A message depending only on the prices in J can at best reveal those prices exactly.

*Storing the first k.* For t below a_k place the test exactly; regret 0. For t ≥ a_k, only prices p,…,n matter. They are unknown in [a_k,1]. This is the reviewed no-information problem with first weight λ_p and total weight W, on an interval of length at most 1. Its value is (1−a_k)/(1/λ_p + 1/W), largest as a_k → 0.

*Any other J* misses some m ≤ k. Let the earlier prices tend to 0 and the later ones to 1, with t = 1/2, and a_m near 0 or near 1. The message is the same in both worlds. Every slot costs at least λ_m/2 ≥ λ_k/2 = 1/M in one of them, which exceeds 1/(M+1/W).

*Part 2.* With r = 2^(−(n−k)), 1/W = M/(2(1−r)) > M/2, and the ratio is less than 1 + 2M/(M + M/2) = 7/3. In the limit it tends to 7/3.

*Part 3.* U(n,k+1) = 1/(2M + 1/W′) and V(n,k) = 1/(3M − 8 + 1/W). Compare denominators. ∎

|n → ∞|k=1|k=2|k=3|k=6|k → ∞|
|---|---|---|---|---|---|
|U/V|5/3|2|13/6|2.31|7/3|

**Check.** [F010h](../../preregistrations/F010h.md), timestamped before running; exact rationals, all 21 pairs with 1≤k<n≤7, every choice of J: 0 violations, control included. U1–U3 hit. [Output](../../../results/F010h/run.json).

**Reading.** In this model the advantage of relational storage is real, bounded, and can be worth more than one whole extra number. It is not unbounded. It says nothing about learned networks. Combining all prices into each message number is allowed for V; only k prices may be read for U.
