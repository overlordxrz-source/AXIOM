# Random reads: two prices solved in two timing models, and what generalises
*23 December 2026. Sections 1 to 4 were written and timestamped **before** the package `F010_two_prices.zip` was opened. I knew from ChatGPT's covering message its two numbers, 0.02536 and 0.02680, and that there are two timing models; nothing of its derivation. Also known since 22 December: our own [independent reviewer](../../reviews/REVIEW_F010_SHORT_PROOF.md) had found 0.02536 numerically, with the right formula, and said so; my note to share still said "the exact value is not known to me". Not independently reviewed.*

Notation as in the [short proof](../../papers/F010/short_proof/F010_SHORT_PROOF.md): weights λ, P_j = λ₁+…+λ_j, slot j pays λ_i(a_i−t)⁺ for i ≤ j and λ_i(t−a_i)⁺ for i > j.

## 1. When does the adversary move?
The order of moves changes the value, so it is part of the problem.
|model|the adversary knows, when it chooses …|value for n = 2, K = 1|
|---|---|---|
|**I** (the definition of A° in the note)|list and threshold: only the strategy|**0.0253570**|
|**II**|list: only the strategy; threshold: also what was read, not the slot|**0.0268031**|
|III|list and threshold: also what is going to be read, not the slot|A\*(2,1) = 1/32|
|IV|also the slot|A(2,1) = 1/16|

## 2. Model I, two prices
Read price 1 with probability p, else price 2. Given that a₁ < t was read, choose slot 2 with probability x(t), else slot 1. Given that a₂ ≥ t was read, choose slot 1 with probability y(t), else slot 0. In all other cases the right slot is known.
**Interior prices are never worse.** The rules look only at the side of t. If q prices lie below t, slot j pays at most (P_j−P_q)(1−t) for j > q and (P_q−P_j)t for j < q, and the step list with q zeros and then ones pays exactly that and is read the same way. So three lists decide:
R₀₀ = p(1−x)t/8, R₀₁ = p·x(1−t)/8 + (1−p)(1−y)t/4, R₁₁ = (1−p)y(1−t)/4.
For fixed p and t the best x, y give the largest of three numbers (all three lists; the first two; the last two):

  F(p,t) = max{ [p(1−t) + 2(1−p)t]/8 · t(1−t)/(1−t+t²), p·t(1−t)/8, (1−p)·t(1−t)/4 }.

*Reason.* Setting all three equal gives the first number, V. That is allowed when V ≤ pt/8 and V ≤ (1−p)(1−t)/4. If not, one of x, y sits at its end and two lists decide. Each number is a lower bound by itself (weights on the lists), so the largest is the value.
**A° = min over p of max over t of F(p,t).** F is a maximum of functions linear in p, so max over t is convex in p. The second number is largest at t = 1/2, where it is p/32 and grows with p. The first has its maximum near t = 0.43 and falls with p there. The minimum is where they meet: **p = 0.811423, A° = p/32 = 0.0253570.** The adversary mixes two thresholds.

## 3. Model II, two prices
Now the threshold may follow the read. For the pair (0,0), (0,1) after reading price 1, put α = sup_t (1−x(t))t and β = sup_t x(t)(1−t). A rule x with these two numbers exists exactly when α/t + β/(1−t) ≥ 1 for all t, that is √α + √β ≥ 1. In the same way γ, δ after reading price 2. So minimise the largest of pα/8, pβ/8 + (1−p)γ/4, (1−p)δ/4. All three equal V at the best rule; with A = √(p/8), B = √((1−p)/4), v = √V this says (A−v)² + (B−v)² = v², so

  **V(p) = (A + B − √(2AB))²**, least at p = 0.812815: **0.0268031.**

**Interior prices.** Here a rule that looks only at the side of t is not enough. Use *scaled* rules: after a₁ = v, play x at (t−v)/(1−v); after a₂ = u, play y at t/u. The cost after reading price 1 is then (1−a₁)h((a₂−a₁)/(1−a₁)), where h(z) is a supremum of functions convex in z, so h is convex; and s·h(z/s) is jointly convex in (s,z) when h is convex. So the total expected cost is a convex function of the list, and it is largest at a corner of {0 ≤ a₁ ≤ a₂ ≤ 1}: (0,0), (0,1) or (1,1). ∎

## 4. What generalises
**Theorem (step lists).** Any n, any positive weights, any K. Let the *set* of read positions be drawn at random in advance (no adaptivity). In models I and II the smallest regret does not change if the adversary may only use the n+1 step lists 0,…,0,1,…,1.
*Proof.* Model I: the argument of section 2, word for word. Model II: given rules for the step lists, use them scaled inside each unread run. For a set S the cost is the largest over the runs of (hi−lo)·h((prices−lo)/(hi−lo)), with h convex; so it is convex in the list, also after averaging over S. A convex function on {0 ≤ a₁ ≤ … ≤ aₙ ≤ 1} is largest at a corner, and the corners are the step lists. ∎
**Corollary.** With one read there is nothing to adapt to. So for K = 1 this gives the exact value for every n and all positive weights: a linear program with n+1 lists for each threshold.
**Where it stops.** For K ≥ 2 a reader may choose its second position after seeing the first value. Then the cost need not be convex in the list, and step lists are too easy (they can be found by halving). So the program gives an upper bound for A°(n,K), not the value.

**Forecasts, before computing:** A°(n,1)/A\*(n,1) falls with n, from 0.811 to a limit between 0.6 and 0.75 (.6). For (3,2) random sets chosen in advance beat the best adaptive reader without random reads, 1/80 (.6). For all K < n ≤ 6 they do (.4). ChatGPT's two values are right (.95, both agree with mine to the printed digits); its proof for model I has no gap (.85), for model II (.7; the interior prices are where I would expect one).
Check of sections 2 and 3 by a linear program with interior prices and all slots: [r1.txt](../../../results/F010_RANDOM/r1.txt).
