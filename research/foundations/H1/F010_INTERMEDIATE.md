# F010 · Exact value for most intermediate information budgets

**Status: proof by hand, checked numerically, independent review pending.** No priority claim. Model, notation and lower bound are those of [REVIEW_F010_BLOCK](../../reviews/REVIEW_F010_BLOCK.md): sorted internal prices 1 ≤ a₁ < … < aₙ ≤ 2 with public labels, a continuous message in R^k sent before the public challenge (s,t) ∈ [1,2]², exact deterministic trees, worst-case expected excess cost V(n,k). λᵢ = 2^(−i−1).

## Result

Let 0 ≤ k < n, p = k+1, M = 1/λ_p = 2^(k+2), W = Σ_{i≥p} λᵢ, W′ = W − λ_p, and

    S = Σ_{i<p} 2/λᵢ + 1/λ_p + 1/W = 3M − 8 + 1/W.

**Theorem.** If n = k+1 then V(n,k) = 1/S = 1/(8(2ⁿ−1)). If n ≥ k+2 then

    1/S ≤ V(n,k) ≤ max( 1/S , 1/(2M + 1/W′) ).

The two sides agree exactly when **M − 8 ≤ 1/W′ − 1/W**. That covers every n for k ≤ 2, every k for n ≤ k+2, and (6,3). Elsewhere the upper bound is less than 7/6 of the lower bound. The first unsettled pairs are (7,3) and (7,4).

|k|V(n,k)|n → ∞|
|---|---|---|
|0|1/(4 + 1/W), already reviewed|1/6|
|1|1/(16 + 1/W), W = (1 − 2^(1−n))/4|1/20|
|2|1/(40 + 1/W), W = (1 − 2^(2−n))/8|1/48|

For n=3, k=1 the value is 3/64. The previous upper bound was 3/32.

## The message

Let D* = 1/S and wᵢ = 2D*/λᵢ for i<p, w_p = D*(1/λ_p + 1/W). Then Σ wᵢ = 1. Send the k numbers

    aᵢ/wᵢ + aᵢ₊₁/wᵢ₊₁ ,   1 ≤ i ≤ k .

This is linear, hence continuous. It depends only on the first k+1 prices; **prices after that are ignored.** Its kernel on R^p is spanned by the alternating vector u = (w₁, −w₂, w₃, …). With k=1, n=2 it is 2a₁+a₂; with n=3 it is 5a₁+3a₂ (up to scale). When n=k+1 the numbers are λᵢaᵢ+λᵢ₊₁aᵢ₊₁ up to scale.

## Proof of the upper bound

Work in the closed chamber; this can only raise the supremum. By the reviewed normal form, the decoder may choose, after seeing t, a slot j ∈ {0,…,n}, with regret independent of s:

    R_a(j,t) = Σ_{i≤j} λᵢ(aᵢ−t)₊ + Σ_{i>j} λᵢ(t−aᵢ)₊ .        (B)

**Step 1, ordered disjoint uncertainty.** Fix a message. The possible heads (a₁…a_p) form a segment in direction u. Let Iᵢ = [lowᵢ, highᵢ] be the range of aᵢ on it. Because u alternates in sign, at one end of the segment aᵢ = highᵢ and aᵢ₊₁ = lowᵢ₊₁. Prices there are sorted, so highᵢ ≤ lowᵢ₊₁. The intervals are ordered, do not overlap, and lie in [1,2]. Their lengths are c·wᵢ for one common c ≥ 0, so c = c Σwᵢ ≤ 1. Write A = low_p, B = high_p. Then B − A = c·w_p, and A ≥ 1 + c Σ_{i<p} wᵢ = 1 + cD*(2M−8). All later prices are ≥ a_p ≥ A.

Let D be the claimed upper bound, so D ≥ D* (take D = D* if n = p).

**Step 2, t < A.** If t lies in no interval, the slot counting the intervals to its left has zero regret. If t ∈ Iᵢ with i<p, only index i is uncertain. Choosing slot i−1 or i by the midpoint costs at most λᵢ c wᵢ/2 ≤ D*.

**Step 3, A ≤ t ≤ A + D/W.** Use slot p−1. Earlier prices are ≤ A ≤ t and cost nothing. The rest cost at most W(t−A) ≤ D.

**Step 4, t ≥ A + D/W, and t ≤ A + D/W′ if n>p.** Use slot p. If a_p > t, no later price is below t, and the cost is λ_p(a_p−t) ≤ λ_p(B−A−D/W) ≤ λ_p D*(1/λ_p+1/W) − λ_p D/W ≤ D. If a_p ≤ t, the cost is at most W′(t−A) ≤ D. If n = p, W′ = 0 and every remaining t is covered. **This finishes n = k+1.**

**Step 5, larger t, n ≥ p+1.** For p ≤ j ≤ n put T_j = Σ_{i>j} λᵢ and Q_j = Σ_{p<i≤j} λᵢ, so T_p = W′. For t ≥ A, slot j ≥ p costs at most

    max{ λ_p(B−t)₊ + Q_j(2−t) ,  T_j(t−A) },

