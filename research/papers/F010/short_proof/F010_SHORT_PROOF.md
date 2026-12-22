# Reading K of n sorted prices: a short proof

*Self-contained. 22 December 2026. Status: proved by me, checked in exact arithmetic for small cases; independent review requested. Nothing here has been published. The existing manuscript and its proof are unchanged.*

## 1. The problem
There are n unknown prices 0 ≤ a₁ ≤ … ≤ aₙ ≤ 1, with weights λ_i = 2^{−(i+1)}. A **reader** looks at K of them, one after another; which one it looks at next may depend on what it has seen. Then a threshold t ∈ [0,1] is revealed, and a **decoder** chooses a slot j ∈ {0,…,n}. The cost is

  c_a(j,t) = Σ_{i≤j} λ_i (a_i − t)⁺ + Σ_{i>j} λ_i (t − a_i)⁺.

(With all prices known the cost is 0.) The **regret** of a reader is the largest cost over all lists a and thresholds t, when the decoder does as well as it can from what was read. We ask for the smallest regret in two versions:

- **A(n,K):** reads and slot are chosen without randomness.
- **A\*(n,K):** reads are chosen without randomness; the *slot* may be drawn at random after t is known. The cost is then the expected cost, and the list and t do not depend on the draw.

Write x = 2^{−m} and

  U(m) = (1−x)/(6−4x) for the first version, U\*(m) = (1−x)/8 for the second.

So U(1) = 1/8 and U\*(1) = 1/16. Both increase with m, U < 1/6 and U\* < 1/8. Put U(0) = U\*(0) = 0.

**Theorem.** For 1 ≤ K < n,

  **1/A(n,K) = 2^K/U(n−K) + (1/U(1)) · (2^{K−2} + 2^{K−4} + …)**,

where the sum runs over the terms 2^{k−1} with k = K−1, K−3, … ≥ 1 (empty for K = 1). The same holds for A\* with U\* in place of U.

*Example.* A(3,2): 4·8 + 8 = 40, so A = 1/40. A\*(3,2): 4·16 + 16 = 80, so A\* = 1/80.

Below, U stands for either version, and H(n,K) for the value claimed, with H(n,n) = 0 and H(n,0) = U(n). Three facts about U are used: it does not decrease; U(m) ≤ 2U(1); and hence U(m) ≤ 3U(1).

## 2. What it costs not to know a run
Let positions i+1,…,i+m be unread, and let the neighbouring known values be lo and hi (0 and 1 at the ends of the list). Call this a *run*. Its weights sum to W·2^{−i} with W = (1−2^{−m})/2.

**Lemma 1.** (a) If the known values are exactly those outside certain runs, the smallest guaranteed cost is the maximum over the runs of 2^{−i}(hi − lo)U(m).
(b) For a single run this cost is already forced by two lists: both have the known values outside the run, one is constant lo on the run and the other constant hi.

*Proof.* Different runs lie in intervals [lo,hi] that overlap at most in end points. If t is inside no open interval (lo,hi), the decoder knows for every i whether a_i ≤ t or a_i ≥ t, and pays 0 at the right slot. So let t = lo + θ(hi−lo) with 0 < θ < 1. Prices left of the run are below t, prices right of it above. Choosing a slot outside the run costs at least as much, for every possible list, as the nearest end of the run. So consider slots inside the run and scale: weights by 2^i, prices so that lo = 0 and hi = 1. Let P_j be the sum of the first j scaled weights of the run and T_j = W − P_j.

*What slot j costs.* The list that is constant 0 on the run costs T_jθ, the list constant 1 costs P_j(1−θ). No list costs more than the larger of the two: if q of its prices on the run are below t, then slots j ≥ q pay only for prices above t, at most P_j(1−θ), and slots j ≤ q pay only for prices below t, at most T_jθ.

*No randomness.* The best guaranteed cost at θ is min_j max(P_j(1−θ), T_jθ), and by the previous paragraph the two constant lists force it. As θ grows the first term falls and the second rises, P_j increases in j and T_j decreases. So the largest value over θ is attained where some slot's rising part meets the next slot's falling part, T_jθ = P_{j+1}(1−θ), and it equals max_j (1/T_j + 1/P_{j+1})^{−1}. For j = 0 this is 1/(1/W + 4). For j ≥ 1 we have T_j < 1/4 and P_{j+1} ≤ W, so the bracket is larger and the value smaller. With W = (1−x)/2, 1/(4 + 1/W) = (1−x)/(6−4x) = U(m).

