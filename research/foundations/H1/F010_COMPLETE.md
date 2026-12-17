# F010 · V(n,k) = 1/S for every 0 ≤ k < n

**Status: proved by hand; [reviewed by an independent agent](../../reviews/REVIEW_F010_COMPLETE.md), established with caveats, all acted on below (2026-12-17).** Not formally verified. No priority claim ([prior-art ledger](F010_NOVELTY.md)). Conditional on the reviewed tree normal form (B). Model, notation, lower bound and all cases with k ≤ 2 or n ≤ k+2 come from [F010_INTERMEDIATE](F010_INTERMEDIATE.md) and [REVIEW_F010_BLOCK](../../reviews/REVIEW_F010_BLOCK.md). This note closes the remaining pairs.

λᵢ = 2^(−i−1), p = k+1, M = 1/λ_p = 2^(k+2), W = Σ_{i≥p} λᵢ, W′ = W − λ_p, S = 3M − 8 + 1/W, D = 1/S.

**Theorem.** V(n,k) = 1/S for all 0 ≤ k < n. Explicitly, with r = 2^(−(n−k)),

    1/V(n,k) = 3·2^(k+2) − 8 + 2^(k+1)/(1−r) ,    and    1/V → 7·2^(k+1) − 8   as n → ∞.

The infimum is attained: by the message of F010_INTERMEDIATE when k ≤ 2 or n ≤ k+2, and by the message below when k ≥ 3 and n ≥ k+3. Optimal messages need not be unique.

Only the upper bound for k ≥ 3 and q = n−k ≥ 3 is new here. So M ≥ 32, r ≤ 1/8, and

    M/2 < 1/W = M/(2(1−r)) ≤ 4M/7 ,   1/W′ = M/(1−2r) ,   1/W′ − 1/W > M/2 ,   S ≤ 25M/7 − 8  (equality iff q = 3) ,   DM > 7/25 .   (0)

## The message

Subtract 1 from all prices, so 0 ≤ a₁ ≤ … ≤ aₙ ≤ 1 (closed chamber; this only raises the supremum). Put

    g = (4/5)·a_p + (1/5)·a_{p+1} ,

wᵢ = 2D/λᵢ for i ≤ k, w_p = D(M + 1/W), so Σwᵢ = 1. Send the k numbers aᵢ/wᵢ + aᵢ₊₁/wᵢ₊₁ for i < k, and a_k/w_k + g/w_p. Linear, hence continuous. It is the earlier message with a_p replaced by g. It ignores a_{p+2}, …, aₙ.

## Geometry of a fibre

On a fibre the vector (a₁,…,a_k,g) moves on a segment: index the worlds by s ∈ [0,1], g(s) = A + s·c·w_p, a_k(s) = h − s·c·w_k, and so on with alternating signs. Let Iᵢ be the range of aᵢ, length c·wᵢ; B = A + c·w_p; ℓ = h − c·w_k. Since a₁ ≤ … ≤ a_k ≤ a_p ≤ g ≤ 1 in every world, the intervals I₁,…,I_k,[A,B] are ordered and do not overlap. Hence c ≤ 1 and, using w_k = DM and Σ_{i<k} wᵢ = D(M−8),

    ℓ ≥ cD(M−8) ,   h = ℓ + cDM ≤ A .                                        (1)

In each world a_k ≤ a_p ≤ g ≤ a_{p+1} ≤ a_{p+2} ≤ …, and a_{p+1} ≤ 1 gives

    a_p ≥ (g − 1/5)/(4/5) ,  so for t ≤ A:  t − a_p ≤ (1−A)/4 ≤ 1/4 ;         (2)
    a_p ≥ a_k gives  a_{p+1} ≤ 5g − 4a_k ≤ 5B − 4ℓ .                          (3)

(5g − 4a_k increases with s.) Slot j costs Σ_{i≤j} λᵢ(aᵢ−t)₊ + Σ_{i>j} λᵢ(t−aᵢ)₊. In a given world the two sums cannot both be positive. For every public t we exhibit a slot of cost ≤ D.

## Proof

**1. t ≤ ℓ, or t in Iᵢ or a gap with i < k.** Here a_p ≥ a_k ≥ ℓ ≥ t, so a_p and later prices cost nothing in slots ≤ k. As before, a gap costs 0 and the midpoint rule in Iᵢ costs at most λᵢ·c·wᵢ/2 ≤ D.

