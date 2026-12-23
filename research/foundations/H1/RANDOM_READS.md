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

---
*Everything above is as stamped (receipts `research/stamps/RANDOM_READS_blind`). Below: written after opening the package.*

## 5. ChatGPT's derivation: verdict
Package: [`research/external/f010_two_prices_2026-12-22/`](../../external/f010_two_prices_2026-12-22/). I read and attacked it before running its checker. **I found no error.**
- **Timing.** Its two models are my models I and II, stated correctly. It also says correctly that an adversary who may choose the *list* after learning which price is read brings the value back to 1/32.
- **Three lists, both extensions to interior prices, optimality in both models:** correct. The rescaling is the same idea as mine; its proof by interpolation is simpler than my convexity argument, mine covers more prices. It had caught the unscaled rule as its own mistake; my random lists confirm that the unscaled rule fails (0.0387).
- **Exact values.** Model I is a root of 63280x³ − 4624x² + 116x − 1, model II of 8192x⁴ − 9216x³ + 640x² − 48x + 1 (mine, by elimination).
- **The simple certificate** 169/6250 = 0.02704 with the reader 4/5, 1/5: correct in both models, and the easiest thing to quote.
- **Its section 4**, a separate proof of the deterministic values with a reader in two rounds: correct, 812 of 812 cases exactly. It says the widths "sum to 1"; for odd K they sum to 1 − a₁, which only helps. The two-round reader is **not new here**: it is the "two-batch reader" [reviewed on 19 December](../../reviews/REVIEW_PROP1_TWOBATCH.md). ChatGPT could not know that.
- **Credit.** The number 0.02536 was found first by our reviewer on 22 December, numerically. The first proof of both values, and the second timing model, are ChatGPT's. My sections 2 and 3 are a blind repetition with the numbers known.
Outputs: [their checker](../../../results/F010_RANDOM/their_checker.txt), [my attack](../../../results/F010_RANDOM/r2.txt).

## 6. Random reads always help
**Theorem (strict gain).** For all 1 ≤ K < n and F010's weights, A°(n,K) < A\*(n,K), in models I and II.
*Proof.* Let R be the best reader without random reads: for K = 1 it reads position 1; for odd K ≥ 3 it reads position 1 and goes on with K−1 reads on the rest; for even K it reads position 2, sees v, and reads position 1 only if v ≥ c. It is enough to find a reader R′ whose cost is at most A\* − η, for some η > 0, on every list where R costs more than A\* − δ. Then R with probability 1−ε and R′ with probability ε has regret below A\* for small ε, since R′ costs at most 1 elsewhere.
- *Even K.* R costs vU\*(1) or something strictly smaller than A\* if v < c, and at most (1−v)y if v ≥ c, with cU\*(1) = (1−c)y = A\*. (The middle term is strictly smaller because 1/A\* < 2^{K+1}/U\*(n−K).) So R is near its worst only when v is near c. R′ does not look at position 2, **assumes** a₂ = c, reads position 1, and spends its other K−1 reads on positions 3,…,n as the best reader for n−2 prices would. On the lists in question the assumption is nearly true and costs next to nothing, and the rest costs at most about (1−c)·H(n−2,K−1)/4 < (1−c)·H(n−2,K−2)/4 = A\*.
- *Odd K ≥ 3.* Read position 1 and use the even case for the rest.
- *K = 1.* R is near its worst only when a₁ is near 0 and the other prices are nearly all 0 or nearly all 1. R′ reads position 2 and assumes a₁ = 0 and all later prices equal to a₂. ∎

*My first version was wrong for K = 1:* it had R′ read position 2 without assuming anything about position 1. The check showed the regret rising by 2%. Kept as control. Check with 2% of R′: 0.980 to 0.989 of A\* in [all eight cases](../../../results/F010_RANDOM/r4.txt).
**The lesson is general:** a second reader helps because it *assumes* what the first reader's worst case would look like, and saves the read.

## 7. How much? (numeric)
|one read, n prices|model I / A\*|model II / A\*|
|---|---|---|
|2|.811|.858|
|3|.742|.774|
|5|.687|.714|
|8|.669|.698|

These are linear programs that are exact by section 4 up to the grid of thresholds. ~~**Conjecture:** for one read and many prices the value in model I tends to 1/24, which is 2/3 of A\* (at n = 13: 0.0416613 against 0.0416667).~~ **WITHDRAWN 23 December: false.** The independent reviewer found that my nine thresholds skip the ones the adversary needs (0.467 and 0.4925). My own check in exact fractions: the adversary guarantees 0.0416762 at n = 14 and 0.0416789 at n = 20, both above 1/24 = 0.0416667 ([output](../../../results/F010_RANDOM/r5.txt)). The limit is about 0.04168; no closed form is known to me. *Values in this section are lower bounds, because a grid of thresholds restricts the adversary.*
**Random sets drawn in advance beat the best reader that adapts but does not randomise**, in all six cases with 2 ≤ K < n ≤ 5: .86 to .93 of A\* in model I, .92 to .99 in model II.
**Adaptive random readers** can do much better still, perhaps: with prices restricted to a grid the program gives at least .47 of A\* for (3,2) and .44 for (4,2). These are lower bounds for the value; the truth lies between them and .93 or .91.
[Numbers](../../../results/F010_RANDOM/).

**Forecasts scored.** Ratio falls with n to a limit between .6 and .75: hit. Random sets beat 1/80 at (3,2): hit. For all K < n ≤ 6 (.4): holds up to n = 5, n = 6 not computed. ChatGPT's values and both proofs: hit.

## 8. What this is not
- It says nothing about *learning*. It is a fact about reading sorted lists under uncertainty.
- The value of A°(n,K) for K ≥ 2 is open, and so is the limit in section 7.
- Whether any of this is new is not checked. That randomisation and adaptivity can be traded against each other is a classical subject.
- The manuscript and the shared note are unchanged until this has been reviewed.
