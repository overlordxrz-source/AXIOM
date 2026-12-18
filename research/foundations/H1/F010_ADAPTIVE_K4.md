# F010 · At four or more reads, the published adaptive reader is not optimal: A(5,4) = 1/168 < 1/160 ([reviewed with caveats](../../reviews/REVIEW_F010_GENERAL.md) together with its generalisation)

Model: [F010_ADAPTIVE_K23](F010_ADAPTIVE_K23.md) (sorted prices in [0,1], λᵢ = 2^(−i−1), deterministic adaptive reader of K prices, slot decoder after challenge t, worst-case regret; normal form (B) of F010_COMPLETE). Forecast before code: [F010j](../../../results/F010j/FORECAST.md). **Status: author's derivation and computations; not independently reviewed.**

**Claim 1.** A(5,4) = 1/168. The published reader (read a₁, a₂, a₄, then a₃ or a₅) has regret B(5,4) = 1/160, so it is not optimal at K = 4.

**Claim 2 (upper bound for all n, K).** Let x = A(n−2, K−1)/4 and y = A(n−2, K−2)/4 (or any upper bounds on them). Then
  A(n,K) ≤ max(c/8, x, (1 − c)y) for every c ∈ [0,1], and the best choice c = 8y/(1 + 8y) gives max(y/(1 + 8y), x).
With the reviewed values for K ≤ 3, this beats B(n,K) at every 4 ≤ K < n ≤ 10, by 2.4–7.1% ([table](../../../results/F010j/recursion.jsonl)). Examples: A(6,4) ≤ 3/440 (B = 3/416); A(6,5) ≤ 1/328 (B = 1/320); A(7,6) ≤ 1/680 (B = 1/640).

## The reader (read a₂ first)
1. Read a₂.
2. If a₂ < c: skip a₁ and spend the remaining K − 1 reads on a₃,…,aₙ by an optimal reader for (n−2, K−1), rescaled to [a₂, 1].
3. If a₂ ≥ c: read a₁, then spend K − 2 reads on a₃,…,aₙ by an optimal reader for (n−2, K−2), rescaled to [a₂, 1].

## Proof of Claim 2
**Separation by t.** Suppose a₂ is known and a₁ ∈ [0, a₂]. Every tail price is at least a₂.
* For t < a₂: put the slot at j ≤ 2. Tail coordinates pay (t − aᵢ)⁺ = 0. Only a₁ matters: if unknown it costs at most λ₁a₂/2 = a₂/8 (decoder: slot 0 if t ≤ a₂/2, else slot 1; this is the upper half of Lemma 2 in the K23 note); if read it costs 0.
* For t ≥ a₂: put the slot at j ≥ 2. a₁ and a₂ pay (aᵢ − t)⁺ = 0. Only the tail matters. Mapping aᵢ ↦ (aᵢ − a₂)/(1 − a₂) and t likewise turns the tail into the (n−2, ·) problem with all weights divided by 4 (λ_{i+2} = λᵢ/4) and all distances multiplied by (1 − a₂). So its regret is (1 − a₂)/4 times the regret of the reader used on the rescaled problem.
* The leaf regret is the maximum over t, so it is the larger of the two.

**Cases.** If a₂ < c the regret is at most max(a₂/8, (1 − a₂)x) ≤ max(c/8, x). If a₂ ≥ c it is at most (1 − a₂)y ≤ (1 − c)y. ∎

**Claim 1 from Claim 2.** At (5,4): x = A(3,3)/4 = 0 and y = A(3,2)/4 = 1/160 (A(3,2) = 1/40, reviewed). So c = 1/21 and A(5,4) ≤ 1/168. The lower bound 1/168 comes from the one-world bound at w = (0, 1, 2, 5, 10)/21. The F010_K23 reviewer found it and the author reproduced it in exact rationals (min over all 5 read sets, fibres at vertices, t on grids of step 1/84, 1/168 and 1/336; a t grid only lowers the bound). Note that w's a₂ is exactly c = 1/21: the adversary sits on the reader's threshold. ∎

## Checks
* **Negative control** ([raw](../../../results/F010j/control_K23.txt)): for K = 2, 3, n ≤ 12, the recursion never beats B (the reviewed optimum). The minimum ratio is exactly 1.
* **Positive control** ([raw](../../../results/F010j/reader_den10.jsonl)): a brute-force estimate of the published reader's regret (worlds on a 1/10 grid plus adversarial worlds, t on a 1/420 grid) gives 1/160 (float estimate [corrected 2026-12-18]; exact on the 1/10 and 1/20 grids in [checks.jsonl](../../../results/F010k/checks.jsonl)) = B.
* **The new reader's estimate:** 1/168 on the same search, worst at w = (0, 1, 2, 5, 10)/21, with nothing higher found. A finer world grid (1/21) is in results/F010j/reader_den21.jsonl [corrected 2026-12-18: that file is empty, its run was interrupted at the account switch; the exact finer-grid check is in [checks.jsonl](../../../results/F010k/checks.jsonl): max leaf regret exactly 1/168 on the 1/21 and 1/42 grids]. Searches give lower estimates only; Claim 2's proof is the upper bound.
* **Where the idea came from:** the exact grid-optimal policy at G = 5 and G = 10 reads a₂ first and skips a₁ when a₂ is small ([policy](../../../results/F010j/policy_5_4_10.json); its value is checked against the committed solver).

## What this means
* The structure of the optimal adaptive reader changes at K = 4. For K ≤ 3, reading the cheapest prices in order, with one adaptive choice, is optimal. From K = 4, a read is worth spending on *a₂ before a₁*, because a small a₂ certifies that a₁ is nearly known. **Ordered data lets one value certify another, and an optimal reader exploits it.** This is a concrete, exactly priced instance of "what is worth knowing depends on what was just learned", the adaptive side of the F010 question.
* Open: the exact A(n,K) for K ≥ 4 beyond (5,4). For (6,5): reviewer's one-world bound 1/336 (unreviewed) ≤ A ≤ 1/328. The recursion's x-branch may not be tight; readers that read a₃ first, or certify several prices, are untested.

Forecast scoring is in [F010j](../../../results/F010j/FORECAST.md).