**2. ℓ ≤ t ≤ h.** Slot k costs λ_k(a_k−t) ≤ λ_k(h−t) if a_k > t (then a_p > t too), and at most λ_p/4 = 1/(4M) < D by (2) and (0) if a_k ≤ t. So it suffices when h − t ≤ D/λ_k = DM/2. Otherwise use slot k−1. A world with a_k ≥ t costs nothing. In a world with a_k(s) < t < h − DM/2 we have s·c > 1/2, so g − t ≥ (A − t) + w_p/2 > DM/2 + DM/2 > 1/5, whence a_p ≥ (g−1/5)/(4/5) ≥ t (using t ≥ 0). Only a_k costs: λ_k(t−ℓ) ≤ λ_k(c·DM − DM/2) ≤ D.

**3. h ≤ t ≤ A.** Slot k. a_{p+1} ≥ g ≥ t, so the cost is at most λ_p(t−a_p)₊ ≤ 1/(4M) < D.

From here t ≥ A, so a₁,…,a_k ≤ t cost nothing on the left of a slot.

**4. A ≤ t ≤ B − DM** (if nonempty). Slot k = p−1. Let x = t − A ≤ D(cM + c/W − M) ≤ D/W. The cost is at most λ_p(t−a_p)₊ + W′(t−a_{p+1})₊. With (4/5)a_p + (1/5)a_{p+1} = g ≥ A, the maximum is at one of two ends: a_p = a_{p+1} = g, costing W(t−g) ≤ Wx ≤ D; or a_{p+1} = 1, costing λ_p(t − (g−1/5)/(4/5)) ≤ (x + (1−A)/4)/M. (The cost is a sum of positive parts of affine functions of a_{p+1}, hence convex, so its maximum is at an end of the feasible range. Bounding by a_{p+1} = 1 remains valid when a_p ≥ a_k binds first.) By (1), 1 − A ≤ D(S − c(2M−8)). So M/D times the second cost is at most

    cM + c/W − M + (S − c(2M−8))/4 ,

increasing in c, and at c=1 equal to 1/W + (M + 1/W)/4 = M/4 + (5/4)/W ≤ M/4 + 5M/7 < M.

**5. max(A, B−DM) ≤ t ≤ t_p := A + D/W′.** Slot p. If a_p > t the cost is λ_p(a_p−t) ≤ (B−t)/M ≤ D. Otherwise it is at most W′(t−g) ≤ W′(t−A) ≤ D. Steps 4 and 5 leave no gap, since B − DM ≤ A + D/W < t_p.

**6. t ≥ t_p.** For p ≤ j ≤ n let T_j = Σ_{i>j} λᵢ, t_j = A + D/T_j (t_n = ∞). In slot j the prices to the right cost at most T_j(t−A) ≤ D for t ≤ t_j. The prices to the left cost an amount that falls as t grows. So slots p+1,…,n cover everything (in fact only p+1 and p+2 are used, since t_j > 1 for j ≥ p+2) if, for p ≤ j < n with t_j ≤ 1, the left cost of slot j+1 at t = t_j is at most D.

*6a. j = p.* Left cost: (1/M)(a_p−t)₊ + (1/(2M))(a_{p+1}−t)₊ at t = t_p.

 * Suppose a_p ≥ t. At fixed g, raising a_{p+1} by 4 lowers a_p by 1 and so raises the cost. So take a_{p+1} as large as possible, up to 1. If a_p reaches t first, the second bullet applies. Otherwise a_{p+1} = 1, g ≤ B, and M·cost ≤ (5/4)(B−t) + (1/4)(1−t). Now B−t = D(cM + c/W − 1/W′) and 1−t ≤ D(S − c(2M−8) − 1/W′). The sum increases in c, and at c=1 is (3/2)D(M + 1/W − 1/W′) < (3/4)DM by (0). So cost < D.
 * Suppose a_p ≤ t. The cost is (a_{p+1}−t)₊/(2M). If A ≥ γ := 1 − D(2M+1/W′), then 1 − t_p ≤ 2MD and the cost is ≤ D. If A < γ, then by (1) and (3), a_{p+1} ≤ 5A + 5c·w_p − 4ℓ ≤ 5A + cD(5M + 5/W − 4M + 32), and cD ≤ A/(2M−8). So

       a_{p+1} ≤ κA ,   κ = 5 + (M + 32 + 5/W)/(2M−8) ≤ 5 + (27M/7 + 32)/(2M−8) .      (4)

   We need a_{p+1} ≤ t_p + 2MD = A + 1 − γ. Since κ > 1, A < γ makes κγ ≤ 1 sufficient. By (0), γ = D(M − 8 + 1/W − 1/W′) < (M/2 − 8)/(3M − 8 + 1/W) < (M/2−8)/(7M/2−8). Then κγ ≤ 1 follows from

       (M/2−8)(27M/7+32)/(2M−8) ≤ 7M/2 − 8 − 5(M/2−8) = M + 32 ,

   and the left side is below (27M/7+32)/4 < M + 32, because (M/2−8)/(2M−8) < 1/4.