*Random slot.* A mixture has a mean X = E[P_j]. The two constant lists cost (W−X)θ and X(1−θ), whose maximum is at least Wθ(1−θ), with equality at X = Wθ. Conversely, take the two neighbouring slots j, j+1 with P_j ≤ Wθ ≤ P_{j+1} and mix them so that X = Wθ. A list with q prices below t has either q ≤ j, and then both slots pay at most P(1−θ), in the mean X(1−θ); or q ≥ j+1, and then both pay at most Tθ, in the mean (W−X)θ. Both are Wθ(1−θ). The largest value over θ is W/4 = (1−x)/8 = U\*(m), at θ = 1/2. ∎

*Remark.* For given reads, (b) says that two worlds suffice to force the regret, also when the slot may be drawn at random. That is a statement about the decoder, for reads fixed in advance by a deterministic rule. Section 5 says what it does and does not give for random reads.

## 3. Lower bound
Let D = H(n,K). Define a list w by w₀ = w₁ = 0 and w_{k+1} = w_{k−1} + D·2^{k−1}/U(1) for k = 1,…,K, and let positions after K+1 repeat w_{K+1}. Unrolling, w_K = (D/U(1))·(2^{K−2} + 2^{K−4} + …), so the definition of H says exactly

  1 − w_K = D·2^K/U(n−K).  (∗)

*w is a legal list.* It does not decrease, since w_{k+1} − w_k is a multiple of (2^{k−1} + 2^{k−3} + …) − (2^{k−2} + 2^{k−4} + …) ≥ 0. And w_{K+1} = w_{K−1} + D·2^{K−1}/U(1) ≤ w_K + D·2^K/U(n−K) = 1, because U(n−K) ≤ 2U(1).

*K+1 pairs of lists.*
- For k = 1,…,K: the two lists equal to w except that position k is lowered to w_{k−1} or raised to w_{k+1}.
- One more: the two lists equal to w up to position K and constant after it, at w_K or at 1.

All are legal lists. **Each pair costs at least D when it is not told apart.** For k ≤ K, apply Lemma 1(b) to the run {k}: 2^{−(k−1)}(w_{k+1} − w_{k−1})U(1) = D. For the last pair, the run K+1,…,n: 2^{−K}(1 − w_K)U(n−K) = D by (∗).

**No reader tells all K+1 pairs apart.** Follow the reader while it sees the values of w. It looks at a set S of K positions. If some k ≤ K is not in S, both lists of pair k agree with w on S, so the reader does exactly the same on them. If S = {1,…,K}, this holds for the last pair. So some pair is not told apart, and the regret is at least D. ∎

## 4. Upper bound
**Two ways to begin.** Suppose readers with fewer prices are at hand. After reading a_p = v, the prices to the right of p form the same problem with n−p prices, on [v,1], with weights scaled by 2^{−p}: every cost there is multiplied by 2^{−p}(1−v). By Lemma 1(a) the regret is the maximum over the parts.

*(R1)* Read a₁, then use the best reader for (n−1, K−1) on the rest. Regret at most H(n−1,K−1)/2.

*(R2)* For K ≥ 2 read a₂ = v. If v is below a bound c, leave a₁ unread (cost at most c·U(1)) and spend all K−1 reads on the rest. Otherwise read a₁ and spend K−2 reads on the rest. Regret at most max( c·U(1), H(n−2,K−1)/4, (1−c)·H(n−2,K−2)/4 ). With y = H(n−2,K−2)/4 and c = y/(U(1)+y), the first and third terms are equal, and 1/(c·U(1)) = 1/y + 1/U(1).

**Claim.** Some reader has regret at most H(n,K), for all 0 ≤ K ≤ n. By induction on n. K = 0 is Lemma 1; K = n is clear.

*K odd:* use (R1). The exponents in the sum are k−1 with k even, k = K−1,…,2, so halving matches term by term: 1/H(n,K) = 2/H(n−1,K−1).

