# F010 · The optimal adaptive reader for K = 2 and K = 3, every n (lower bound proved here; upper bound inherited)

Model and notation: [F010_ADAPTIVE](F010_ADAPTIVE.md), [F010_RELATIONAL](F010_RELATIONAL.md). Sorted prices 0 ≤ a₁ ≤ … ≤ aₙ ≤ 1 (closed chamber; strict model by the perturbation step in [the review](../../reviews/REVIEW_F010_ADAPTIVE.md), attack point 1). λᵢ = 2^(−i−1). Deterministic adaptive reader of K prices, then a slot decoder after challenge t; A(n,K) is the least worst-case regret. Forecast and computations: [results/F010i](../../../results/F010i/FORECAST.md). **Status: [reviewed with caveats](../../reviews/REVIEW_F010_K23.md) by an independent agent; corrections below.** Conditions: deterministic readers and slot decoders, the tree normal form (B) of F010_COMPLETE, worst-case regret.

**Claim.** For K ∈ {2, 3} and every n > K, with x = 2^−(n−K),

  A(n,K) = B(n,K) = 2^−(K+1) · (1 − x)/(4 − 3x),

and the reviewer's reader is optimal. Examples: A(n,2) → 1/32 and A(n,3) → 1/64 as n → ∞; A(3,2) = 1/40, A(4,3) = 1/80.

**Status of the parts.**
* Upper bound A ≤ B: the reviewer's reader ([F010_RELATIONAL](F010_RELATIONAL.md), "Read one price at a time"). Checked by hand by an independent agent only for (3,2), (4,2) and (4,3). **For general n it rests on the general argument, which was read but not checked in detail.**
* Closed form of B: algebra below, proved here.
* Lower bound A ≥ B: proved here.

## Closed form

M = 2^(K+2), W = Σ_{i>K} λᵢ = 2^−(K+1)(1 − x). So U(n,K) = 1/(M + 1/W) = 2^−(K+1)(1 − x)/(3 − 2x). With c = 1 + 1/(MW) = (3 − 2x)/(2(1 − x)), v₀ = 1/(1 + 2c) = (1 − x)/(4 − 3x) and 1 − v₀ = (3 − 2x)/(4 − 3x). Hence

* (1 − v₀)·U(n,K) = 2^−(K+1)(1 − x)/(4 − 3x);
* U(n,K+1) = 2^−(K+2)(1 − 2x)/(3 − 4x) (replace K by K+1 and x by 2x);
* the first is at least the second: 2(1 − x)(3 − 4x) − (1 − 2x)(4 − 3x) = 2 − 3x + 2x² > 0.

So B = (1 − v₀)U(n,K) = 2^−(K+1)(1 − x)/(4 − 3x). Also λ_{K−1}·v₀/2 = 2^−(K+1)·v₀ = B exactly: v₀ is the point where these two costs balance. Checks: v₀ = 1/5, 3/13, 7/29, 15/61 for n − K = 1, 2, 3, 4, matching the computed table.

## Lower bound

**Lemma 1 (one world fixes the path).** In a world w, a deterministic reader reads some set R, |R| = K. Every world agreeing with w on R produces the same reads, so the reader's final information set is exactly the fibre F(w,R). Its regret is at least min over |R| = K of reg(F(w,R)).

**Lemma 2 (one gap).** If F contains all worlds obtained from w by moving one coordinate aᵢ over [L,U], then reg(F) ≥ λᵢ(U − L)/2. *Proof:* take t = (L + U)/2. A slot j ≥ i pays at least λᵢ(aᵢ − t)⁺ = λᵢ(U − L)/2 at aᵢ = U; a slot j < i pays at least λᵢ(t − aᵢ)⁺ = λᵢ(U − L)/2 at aᵢ = L; every other term is ≥ 0.