*6b. j = p+1.* Here T_{p+1} < 1/(2M), so t_{p+1} > A + 2MD. Since B − A ≤ D(M+1/W) < 2MD, a_p ≤ B < t. The left cost is λ_{p+1}(a_{p+1}−t)₊ + λ_{p+2}(a_{p+2}−t)₊.
 * q = 3: 1/T_{p+1} = 4M > S, so t_{p+1} > 1 and nothing is needed.
 * q ≥ 4: the cost is at most (3/(4M))(1−A−2MD), which is ≤ D if A ≥ γ₂ := 1 − (10/3)MD. Now r ≤ 1/16, so S ≤ 3M − 8 + 8M/15 and γ₂ < (S − (10/3)M)/S < (M/5)/(10M/3) = 3/50 if γ₂ > 0. If A < γ₂, (4) gives a_{p+1} < (3/50)κ. For M ≥ 32, κ ≤ 5 + (27·32/7 + 32)/56 < 7.78 (the bound decreases in M). So a_{p+1} < .47 < 14/25 < 2MD < t. Only a_{p+2} costs, at most 1/(4M) < D.

*6c. j ≥ p+2.* 1/T_j > 4M > S, so t_j > 1 and nothing is needed. ∎

## Consequences

* The trade-off is closed in this model. As n → ∞, storing one more number multiplies 1/V by a factor strictly above 2 that tends to 2: 10/3 from k=0 to 1, 2.4 from 1 to 2, 2.17 from 2 to 3. Storing all n prices gives regret 0.
* For k ≥ 1 no message depending on only k prices is optimal; that was proved in [F010_INTERMEDIATE](F010_INTERMEDIATE.md) against both bounds there. What is proved is only this, together with an explicit optimal message made of overlapping neighbour sums.
* The message reads k+2 prices. Whether k+1 can suffice outside the old settled region is open. The old message, which reads k+1, does not.

## Limits

Deterministic, sorted, publicly labelled prices in [1,2], independent fair bits, continuous encoder, worst case. Storage only; computing the message is free. Nothing here concerns learning, networks, or the Vagalinski Conjecture. Novelty has not been assessed beyond two abstracts.

## Checks

[F010f](../../preregistrations/F010f.md) and [F010g](../../preregistrations/F010g.md), both externally timestamped before running. Outputs: `results/F010f/`, `results/F010g/`.

* E1 (.75) hit with ε=1/6, but the attack was weak: on every pair it stayed below 1/S, the known value. E2 (.97) hit. **E3 (.85) missed:** ε=.02 exceeds 1/S, ε=.4 was not seen to.
* F010g seeds the attack at the binding level. G1 (.93) hit: ε=1/5 never exceeds 1/S. G2 (.95) hit: it reaches more than .9999 of 1/S on every pair. G3 (.97) hit: ε=0 reaches the old upper bound. **G4 (.80) missed:** ε=.3 at (7,3) does not exceed 1/S. This proof is written for ε = 1/5 alone and derives no threshold; .2333 was F010f's heuristic. The reviewer's exact check of the same slot schedule found no failure at ε = 3/10 on sampled fibres and a failure at ε = 2/5 (of the schedule, not of the message).
* These are floating-point searches. They support the theorem and do not prove it. Neither run has a closing signature over its outputs.
* Reviewer's own exact-rational check of the slots named in the proof: 2,004 fibres over 12 pairs up to (30,3) and (24,12), 0 failures; the ε=0 control and a tightened target both fail as they should.

**Withdrawn wording (2026-12-17, after review).** "Roughly halves … for every n"; "Relations between prices are worth more than the prices themselves"; the strict inequality in (0); and the claim that this proof uses the limit ε ≤ .2333.