*K even:* use (R2). The sum for H(n,K) consists of the term k = 1, which is 1/U(1), and four times the sum for H(n−2,K−2). So 1/H(n,K) = 4/H(n−2,K−2) + 1/U(1) = 1/y + 1/U(1), and the first and third terms equal H(n,K). It remains to see that **H(n−2,K−1)/4 ≤ H(n,K)**. If n = K+1 the left side is 0. Otherwise its reciprocal is at least

  4·2^{K−1}/U(n−K−1) ≥ 2·2^K/U(n−K),

and the reciprocal of the right side is 2^K/U(n−K) + (1/U(1))(2^{K−2} + 2^{K−4} + …) < 2^K/U(n−K) + 2^K/(3U(1)) ≤ 2·2^K/U(n−K), since U(n−K) ≤ 3U(1). ∎

Sections 3 and 4 together prove the Theorem.

## 5. What this does not say
**Random reads.** Let A°(n,K) be the smallest regret when the *reads* may be random too (a mixture of readers; the list and t are fixed before the draw; expected cost). Trivially A° ≤ A\* ≤ A. The proof of section 3 gives only

  **A\*(n,K)/(K+1) ≤ A°(n,K) ≤ A\*(n,K).**

*Lower bound.* Take w and the K+1 pairs of the second version, with D = A\*(n,K), and let q_i be the probability that the reader, seeing the values of w, reads no position at which the lists of pair i differ from w. These sets of positions, {1},…,{K},{K+1,…,n}, are disjoint, and the reader looks at K positions, so in every draw at least one is missed: Σ q_i ≥ 1. Hence q_i ≥ 1/(K+1) for some i. Take the threshold halfway between lo and hi of that pair. When the set is missed the reader treats both lists alike, and every slot costs the two lists together at least 2D (by the proof of Lemma 1: T_jθ + P_j(1−θ) = W/2 at θ = 1/2, twice W/4). So the two expected costs add up to at least 2D·q_i, and one of them is at least D/(K+1). ∎

**The exact value of A° is not known to me.** In particular, "two worlds suffice" fails for random reads: with two prices of weight 1, one read decided by a fair coin, the lists (0,0), (0,1), (1,1) force cost 1/6 together and at most 1/8 in pairs.

**Average cost** instead of worst cost, and other weights, are not covered.

## 6. Why it works, and how far that reaches
Reads must *hit* every run that is too expensive, and runs are intervals. For intervals, the least number of points that hit them all equals the largest number of pairwise disjoint ones (a classical fact, usually credited to Gallai). So for a single list w, the regret that K well-chosen reads cannot avoid equals the best "K+1 disjoint runs, each this expensive". The proof displays the best list and its K+1 runs.

**For any positive weights** this gives a lower bound: with c(run) the cost of a run of unit height,

  A ≥ max over K+1 disjoint runs of 1 / (largest sum of 1/c over runs in a chain with a gap between neighbours),

since the end values of a chain must fit into [0,1]. In F010 the longest chain is the tail with every second single position before it. That is where the sum over every *second* power of 2 comes from.

**It is not always the truth.** For four prices with equal weights and two reads, the bound gives 2/7, while exact play on a price grid shows that at least 1/2 is unavoidable. There, *not knowing in advance* which list one faces costs extra. In F010 it costs nothing. In the language of query complexity: disjoint pairs are block sensitivity, the best single list is certificate complexity, adaptive reading is decision-tree depth (Nisan 1991, from memory). The first two agree here because runs are intervals, for every choice of weights. That the third agrees as well is special to some weights. In small exact tests it held for weights q^k with q = 1/3, 1/2, 2/3, 3/2, 2 and failed for q = 3/4, 4/5 and 1.

## 7. Checks
Exact fractions, by direct evaluation of the cost, for 1 ≤ K < n ≤ 9 and both versions: all lists legal, all pairs cost at least H, no K positions separate all pairs, and with 1.01·H the construction fails, as it must. The inequality of section 4 to n = 40. For K ≥ 2 the first version equals the closed form of the manuscript, 3(1−x)/(26M − e − (20M − e)x) with x = 2^{−(n−K)}, M = 2^K and e = 8 for even K, 16 for odd K.