**Lemma 3 (tail; two-sided exact value from [REVIEW_F010_BLOCK](../../reviews/REVIEW_F010_BLOCK.md), "Exact zero-coordinate envelope", plus the review's step that slots j < K are dominated; ~~F010_RELATIONAL line "Storing the first k"~~ states only the upper half).** If a₁,…,a_K are known with a_K = v and the rest are free in [v,1], the regret is (1 − v)/(1/λ_{K+1} + 1/W) = (1 − v)U(n,K).

**K = 2, witness w = (0, v₀, 1, …, 1).** For any R of size 2:
* R = {1,2}: Lemma 3 gives (1 − v₀)U(n,2) = B.
* 2 ∉ R: a₂ moves over [w₁, w₃] = [0,1], so Lemma 2 gives λ₂/2 = 1/16 > B.
* 2 ∈ R, 1 ∉ R: a₁ moves over [0, v₀], so Lemma 2 gives λ₁v₀/2 = B.

**K = 3, witness w = (0, v₀, v₀, 1, …, 1).** For any R of size 3:
* R = {1,2,3}: Lemma 3 gives (1 − v₀)U(n,3) = B.
* 3 ∉ R: a₃ moves over [w₂, w₄] = [v₀,1], so Lemma 2 gives (1 − v₀)/32 > (1 − v₀)U(n,3), since U(n,3) < 1/32.
* 3 ∈ R, 2 ∉ R: a₂ moves over [0, v₀], giving λ₂v₀/2 = B.
* 2, 3 ∈ R, 1 ∉ R: a₁ moves over [0, v₀], giving v₀/8 > B.

In every case the regret is at least B, so A(n,K) ≥ B. ∎ (The witnesses have ties; the strict model follows by the review's perturbation step.)

**Computed confirmation** ([raw](../../../results/F010i/)): the one-world bound, searched over worlds in {0, v₀, 1}ⁿ with t on a grid, equals B for K = 2 (n = 3–8) and K = 3 (n = 4–8). The full grid game reproduces B at (3,2), (4,2) and (4,3).

## K ≥ 4 is open, and different

* The same witness fails: zeros in the prefix give gaps of length 0, so a reader skips them for free. Worlds in {0, v₀, 1}ⁿ give a bound of 0 at K ≥ 4 (forecast L2 missed).
* At (5,4), richer worlds give one-world bounds of 7/1280 (grid 1/10) and 3/512 (grid 1/20 and the dyadic world (0, 1/16, 1/8, 1/4, 1/2)), against B = 1/160. ~~That is at most 93.75% of B.~~ *Corrected after review:* true only of the grids searched. The exact one-world bound at (5,4) is **1/168** (95.2% of B), attained at w = (0, 1, 2, 5, 10)/21 (reviewer's chain argument; author's check reproduces 1/168 on three t grids). At (6,5) the reviewer finds 1/336 against B = 1/320.
* The full grid game at (5,4), G = 5, gives A_G = 3/640, below the reviewer's reader on the same grid (1/160). At G = 10 it gives A_G = 7/1280, again below the reviewer's reader on the same grid (1/160). **Forecast L4 (.55, A_G = B) missed.** These are lower bounds on A, so they do not show that a better continuous reader exists. Bracket: ~~3/512~~ **1/168** ≤ A(5,4) ≤ 1/160 (lower end the reviewer's finding, not yet reviewed by a third agent).
* Open: is A(n,K) = B(n,K) for K ≥ 4? If not, adaptivity beyond the reviewer's reader (spending reads on the prefix adaptively) has value.

## Corrections after independent review (2026-12-17, [review](../../reviews/REVIEW_F010_K23.md): established with caveats)
* The upper bound, the packet's weakest link, was checked by hand for general n (every 2 ≤ K < n) and numerically on the continuum for n ≤ 10. **The theorem for K = 2, 3 now has both halves reviewed.** The one premise it rests on is the two-sided no-information value in REVIEW_F010_BLOCK.
* Lemma 3's citation is corrected (above).
* **On the record:** commit eb25e86's message says "(5,4) one-world <=93.75% of B". **That statement is false.** The exact one-world value is 1/168 = 95.2% of B. Git history is not rewritten; this note is the correction.
* The reviewer's own one-world solver uses the exact sup over t. It gives one-world = B for K = 2 up to n = 14 and K = 3 up to n = 13; moving v₀ by ±1/100 drops below B, as it should.
