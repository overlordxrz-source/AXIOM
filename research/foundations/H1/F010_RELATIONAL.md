# F010 · What relations buy over raw prices stored at fixed positions: at most a factor 7/3

**Status: hand proof plus exact check; [reviewed](../../reviews/REVIEW_X3_X3b_F010R.md), established with caveats, only for positions fixed before the prices are seen (2026-12-17).** Conditional, like F010_COMPLETE, on normal form (B). Same model as [F010_COMPLETE](F010_COMPLETE.md). Prices are shifted by 1 into [0,1]. No priority claim.

Let U(n,k) be the least worst-case regret over all functions, continuous or not, of a_J, where J is a set of k positions **fixed before the prices are seen**, 1 ≤ k < n. V is over continuous encoders of all prices. M = 2^(k+2), λ_p = 1/M with p = k+1, W = Σ_{i≥p} λᵢ, W′ = W − λ_p.

**Theorem.**
1. U(n,k) = 1/(M + 1/W), attained by storing the k cheapest prices.
2. The gain from relations is U/V = (3M − 8 + 1/W)/(M + 1/W) < 7/3, and 7/3 is approached as k and n−k grow.
3. V(n,k) < U(n,k+1) exactly when M − 8 > 1/W′ − 1/W (for n ≥ k+2). So in all those cases **k relational numbers beat k+1 raw prices at fixed positions**. It fails if the next position may depend on prices already read; see below. These are exactly the pairs left open by F010_INTERMEDIATE: k ≥ 3 and n−k ≥ 3, except (6,3).

**Proof.** A message depending only on the prices in J can at best reveal those prices exactly.

*Storing the first k.* For t below a_k place the test exactly; regret 0. For t ≥ a_k, only prices p,…,n matter. They are unknown in [a_k,1]. This is the reviewed no-information problem with first weight λ_p and total weight W, on an interval of length at most 1. Its value is (1−a_k)/(1/λ_p + 1/W), largest as a_k → 0.

*Any other J* misses some m ≤ k. Let the earlier prices tend to 0 and the later ones to 1, with t = 1/2, and a_m near 0 or near 1. The message is the same in both worlds. Every slot costs at least λ_m/2 ≥ λ_k/2 = 1/M in one of them, which exceeds 1/(M+1/W).

*Part 2.* With r = 2^(−(n−k)), 1/W = M/(2(1−r)) > M/2, and the ratio is less than 1 + 2M/(M + M/2) = 7/3. In the limit it tends to 7/3.

*Part 3.* U(n,k+1) = 1/(2M + 1/W′) and V(n,k) = 1/(3M − 8 + 1/W). Compare denominators. ∎

|n → ∞|k=1|k=2|k=3|k=6|k → ∞|
|---|---|---|---|---|---|
|U/V|5/3|2|13/6|2.31|7/3|

**Check.** [F010h](../../preregistrations/F010h.md), timestamped before running; exact rationals, all 21 pairs with 1≤k<n≤7, every choice of J: 0 violations, control included. U1–U3 hit, but U3 only restates the algebra and could not miss, and V is taken from the theorem rather than tested. [Output](../../../results/F010h/run.json).

## Correction: choosing what to read beats this (reviewer's argument)

The first version said "all encoders" and "k chosen prices". **Withdrawn:** if the choice may depend on the prices, parts 1 and 3 are false.

* *Read one price at a time.* For 2 ≤ K < n, read a₁,…,a_{K−2} and a_K. If a_K ≥ v₀ read a_{K−1}, otherwise a_{K+1}. With M_K = 2^(K+2), W_K = Σ_{i>K} λᵢ, c = 1 + 1/(M_K W_K), v₀ = 1/(1+2c), the regret is at most max((1−v₀)·U(n,K), U(n,K+1)) < U(n,K). At (3,2) it is 1/40 against 1/32.
* *So k+1 adaptively read prices always beat k continuous relational numbers*, for 1 ≤ k ≤ n−2: the bound above is at most 1/(2M_K), and V(n,k) is larger than that.
* *See everything, send one labelled price:* at (2,1) the regret is at most 1/32, below even V = 1/24. No contradiction, since that encoder is discontinuous.

Argument by the reviewer, re-derived by the author, checked exactly on four pairs ([output](../../../results/F010h/adaptive_check.stdout)). The comparison is not symmetric: the adaptive reader may branch, while V allows only continuous messages. What branching would buy relational messages is **open**, as is the optimal adaptive value.

**Reading.** In this model the advantage of relational storage over raw storage at fixed positions is real and bounded. Choosing what to look at is at least as valuable here as one extra number. It is not unbounded. It says nothing about learned networks. Combining all prices into each message number is allowed for V; only a fixed set of k prices may be read for U.