since in one world the prices left of the slot and above t, and the prices right of it and below t, cannot both occur. The second entry is ≤ D up to t_j = A + D/T_j, with t_n = ∞. The first entry decreases in t. So the slots p, p+1, …, n cover everything beyond step 4 if, for each p ≤ j < n (only where t_j ≤ 2),

    λ_p(B−t_j)₊ + Q_{j+1}(2−t_j) ≤ D .                         (G_j)

*(G_p).* Q_{p+1} = λ_p/2 = 1/(2M) and 1/T_p = 1/W′. Using B−A = cD*(M+1/W) and 2−A ≤ 1 − cD*(2M−8), the left side is at most

    (1/M)(cD*(M+1/W) − D/W′)₊ + (1/2M)(1 − cD*(2M−8) − D/W′).

If the first bracket is positive this is increasing in c, its slope being D*(8 + 2/W)/(2M) > 0. Take c=1 and use 1 = D*S and D ≥ D*; the bound becomes at most

    D*[ 3/2 + (3/(2M))(1/W − 1/W′) ].

With q = n−k ≥ 2 and r = 2^(−q), 1/W = M/(2(1−r)) and 1/W′ = M/(1−2r), so 1/W′ − 1/W ≥ M/(2(1−r)) ≥ M/2. The bracket is ≤ 3/4. If the first bracket is zero, the expression is ≤ (1 − D/W′)/(2M), which is ≤ D exactly when D ≥ 1/(2M+1/W′). That is the second term of the claimed maximum.

*(G_j), j ≥ p+1 (so q ≥ 3).* Here 1/T_j > 2M and 1/W ≤ 4M/7, so B − t_j ≤ D*(M+1/W) − 2MD < 0. The rest is at most Q_{j+1}(1 − D/T_j), which is ≤ D if D ≥ 1/(1/Q_{j+1}+1/T_j). It suffices that 1/Q_{j+1} + 1/T_j ≥ 2M + 1/W′.
 * j = p+1: Q = 3/(4M). If q = 3, 1/T_j = 4M and the sum 16M/3 exceeds 2M + 4M/3. If q ≥ 4, the sum exceeds 10M/3 and 1/W′ ≤ 8M/7.
 * j ≥ p+2: 1/Q > M and 1/T_j > 4M, so the sum exceeds 5M; 1/W′ ≤ 2M. ∎

**Agreement and the 7/6 factor.** 1/S ≥ 1/(2M+1/W′) is M−8 ≤ 1/W′−1/W. The right side exceeds M/2, so M ≤ 16 always suffices; for q=2 it equals 4M/3. Otherwise the ratio is S/(2M+1/W′) < (3+1/(2(1−r)))/(2+1/(1−2r)) < 7/6, since 4+3/(1−r) ≤ 7/(1−2r). ∎ The lower bound is the reviewed block bound for k singletons and one tail block.

## What it means, and what it does not

* The best summary is not a subset of the prices. It is a chain of **overlapping neighbour sums**, which makes each remaining uncertainty fall in its own separate interval, so one later question can hit at most one of them.
* In the settled region nothing about the tail is worth sending. Outside it the tail's own ignorance cost 1/(2M+1/W′) exceeds 1/S, so *this* message is suboptimal or the lower bound is loose. Which one is open.
* Deterministic, sorted, known labels, fair independent bits, prices in [1,2], continuous encoders. Storage only: no cost of discovering prices. No statement about learning, networks or the broader conjecture.
* Related continuous-measurement work (arXiv 2412.06468, 2610.33781) was found by title only and has not been read. Novelty unassessed.

## Checks and forecast ledger

Local registrations, committed before each run, **not externally timestamped**: [F010c](../../preregistrations/F010c.md), [F010d](../../preregistrations/F010d.md), [F010e](../../preregistrations/F010e.md).

* Q1 (.97) hit: exact rationals, n=1…6, k=n−1. Same-sign and unweighted kernels exceed the bound for every n ≥ 2. Constant message gives 3/20, full storage 0.
* Q2 (.35) hit: a linear search at (3,1) found 3/64 before the formula was known; several different weights reach it, so the optimal message is not unique.
* R1 (.96) hit, but its bound U = 1/(1/W′+2/(3λ_p)) was loose: the message met 1/S on all four pairs. Superseded by the theorem above. Swapped weights 3a₁+5a₂ exceed 3/64.
* R2 (.40) hit at (4,1): best 0.048535 on a t grid. It lies *below* 7/144 = 0.048611 only because the grid misses the worst t; the lower bound is proved.
* Z1 (.95) hit: 36/36 pairs with n ≤ 9, 0 violations, exact value at the extremal level equals the claim, boundary at (7,3),(7,4) as predicted. The 1%-tightened control fails on all 36.

Source: `experiments/f010{c,d,e}.py`, outputs `results/F010{c,d,e}/`.
