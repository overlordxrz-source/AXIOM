# Independent review: random reads (RANDOM_READS.md and ChatGPT's F010_two_prices.md)

**Reviewer.** Claude (Opus 5.6), a fresh subagent with no shared context, 23 December 2026. I wrote none of the reviewed files. Objects: `research/foundations/H1/RANDOM_READS.md` (commit fc3f458), `research/external/f010_two_prices_2026-12-22/F010_two_prices.md` (read as data), `experiments/f010_random/`, `results/F010_RANDOM/`. This file is the only one I wrote in the repository; scripts ran in a scratch directory and are in the appendix. No network.

**Labels.** *Proved*: argument given here or checked line by line. *Exact*: rational arithmetic. *LP*: floating-point linear programs (HiGHS). An LP on finitely many thresholds restricts the adversary, so it gives a **lower** bound. *Certified upper*: a fixed reader evaluated on all of [0,1] by bisection with a Lipschitz constant; floating point, so not a formal proof.

## Verdicts

| item | verdict |
|---|---|
| 1. n = 2, K = 1, both timing models | **Correct**, both values rederived. One formula lacks its range (finding 4). |
| 2. Step-list theorem (section 4), models I and II, any positive weights | **Correct.** One line missing in the proof (finding 6). |
| 3. Strict gain (section 6), models I and II, all 1 ≤ K < n | **Theorem correct.** The proof has three unwritten steps, all short and supplied here (finding 3). No compactness argument is needed. |
| 4. Section 7 | **The 1/24 conjecture is false** (finding 1, exact). The other claims are true, but the note's evidence for "random sets beat A\*" bounds the wrong side; I supply upper bounds (finding 2). |
| 5. ChatGPT's section 4 | **Correct**, apart from the known slip for odd K. The note's "812 of 812 cases" did not test the reader; my simulation does (finding 5). |

ChatGPT's sections 1 to 3 and its rational certificate 169/6250 are also correct as written; I checked every displayed formula by hand.

## Findings, most serious first

**How to apply the changes.** Sections 1 to 4 of the note are declared "as stamped", and the timestamp covers exactly that text. So the replacements for the header and for sections 3 and 4 (findings 4, 6 and the header line in 7) should go into a dated correction below the line "Everything above is as stamped", not into the stamped text. Sections 5 to 8 can be edited directly, with the withdrawn conjecture marked as withdrawn.

### 1. The conjecture of section 7 is false: the limit is about 0.041679, not 1/24 = 0.041667
The check in `r4` used nine thresholds in steps of 0.02. They skip the places where the adversary gains, near t = 0.4925 and t = 0.467.

**Proof.** Model I, one read, first in the limit of many prices. Put y = 2^{−q} for the step list with q zeros (y = 0 for the list of zeros). Up to a factor 1/2, a slot is a guess y′ that costs (1−t)(y−y′)⁺ + t(y′−y)⁺. Reading position i tells whether y ≤ 2^{−i}. Let p₁ be the probability of reading position 1 and u = t(1−t).
- *Lists q = 0, 1, ∞ with weights t/(1−t), 1, (1−t)/t.* Reading position 1 leaves expected cost ½(1−t), any other position ½t (before dividing by the sum of the weights, (1−u)/u). So 4·A° ≥ F₃(p₁,t) = [p₁(1−t) + (1−p₁)t]·u/(1−u).
- *Lists q = 0, 1, 3, ∞ with weights t/(1−t), 1, 1−t, (1−t)²/t.* The sum is again (1−u)/u. Position 1 leaves ½(1−t)(1−t/4), positions 2 and 3 leave ½(t + (1−t)²/4), positions 4 and later leave more if t > 1/4. So 4·A° ≥ F₄(p₁,t) = [p₁(1−t)(1−t/4) + (1−p₁)(t + (1−t)²/4)]·u/(1−u).

At t = 1/2 the factor u/(1−u) is 1/3 with derivative 0, and F₃ = 1/6. If p₁ > 1/2, F₃ exceeds 1/6 for t slightly below 1/2; if p₁ < 1/2, for t slightly above. If p₁ = 1/2, F₄ = ½[1 + (1−t)(1−2t)/4]·u/(1−u), which exceeds 1/6 for t slightly below 1/2. So every p₁ costs more than 1/6, and by continuity on [0,1] the minimum over p₁ is more than 1/6. ∎

**Numbers.**
- *Exact, limit:* t = 123/250 in F₃ and 467/1000 in F₄ give limit ≥ 0.0416788.
- *Exact, finite n* (the same two weightings, mixed): A°(12,1) ≥ 0.0416679, A°(13,1) ≥ 0.0416734, A°(14,1) ≥ 0.0416761, all above 1/24 = 0.0416667. A°(n,1) does not decrease with n (restrict to lists with a_{n+1} = 1), so A°(n,1) > 1/24 for **all n ≥ 12**.
- *Control:* t = 1/2 alone gives 0.0416616 at n = 14, below 1/24. My program also returns the note's 0.0416613 at n = 13 on the note's nine thresholds.
- *Certified upper, all n ≥ 3:* the reader p = (0.51981, 0.15464, 0.32555) on positions 1, 2, 3 has regret ≤ 0.041681.
- So the limit lies in **[0.0416788, 0.041681]**, that is 0.66686 to 0.66690 of A\*. Numerically it is 0.0416789, where the best F₃ and F₄ meet; I have not proved that value.

What survives: the limit is *at least* 1/24 (t = 1/2 and three lists), and "2/3 of A\*" is right to three digits.

**Replace** "**Conjecture:** for one read and many prices the value in model I tends to 1/24, which is 2/3 of A\* (at n = 13: 0.0416613 against 0.0416667)." **by** "For one read and many prices the value in model I tends to a limit between 0.0416788 (proved) and 0.041681 (numeric), about 0.6669 of A\*. *Withdrawn: my first version conjectured the limit 1/24. That is false: A°(n,1) > 1/24 for all n ≥ 12 ([review](../../reviews/REVIEW_RANDOM_READS.md), finding 1). My check had used nine thresholds and missed those near 0.4925 and 0.467.*"

**Add** to "Forecasts scored": "In `r4`: limit 1/24: miss. One threshold 1/2 enough for large n: miss."

### 2. Section 7: a grid of thresholds bounds from below, so it cannot show that random sets *beat* A\*
With fewer thresholds the adversary is weaker, so every number of `r3` is a lower bound for the quantity it names. For the table this is harmless. For "beat" it is the wrong side, and in model II the margin is only 1 to 2%. The statement is nevertheless **true**. Brackets for the best random sets, as fractions of A\* (lower: LP; upper: certified):

| (n,K) | model I | model II |
|---|---|---|
| (3,2) | .9316 to .9337 | .9871 |
| (4,2) | .9082 to .9103 | .9623 to .9644 |
| (4,3) | .8966 to .8987 | .9529 |
| (5,2) | .8933 to .8974 | .9533 to .9574 |
| (5,3) | .8632 to .8673 | .9196 to .9238 |
| (5,4) | .9231 to .9272 | .9827 |
| (6,2) | .886 to .897 | .947 to .958 |
| (6,3) | .849 to .860 | .910 to .921 |
| (6,4) | .899 to .910 | .961 to .972 |
| (6,5) | .915 to .926 | .9742 |

The single numbers for K = n−1 in model II come from a second method. If position i is the only unread one, with probability P_i, put m_i = P_iλ_i. The cost is m_iα_i² on the list with i zeros and m_i(1−α_i)² on the list with i−1 zeros, so the values follow from a small recursion without thresholds. They lie inside the LP brackets.

One read, model I: n = 3 .7414 to .7417, n = 5 .6871 to .6874, n = 8 .6692 to .6696. Model II: n = 3 .7735 to .7740, n = 5 .7144 to .7149, n = 8 .6985 to .6991. Control n = 2: .8110 to .8121 and .8572 to .8583, around the proved .81142 and .85770.

**Replace**
- "These are linear programs that are exact by section 4 up to the grid of thresholds." **by** "By section 4 the step lists suffice. The programs use finitely many thresholds, so the numbers are lower bounds; the review's upper bounds differ by less than 0.001."
- "**Random sets drawn in advance beat the best reader that adapts but does not randomise**, in all six cases with 2 ≤ K < n ≤ 5: .86 to .93 of A\* in model I, .92 to .99 in model II." **by** "**Random sets drawn in advance beat the best reader that adapts but does not randomise**, in all ten cases with 2 ≤ K < n ≤ 6: .85 to .94 of A\* in model I, .91 to .99 in model II (numeric; the upper bounds are from the [review](../../reviews/REVIEW_RANDOM_READS.md), my own program gave only lower bounds)."
- "**Adaptive random readers** can do much better still, perhaps: with prices restricted to a grid the program gives at least .47 of A\* for (3,2) and .44 for (4,2). These are lower bounds for the value; the truth lies between them and .93 or .91." **by** "**Adaptive random readers:** whether they do better than random sets is not known here. With prices and thresholds restricted to a grid the program gives at least .47 of A\* for (3,2) and .44 for (4,2) in model I. The truth lies between these and .934 or .911."
- In "Forecasts scored", "holds up to n = 5, n = 6 not computed" **by** "hit (n = 6 computed in the review)".

*(My own adaptive LP, written from the adversary's side, gives the same .4138, .4727 and .4408, and slightly more with other grids: .481 for (3,2), .4416 for (4,2).)*

### 3. Section 6 is right, but three steps are not written
I attacked each step. What the text leaves out:

**(a) Even K, uniformity.** The claim that R′ is good on *all* lists with a₂ near c needs two facts.
- For a fixed slot and t the cost changes by at most (Σλ_i)·max|a_i−b_i| ≤ ½·max|a_i−b_i| when the list changes from a to b.
- R′ must be told what to do when it sees a₁ > c or a₃ < c, which contradicts its assumption.

Let R′ replace a₁ by min(a₁,c) and a_i by max(a_i,c) for i ≥ 3. It then plays exactly as on the legal list a′ with a′₂ = c, where Lemma 1(a) bounds its cost by (1−c)H(n−2,K−1)/4. If |a₂−c| ≤ s, then |a_i−a′_i| ≤ s for all i, so its cost on a is at most (1−c)H(n−2,K−1)/4 + s/2. This is uniform, with explicit constants; no compactness is needed. Also, R above A\*−δ forces |a₂−c| ≤ Cδ, because the first and third terms are linear in v and the middle term stays below A\* by a fixed amount.

**(b) K = 1, "near its worst only when".** This depends on R's own slot mixture and deserves a line. Let W = λ₂+…+λ_n, θ = (t−a₁)/(1−a₁), z_i = (a_i−a₁)/(1−a₁). R costs (1−a₁)g with g ≤ Wθ(1−θ), so near the worst case a₁ ≈ 0 and θ ≈ 1/2. As λ₂ > W/2, R then mixes slots 1 and 2 only.
- If z₂ ≥ θ, then g = Wθ(z₂−θ), which forces z₂ ≈ 1 and hence all later prices ≈ 1.
- If z₂ < θ, then g = (λ₂−Wθ)(θ−z₂) + Σ_{i≥3} λ_i(θ−z_i)⁺. All coefficients are positive and sum to W(1−θ), which forces every z_i ≈ 0.

All of this is linear, with constants that depend on n.

**(c) Model II.** The mixture argument is worded for one threshold. It carries over because in model II the regret of the mixture on a list is at most (1−ε)·sup_t cost(R) + ε·sup_t cost(R′), and the two cases (list near the worst of R, or not) are cases about the list alone.

**Edge cases checked.** K = 2, n = 3: c = 1/5, and R′ reads positions 1 and 3, leaving nothing unknown but a₂. K = n−1: H(n−2,K−1) = 0. K = 2: H(n−2,0) = U\*(n−2) > U\*(n−3)/2 = H(n−2,1). In general H(m,k+1) < H(m,k), from the formula. The middle term: 4/H(n−2,K−1) ≥ 2^{K+1}/U\*(n−K) > 1/A\*, strict because the sum 2^{K−2}+…+1 is below 2^K/3. Odd K ≥ 3 is immediate without looking at R at all: reading position 1 first gives A°(n,K) ≤ A°(n−1,K−1)/2 < A\*(n−1,K−1)/2 = A\*(n,K).

**How large may ε be?** For even K and a₂ = v ≥ c the clamped R′ differs from its assumed list only in positions 1 and 2, so the regret of the mixture is at most (1−ε)(1−v)y + ε[(1−c)H(n−2,K−1)/4 + (3/8)(v−c)]. This is linear in v, so only v = c and v = 1 matter. (For v < c it is at most (1−ε)·max(vU\*(1), middle term) + ε[(1−c)H(n−2,K−1)/4 + (c−v)/4], convex in v and harmless for small ε.) At v = c the mixture gains. At v = 1, on the list of ones, R pays 0, but R′ pays (3/8)(1−c) for t just above c. So ε must stay below about A\*/((3/8)(1−c)), which shrinks with A\*. For odd K the same holds after reading position 1, on the list (0,1,…,1).
- ε = 2% is enough in the eight cases of `r4`, but **too much for every K ≥ 4**, in both models: the regret is 2.4 A\* at (5,4) and (6,5), 1.76 at (6,4), 1.58 at (7,4), 10.1 at (7,6), and at least 1.44 A\* for K = 4, 5 and any n.
- ε = 0.2% is enough at (5,4), (6,4), (7,4), (6,5), by the bound above. At (7,6) it is not (1.008 A\*); 0.1% is.

The theorem says "small ε", so it is not affected. The note does not mention that its 2% stops working at K = 4.

**Simulation from the definition**, hill climbing over lists, both models. Such a search can show that a mixture is bad, not that it is good. In the eight cases of `r4`, and at (5,1) and (6,2), no list was found above 0.980 to 0.990 of A\* with 2% of R′. (`r4` itself tested model I only, on a coarse price grid.) For K ≥ 4, wherever the list of ones (or 0,1,…,1) is the worst found, its cost agrees with the formula above to all printed digits. *My own first run had missed thresholds just above c and had wrongly passed (7,6) at 0.2%; corrected here.*

**Replace**
- "On the lists in question the assumption is nearly true and costs next to nothing, and the rest costs at most about (1−c)·H(n−2,K−1)/4 < (1−c)·H(n−2,K−2)/4 = A\*." **by** "If it sees a₁ > c or a later price below c, it uses c instead. So it plays as on a legal list a′ with a′₂ = c, where its cost is at most (1−c)·H(n−2,K−1)/4 < (1−c)·H(n−2,K−2)/4 = A\*. If |a₂ − c| ≤ s, no price of a′ differs from a by more than s, and for a fixed slot and threshold the cost changes by at most s/2. So the bound holds up to s/2 on all lists in question at once."
- "- *Odd K ≥ 3.* Read position 1 and use the even case for the rest." **by** "- *Odd K ≥ 3.* Read position 1 and use the even case for the rest: A°(n,K) ≤ A°(n−1,K−1)/2 < A\*(n−1,K−1)/2 = A\*(n,K)."
- "- *K = 1.* R is near its worst only when a₁ is near 0 and the other prices are nearly all 0 or nearly all 1." **by the same sentence followed by** "(Near the worst case t is near the middle and R mixes slots 1 and 2 only, since λ₂ > (λ₂+…+λ_n)/2. If a₂ ≥ t only a₂ near 1 costs the maximum; if a₂ < t every later price enters with a positive factor, so all must be near 0.)"
- "Then R with probability 1−ε and R′ with probability ε has regret below A\* for small ε, since R′ costs at most 1 elsewhere." **by the same sentence followed by** "In model II the same holds with the cost replaced by its supremum over t, for each reader separately."
- "Check with 2% of R′: 0.980 to 0.989 of A\* in [all eight cases](../../../results/F010_RANDOM/r4.txt)." **by** "Check with 2% of R′ on a grid of lists, model I, K ≤ 3: 0.980 to 0.989 of A\* in [all eight cases](../../../results/F010_RANDOM/r4.txt). For K ≥ 4 the share must shrink with A\*: on the list of ones (for odd K: 0,1,…,1) R′ costs about (3/8)(1−c), or half of that for odd K, however small A\* is, so 2% already raises the regret above A\* ([review](../../reviews/REVIEW_RANDOM_READS.md), finding 3)."

### 4. Section 3: V(p) = (A + B − √(2AB))² holds only for 1/3 ≤ p ≤ 8/9
The derivation needs v ≤ A and v ≤ B, which is this range. Outside it one of the squares must be replaced by 0, and the value is p/32 for p ≥ 8/9 and (1−p)/16 for p ≤ 1/3. As printed, the formula gives 1/8 at p = 1, where the value is 1/32. The minimum is unaffected: outside the range the value is at least 1/36 = 0.0278. ChatGPT's version keeps the positive parts and is right.

**Replace** "**V(p) = (A + B − √(2AB))²**, least at p = 0.812815: **0.0268031.**" **by** "**V(p) = (A + B − √(2AB))²** for 1/3 ≤ p ≤ 8/9 (where v ≤ A and v ≤ B), least at p = 0.812815: **0.0268031.** For other p the value is p/32 or (1−p)/16, at least 1/36."

*Small:* "A rule x with these two numbers exists exactly when" **should be** "A rule x with at most these two numbers exists exactly when".

### 5. Section 5: "812 of 812 cases exactly" does not test the two-round reader
`two_round` in `r2_attack.py` computes max(1/ΣW, residual tail) and compares it with a formula that equals 1/ΣW by construction. So it tests only the inequality for the residual tail. No reader is run on a list. (Its count of "exactly K reads" is an identity as well, and "worse in 812" counts K = 1 as passed without a test.)

I simulated the reader on lists, exact fractions, n ≤ 7, all K, both slot versions: 10,500 lists, regret never above 1/W, equal to 1/W on the witness in all 42 cases. The control that always skips the tail reaches 1.48/W.

**Replace** "correct, 812 of 812 cases exactly." **by** "correct. (My script checked only its formula, 812 of 812; the [review](../../reviews/REVIEW_RANDOM_READS.md) ran the reader itself on 10,500 lists, n ≤ 7, without a failure.)"

In ChatGPT's text, **replace** "the now-known widths sum to 1" **by** "the now-known widths sum to at most 1 (to 1 − a₁ for odd K)". That file is external, so the correction belongs in the note, where it already is.

### 6. Section 4: small repairs
- *Slots outside the run.* The proof scales the rule "inside each unread run", but a given rule for step lists may choose a slot outside the run. **Add** after "use them scaled inside each unread run": "(a slot outside the run is first moved to the nearest end of the run, which never costs more)".
- *Runs of width 0.* **Add** after "with h convex": "(h is bounded, so this extends continuously by 0 to runs of width 0, and stays convex)".
- *Corollary.* There are infinitely many thresholds. **Replace** "a linear program with n+1 lists for each threshold" **by** "a linear program with n+1 lists and one block of constraints for each threshold t in [0,1]; with finitely many thresholds it gives a lower bound".
- *Where it stops.* **Replace** "So the program gives an upper bound for A°(n,K), not the value." **by** "So for K ≥ 2 the program with all thresholds gives an upper bound for A°(n,K), not the value; with finitely many thresholds it gives a lower bound for that upper bound."

### 7. Section 8
**Replace** "The value of A°(n,K) for K ≥ 2 is open, and so is the limit in section 7." **by** "The value of A°(n,K) for K ≥ 2 is open. The limit in section 7 is known only to about five digits."

And in the header, "Not independently reviewed." **by** "Reviewed on 23 December: [review](../../reviews/REVIEW_RANDOM_READS.md)", once the changes are made.

## Item by item: what I checked

**1. Two prices.**
- *Timing.* Both models are stated precisely, and the order is right: strategy, list, read, threshold, slot, with t chosen before the draw in model I and after it in model II. Row III is right: if the list may depend on the read, each read is attacked separately and an average of deterministic regrets is at least 1/32. Row IV gives 1/16.
- *Adversary.* Mixing gains nothing, since the reader commits first and the cost is linear in the mixture. Interior prices gain nothing: in model I the slot rule sees only the side of t; in model II by convexity.
- *Reader.* Reading nothing is dominated by reading and ignoring. After a₁ < t, slot 0 costs λ₁(t−a₁) more than slot 1. After a₂ ≥ t, slot 2 costs at least as much as slot 1. In the other two cases one slot costs 0. Correlating read and slot is already allowed, because the slot rule depends on the read; correlation across different t or values never enters a cost.
- *Values.* Model I: weights (1−t)², t(1−t), t² on the three lists give the first number of F; optimality at p\* = 0.811423 follows from the slopes in p (1/32 for the second number, sign of 1−3t < 0 for the first at t = 0.4353). Model II: (√a−√d)² + (√b−√d)² = d. Both polynomials have the stated values as roots.

**2. Step lists.** Model I works for any set and any weights. Model II: for a fixed slot mixture inside a run the cost is a sum of positive parts of affine functions, so h is a supremum of convex functions; s·h(z/s) is jointly convex; the maximum over runs and the average over sets keep convexity; the vertices of {0 ≤ a₁ ≤ … ≤ a_n ≤ 1} are the step lists; and at a step list only the run with the jump has positive width, so the original cost is recovered. Test: 1,500 random games (n ≤ 5, random weights, random sets, random *bad* rules), interior lists with ties. Interior never exceeded step lists (ratio 1.0 in both models), convexity violated by at most 2·10⁻¹⁵. Control: the unscaled rule in model II breaks the bound in 33 games, by up to 21%.

**3. Strict gain.** See finding 3.

**4. Section 7.** See findings 1 and 2.

**5. ChatGPT's section 4.** Checked line by line: the constant c = ws/(w+s) and s/4; b_i strictly increasing including the terminal step; the read count is K for both parities; some node has width at most b_i/W; the residual tail has coefficient at most c/2, and with the bound on Σb_i its cost is below 1/W (at most 13/18 and 5/6 of it); the profile a_i = D_{i−1}/W gives widths b_i/W, at i = K because W ≥ D_K; and the remark that the lower bound does not average over random reads.

**Provenance.** The hash in the timestamp request (d795e8ce…) is the SHA-256 of `RANDOM_READS.md` at commit 01c3db7, and sections 1 to 4 are unchanged since. The credit to the reviewer of 22 December is accurate: that review has 0.02536, p ≈ 0.811 and the three-term formula, and calls the number numerical.

## What I could not check
- The exact limit for one read (only the bracket above), and the corresponding limit in model II.
- The value of A°(n,K) for K ≥ 2 with adaptive random readers.
- The certified upper bounds are floating-point LPs with a Lipschitz argument, not exact arithmetic.
- The signatures of the timestamp authorities (I compared only the hash), and whether any of this is new (no network).

## Appendix: scripts
Run with `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 19 /opt/homebrew/bin/python3`. None reads or writes repository files.

### cert.py: exact refutation of 1/24 (finding 1)
```python
from fractions import Fraction as F
"""Exact refutation at n=14: a probability vector on (list, threshold) pairs against which EVERY read position and slot rule costs > 1/24."""
def err(n,w,t):
    lam=[F(1,2**(i+1)) for i in range(1,n+1)];L=[[F(0)]*q+[F(1)]*(n-q) for q in range(n+1)];s=sum(w.values())
    C={q:[sum(lam[i]*(max(L[q][i]-t,0) if i<j else max(t-L[q][i],0)) for i in range(n)) for j in range(n+1)] for q in w}
    return [sum(min(sum(w[q]*C[q][j] for q in w if L[q][i]==b) for j in range(n+1)) for b in (0,1))/s for i in range(n)]
for n in (12,13,14,15,20):
    t=F(123,250);a=err(n,{0:t/(1-t),1:F(1),n:(1-t)/t},t);s=F(467,1000);b=err(n,{0:s/(1-s),1:F(1),3:1-s,n:(1-s)**2/s},s)
    mu=((b[1]-b[0])/((a[0]-b[0])-(a[1]-b[1]))).limit_denominator(1000)
    e=[mu*x+(1-mu)*y for x,y in zip(a,b)];print(n,'mu',mu,'min over read positions',float(min(e)),'> 1/24:',min(e)>F(1,24),[round(float(x),7) for x in e[:5]])
n=14;t=F(1,2);print('control t=1/2 alone, n=14:',float(min(err(n,{0:F(1),1:F(1),n:F(1)},t))),'must be below 1/24')
```

### hand2.py: limit bound from F3 and F4; recursion for K = n-1 in model II; polynomials
```python
"""(a) crossing of F3,F4: explicit rational lower bound for the limit. (b) K=n-1, model II, step lists: closed one-dimensional recursion. (c) exact polynomials."""
from fractions import Fraction as F
import numpy as np, sympy as sp
from scipy.optimize import minimize
f3=lambda p,t:(p*(1-t)+(1-p)*t)*(t*(1-t))/(1-t*(1-t)); f4=lambda p,t:(p*(1-t)*(1-t/4)+(1-p)*(t+(1-t)**2/4))*(t*(1-t))/(1-t*(1-t))
def cross(t3,t4):
    a0,a1=f3(0*t3,t3),f3(0*t3+1,t3);b0,b1=f4(0*t4,t4),f4(0*t4+1,t4); p=(b0-a0)/((a1-a0)-(b1-b0)); return a0+p*(a1-a0),p
best=max((cross(float(x),float(y)),x,y) for x in np.arange(.485,.4995,.00005) for y in np.arange(.455,.48,.0001)); print('best crossing /4:',best[0][0]/4,best)
v,p=cross(F(123,250),F(467,1000)); print('rational t=123/250, 467/1000: p1=',p,float(p),'bound/4 =',v/4,float(v/4),v/4>F(1,24), 'times 16:',float(4*v))
# (b) weights lam_i, P_i = prob. that i is the unread one, alpha_i in [0,1]
for n in range(2,7):
    lam=np.array([2.**-(i+1) for i in range(1,n+1)]);K=n-1
    U=1/16; A=1/(2**K/U+16*sum(2**(k-1) for k in range(K-1,0,-2)))
    def feas(V):  # total probability needed so that all lists cost <= V, minimised over alphas: DP by optimisation
        # list q (q zeros): m_q alpha_q^2 + m_{q+1}(1-alpha_{q+1})^2 <= V, m_i=P_i lam_i, m_0=m_{n+1}=0
        def tot(x):
            th=x; b=V; s=0      # b = budget left for (1-alpha_i)^2 m_i in list i-1
            for i in range(n):
                r=1/(1+np.exp(-th[i])) if i<n-1 else 1.  # share of list i's budget V given to m_i alpha_i^2
                a=np.sqrt(r*V); c=np.sqrt(b); m=(a+c)**2   # sqrt m alpha=a, sqrt m (1-alpha)=c
                s+=m/lam[i]; b=(1-r)*V
            return s
        if n==2: from scipy.optimize import minimize_scalar; return -max(tot([y]) for y in np.linspace(-12,12,20001))
        return min(minimize(lambda x:-tot(x),np.random.default_rng(k).normal(size=n-1)*2,method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-12,maxiter=20000)).fun for k in range(8))
    # tot scales linearly with V: value V with max total = 1
    print(f'n={n} K={n-1} model II sets: value/A* = {1/(-feas(1.))/A:.7f}')
x,t,u=sp.symbols('x t u')
print(sp.Poly(63280*x**3-4624*x**2+116*x-1,x).nroots(n=15), sp.Poly(8192*x**4-9216*x**3+640*x**2-48*x+1,x).nroots(n=15))
```

### limit.py: certified upper bound for the limit; arguments: 3 0.041681
```python
"""Upper bound for the limit (and for A(n,1), all n>=3), model I, one read. Reader supported on positions 1..M; y=2^-q; worlds y in {1,1/2,..,2^-M,0};
guess y' on the same points (mixtures = interpolation). Cost = [(1-t)(y-y')^+ + t(y'-y)^+]/2. Adaptive bisection with |dV/dt|<=1/2."""
import numpy as np, sys
from scipy.optimize import linprog
M=int(sys.argv[1]); Y=[2.**-q for q in range(M+1)]+[0.]; N=len(Y)
def val(p,t):
    c=np.array([[((1-t)*max(y-g,0)+t*max(g-y,0))/2 for g in Y] for y in Y])  # c[world][guess]
    nv=1+2*M*N; A=np.zeros((N,nv)); A[:,0]=-1
    for w in range(N):
        for i in range(1,M+1):
            s=0 if Y[w]<=2.**-i else 1; k=1+(2*(i-1)+s)*N; A[w,k:k+N]+=p[i-1]*c[w]
    E=np.zeros((2*M,nv))
    for r in range(2*M): E[r,1+r*N:1+r*N+N]=1
    o=np.zeros(nv); o[0]=1; z=linprog(o,A_ub=A,b_ub=np.zeros(N),A_eq=E,b_eq=np.ones(2*M),bounds=(0,None),method='highs'); assert z.status==0
    return z.fun,-z.ineqlin.marginals
def cut(w,t):
    c=np.array([[((1-t)*max(y-g,0)+t*max(g-y,0))/2 for g in Y] for y in Y]); w=np.maximum(w,0); w=w/w.sum()
    return [sum(min(sum(w[q]*c[q][j] for q in range(N) if (0 if Y[q]<=2.**-i else 1)==s) for j in range(N)) for s in (0,1)) for i in range(1,M+1)]
grid=np.linspace(.40,.56,81).tolist(); cuts=[]; p=np.ones(M)/M; best=9
for it in range(200):
    r=[(val(p,t),t) for t in grid]; v,tb=max((a[0],t) for a,t in r); cuts+=[cut(a[1],t) for a,t in r]
    if v<best: best,bp=v,p
    z=linprog([0]*M+[1],A_ub=np.hstack([np.array(cuts),-np.ones((len(cuts),1))]),b_ub=np.zeros(len(cuts)),A_eq=[[1]*M+[0]],b_eq=[1.],bounds=(0,None),method='highs'); p=z.x[:M]
    if best-z.fun<1e-9:
        if len(grid)>120: break
        grid=sorted(set(grid+[tb+k*2e-4 for k in range(-10,11)]+[.4925+k*2e-4 for k in range(-10,11)]+[.467+k*3e-4 for k in range(-10,11)]))
print('M',M,'LP lower for readers on positions 1..M:',z.fun,'p',bp)
target=float(sys.argv[2]); st=[(0.,1.)]; cnt=0; mx=0
while st:
    a,b=st.pop(); m=(a+b)/2; v=val(bp,m)[0]; cnt+=1; mx=max(mx,v)
    if v>target: print('exceeds at',m,v); break
    if v+(b-a)/4>target: st+=[(a,m),(m,b)]
    if cnt>60000: print('gave up'); break
else: print(f'certified (floating point) V(p,t) <= {target} for all t in [0,1]; {cnt} LPs, largest seen {mx:.9f}')
```

### k1.py: one read, cutting planes; arguments: 13 coarse, 13 near
```python
"""Referee code. One read, n prices, model I. Own formulation, no code of the repository.
For fixed read probabilities p and fixed t the game is a small LP; its dual (weights on the n+1 step lists) gives a linear lower bound in p,
valid for EVERY p. Master LP over p collects these cuts: LOWER bound for A(n,1) (exact up to solver rounding). At the final p the value is evaluated on a fine grid
of t plus Lipschitz term (sum of weights)*h/2: UPPER bound."""
import sys, numpy as np
from scipy.optimize import linprog
def game(n):
    lam=np.array([2.**-(i+1) for i in range(1,n+1)]); steps=[np.array([0.]*q+[1.]*(n-q)) for q in range(n+1)]
    def C(t): # C[q][j]
        return np.array([[sum(lam[i]*(max(a[i]-t,0) if i<j else max(t-a[i],0)) for i in range(n)) for j in range(n+1)] for a in steps])
    return lam,steps,C
def solve_t(n,C,p,steps):
    # adversary LP: max sum over (read i, seen b) of m_ib ; m_ib <= sum_{q: a_i=b} w_q p_i C[q][j] for all j ; sum w=1
    N=(n+1)+2*n; A=[];b=[]
    for i in range(n):
        for s in (0,1):
            qs=[q for q in range(n+1) if steps[q][i]==s]
            for j in range(n+1):
                r=np.zeros(N); r[n+1+2*i+s]=1
                for q in qs: r[q]=-p[i]*C[q][j]
                A.append(r); b.append(0.)
    c=np.zeros(N); c[n+1:]=-1; E=np.zeros((1,N)); E[0,:n+1]=1
    z=linprog(c,A_ub=np.array(A),b_ub=b,A_eq=E,b_eq=[1.],bounds=(0,None),method='highs'); assert z.status==0
    w=np.maximum(z.x[:n+1],0); w/=w.sum()
    err=[sum(min(sum(w[q]*C[q][j] for q in range(n+1) if steps[q][i]==s) for j in range(n+1)) for s in (0,1)) for i in range(n)]
    return -z.fun,np.array(err),w
def run(n,grid,rounds=60,tol=2e-8,fine=0):
    lam,steps,C=game(n); Cs={t:C(t) for t in grid}; cuts=[]; p=np.ones(n)/n; best=9; bp=None
    for it in range(rounds):
        vs=[]
        for t in grid:
            v,e,w=solve_t(n,Cs[t],p,steps); vs.append((v,t)); cuts.append(e)
        v=max(vs)[0]
        if v<best: best,bp,bt=v,p.copy(),max(vs)[1]
        # master
        A=np.hstack([np.array(cuts),-np.ones((len(cuts),1))]); z=linprog([0]*n+[1],A_ub=A,b_ub=np.zeros(len(cuts)),A_eq=[[1]*n+[0]],b_eq=[1.],bounds=(0,None),method='highs')
        lb=z.fun; p=z.x[:n]
        if best-lb<tol: break
    out=[lb,best,bp,bt]
    if fine:
        h=1./fine; m=0
        for k in range(fine+1):
            t=k*h; m=max(m,solve_t(n,C(t),bp,steps)[0])
        out+= [m, m+lam.sum()*h/2]
    return out
if __name__=='__main__':
    n=int(sys.argv[1]); kind=sys.argv[2]; fine=int(sys.argv[3]) if len(sys.argv)>3 else 0
    if kind=='coarse': g=[.42,.44,.46,.48,.5,.52,.54,.56,.58]
    if kind=='forty': g=np.linspace(0,1,42)[1:-1].tolist()+[.5]
    if kind=='near': g=sorted(set([round(x,4) for x in np.arange(.40,.56,.005)]+[.4925,.467,.5]))
    r=run(n,g,fine=fine); print(f'n={n} {kind}: lower {r[0]:.8f} (grid value {r[1]:.8f}) at t={r[3]:.4f}; 24*lower={24*r[0]:.6f}; ratio {r[0]*16/(1-2.**-(n-1))*1:.5f}/A* ; p={np.round(r[2],4)}'+(f'; fine grid {r[4]:.8f}, certified upper {r[5]:.8f}' if fine else ''),flush=True)
```

### sets.py: random sets, lower and certified upper bounds; arguments: n K model thresholds tolerance, e.g. 3 2 2 40 0.002
```python
"""Referee code. K of n read positions drawn in advance, F010 weights, step lists only (justified by section 4). Models 1 and 2.
LOWER: LP on finitely many thresholds. UPPER: fix the reader found, bisect [0,1] with a Lipschitz constant = unread weight. usage: n K model T target_rel"""
import sys, itertools, numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
n,K,model,T=map(int,sys.argv[1:5]); tol=float(sys.argv[5])
lam=[2.**-(i+1) for i in range(1,n+1)]; Pre=np.cumsum([0]+lam)
def Hstar(n,K):
    U=lambda m:(1-F(1,2**m))/8
    return 1/(F(2**K)/U(n-K)+16*sum(F(2)**(k-1) for k in range(K-1,0,-2)))
Ast=float(Hstar(n,K)); Ss=list(itertools.combinations(range(1,n+1),K)); nS=len(Ss)
def runof(S,q): # run containing the jump for the step list with q zeros: (last read <=q, first read >q)
    return max([0]+[i for i in S if i<=q]),min([n+1]+[i for i in S if i>q])
def cost(q,j,t): return (Pre[j]-Pre[q])*(1-t) if j>=q else (Pre[q]-Pre[j])*t
blocks=[]  # (s, l, r): slots l..r-1 , lists q=l..r-1
for s,S in enumerate(Ss):
    for (l,r) in sorted({runof(S,q) for q in range(n+1)}):
        if r>l+1: blocks.append((s,l,r))
W=[sum(lam[i-1] for i in range(1,n+1) if i not in S) for S in Ss]
def lp(ts):
    R=[];C=[];V=[];row=0; Re=[];Ce=[];Ve=[];be=[];re=0; nv=1+nS; bud={}
    Re+=[0]*nS;Ce+=list(range(1,1+nS));Ve+=[1.]*nS;be.append(1.);re=1
    if model==2:
        for b,(s,l,r) in enumerate(blocks):
            for q in range(l,r): bud[b,q]=nv; nv+=1
        for q in range(n+1):
            cs=[bud[b,q] for b,(s,l,r) in enumerate(blocks) if l<=q<r]
            R+=[row]*(len(cs)+1);C+=cs+[0];V+=[1.]*len(cs)+[-1.];row+=1
    for t in ts:
        base=row
        if model==1:
            for q in range(n+1): R.append(base+q);C.append(0);V.append(-1.)
            row+=n+1
        for b,(s,l,r) in enumerate(blocks):
            k=nv;nv+=r-l; Re+=[re]*(r-l+1);Ce+=list(range(k,nv))+[1+s];Ve+=[1.]*(r-l)+[-1.];be.append(0.);re+=1
            for q in range(l,r):
                if model==1: rr=base+q
                else: rr=row;row+=1;R.append(rr);C.append(bud[b,q]);V.append(-1.)
                for j in range(l,r): R.append(rr);C.append(k+j-l);V.append(cost(q,j,t))
    c=np.zeros(nv);c[0]=1
    z=linprog(c,A_ub=coo_matrix((V,(R,C)),shape=(row,nv)).tocsr(),b_ub=np.zeros(row),A_eq=coo_matrix((Ve,(Re,Ce)),shape=(re,nv)).tocsr(),b_eq=be,bounds=(0,None),method='highs');assert z.status==0
    return z.fun,z.x[1:1+nS],{kk:z.x[v] for kk,v in bud.items()}
def val1(P,t):
    off=[];nv=1
    for (s,l,r) in blocks: off.append(nv);nv+=r-l
    A=np.zeros((n+1,nv));A[:,0]=-1;E=np.zeros((len(blocks),nv))
    for b,(s,l,r) in enumerate(blocks):
        E[b,off[b]:off[b]+r-l]=1
        for q in range(l,r):
            for j in range(l,r): A[q,off[b]+j-l]=P[s]*cost(q,j,t)
    o=np.zeros(nv);o[0]=1;z=linprog(o,A_ub=A,b_ub=np.zeros(n+1),A_eq=E,b_eq=np.ones(len(blocks)),bounds=(0,None),method='highs');assert z.status==0
    return z.fun
def slack(b,P,B,t):
    s,l,r=blocks[b];m=r-l
    A=np.array([[-1.]+[P[s]*cost(q,j,t) for j in range(l,r)] for q in range(l,r)])
    o=np.zeros(m+1);o[0]=1;z=linprog(o,A_ub=A,b_ub=[B[b,q] for q in range(l,r)],A_eq=[[0.]+[1.]*m],b_eq=[1.],bounds=[(None,None)]+[(0,None)]*m,method='highs');assert z.status==0
    return z.fun
def certify(f,Lip,target,cap=60000):
    st=[(0.,1.)];c=0;worst=(-1,0)
    while st:
        a,b=st.pop();m=(a+b)/2;v=f(m);c+=1;worst=max(worst,(v,m))
        if v>target: return False,c,worst
        if v+Lip*(b-a)/2>target: st+=[(a,m),(m,b)]
        if c>cap: return False,c,worst
    return True,c,worst
ts=np.linspace(0,1,T+1)[1:-1].tolist()
for it in range(12):
    lo,P,B=lp(ts); P=np.maximum(P,0);P/=P.sum()
    if model==1:
        ok,c,w=certify(lambda t:val1(P,t),float(np.dot(P,W)),lo+tol*Ast); up=lo+tol*Ast; bad=[w[1]]
    else:
        # split tolerance over sets; each list lies in at most one block of each set
        ok=True;c=0;bad=[];e=tol*Ast
        for b,(s,l,r) in enumerate(blocks):
            if P[s]<1e-12 and False: continue
            o,cc,w=certify(lambda t:slack(b,P,B,t),P[s]*W[s],e*max(P[s],1e-3)); c+=cc
            if not o: ok=False;bad.append(w[1])
        up=max(sum(B[b,q] for b,(s,l,r) in enumerate(blocks) if l<=q<r) for q in range(n+1))+e*sum(max(p,1e-3) for p in P)
    if ok: break
    ts=sorted(set(ts+bad))
print(f'n={n} K={K} model {"I"*model}: {lo/Ast:.5f} <= value/A* '+(f'<= {up/Ast:.5f} (certified, {c} LPs, {len(ts)} thresholds)' if ok else f'; NOT certified after {it+1} rounds')+f'; value >= {lo:.7f}, A*={Ast:.7f}, P={dict((S,round(float(p),3)) for S,p in zip(Ss,P) if p>5e-4)}',flush=True)
```

### step.py: attack on the step-list theorem
```python
"""Attack on the step-list theorem, model II (and I). Random positive weights, random sets, RANDOM (bad) step-list rules, piecewise constant in t.
Extension to interior lists: II scaled, I by side of t. For a fixed slot mixture the cost is convex in t, so the sup over a cell is at its ends: exact sup.
Control: unscaled rule in model II must break the bound."""
import random, itertools
R=random.Random(5)
def slotcost(L,a,t,j): return sum(l*(max(x-t,0) if i<j else max(t-x,0)) for i,(l,x) in enumerate(zip(L,a)))
def game(trial):
    n=R.randint(2,5);K=R.randint(1,n-1);L=[R.choice([R.random(),R.random()**4,10*R.random()]) for _ in range(n)]
    Ss=list(itertools.combinations(range(1,n+1),K));Ss=R.sample(Ss,R.randint(1,min(4,len(Ss))));p=[R.random()+.01 for _ in Ss];s=sum(p);p=[x/s for x in p]
    m=R.choice([1,2,5]);cuts=[0.]+sorted(R.random() for _ in range(m-1))+[1.]
    rule={}
    for S in Ss:
        kn=[0]+list(S)+[n+1]
        for l,r in zip(kn,kn[1:]):
            for c in range(m):
                w=[R.random()**3 for _ in range(l,r)]
                if R.random()<.3: w=[x*(c/m if k else 1-c/m)+1e-9 for k,x in enumerate(w)]
                z=sum(w);rule[S,l,c]=[(l+k,x/z) for k,x in enumerate(w)]
    def supII(a,S,scaled=True,L=L):
        kn=[(0,0.)]+[(i,a[i-1]) for i in S]+[(n+1,1.)];best=0.
        for (l,lo),(r,hi) in zip(kn,kn[1:]):
            if hi<=lo: continue
            for c in range(m):
                A,B=(lo+(hi-lo)*cuts[c],lo+(hi-lo)*cuts[c+1]) if scaled else (max(lo,cuts[c]),min(hi,cuts[c+1]))
                if A>B: continue
                for t in (A,B): best=max(best,sum(q*slotcost(L,a,t,j) for j,q in rule[S,l,c]))
        return best
    def supI(a):
        best=0.
        pts=sorted(set([0.,1.]+cuts+list(a)))
        for A,B in zip(pts,pts[1:]):
            mid=(A+B)/2;c=max(k for k in range(m) if cuts[k]<=mid)
            for t in (A,B):
                v=0
                for q,S in zip(p,Ss):
                    l=max([0]+[i for i in S if a[i-1]<mid]); v+=q*sum(x*slotcost(L,a,t,j) for j,x in rule[S,l,c])
                best=max(best,v)
        return best
    st=[tuple([0.]*q+[1.]*(n-q)) for q in range(n+1)]
    b2=max(sum(q*supII(a,S) for q,S in zip(p,Ss)) for a in st);b1=max(supI(a) for a in st)
    out=[0,0,0]
    for _ in range(60):
        k=R.random()
        a=sorted(R.random() for _ in range(n)) if k<.4 else sorted(R.choice([0.,1.,R.random(),.5,.5]) for _ in range(n)) if k<.8 else sorted(min(1,max(0,round(R.random())+R.gauss(0,.05))) for _ in range(n))
        out[0]=max(out[0],sum(q*supII(a,S) for q,S in zip(p,Ss))/b2);out[1]=max(out[1],supI(a)/b1);out[2]=max(out[2],sum(q*supII(a,S,False) for q,S in zip(p,Ss))/b2)
    # joint convexity in the list along random segments (model II), including degenerate widths
    viol=0.
    for _ in range(40):
        a=sorted(R.choice([0.,1.,R.random(),.5]) for _ in range(n));b=sorted(R.choice([0.,1.,R.random(),.5]) for _ in range(n));u=R.random();c=[u*x+(1-u)*y for x,y in zip(a,b)]
        f=lambda z:sum(q*supII(z,S) for q,S in zip(p,Ss)); viol=max(viol,f(c)-u*f(a)-(1-u)*f(b))
    return out+[viol]
res=[game(i) for i in range(1500)]
print('worst interior / worst step list: model II scaled',max(r[0] for r in res),' model I',max(r[1] for r in res),' control unscaled',max(r[2] for r in res),'broken in',sum(r[2]>1+1e-9 for r in res),'of',len(res));print('largest violation of convexity',max(r[3] for r in res))
```

### strict.py: attack on section 6; arguments: 0.02 low, then 0.02 high, 0.002 high, 0.001 high
```python
"""Attack on section 6: readers R and R' simulated from the definition (R' with clamping min(a1,c), max(a_i,c)), hill climbing over lists; models I and II.
Also counts reads. A search over lists: it can show that a mixture is bad, not that it is good. usage: eps low|high  (low: the eight cases of r4 and (5,1),(6,2); high: K >= 4)."""
import random, sys, numpy as np
R=random.Random(11)
def U(m): return (1-2.**-m)/8
def H(n,K):
    if K>=n: return 0.
    if K==0: return U(n)
    return 1/(2**K/U(n-K)+16*sum(2**(k-1) for k in range(K-1,0,-2)))
def cc(n,K): y=H(n-2,K-2)/4; return y/(U(1)+y)
def best(ask,first,n,K,lo):   # positions first..first+n-1 unread, left neighbour value lo ; ask(i)->value ; returns dict
    if K<=0 or n<=0 or lo>=1: return {}
    if K>=n: return {first+i:ask(first+i) for i in range(n)}
    if K%2: v=ask(first); d={first:v}; d.update(best(ask,first+1,n-1,K-1,v)); return d
    v=ask(first+1); d={first+1:v}; c=lo+(1-lo)*cc(n,K)
    if v<c: d.update(best(ask,first+2,n-2,K-1,v))
    else: d[first]=ask(first); d.update(best(ask,first+2,n-2,K-2,v))
    return d
def alt(ask,first,n,K,lo,bad=0.):
    if K==1:
        v=ask(first+1); d={first:lo}; d.update({first+i:v for i in range(1,n)}); return d
    if K%2: v=ask(first); d={first:v}; d.update(alt(ask,first+1,n-1,K-1,v,bad)); return d
    c=lo+(1-lo)*min(1,max(0,cc(n,K)+bad)); d={first:min(ask(first),c),first+1:c}
    d.update(best(lambda i:max(ask(i),c),first+2,n-2,K-1,c)); return d
def cost(L,a,t,j): return sum(l*(max(x-t,0) if i<j else max(t-x,0)) for i,(l,x) in enumerate(zip(L,a)))
def decode(L,d,t):
    n=len(L);l=max([0]+[i for i in d if d[i]<t]);r=min([n+1]+[i for i in d if d[i]>=t]);lo=d[l] if l else 0.;hi=d[r] if r<=n else 1.
    if r<=l+1 or hi<=lo: return [(l,1.)]
    th=(t-lo)/(hi-lo);W=sum(L[l:r-1]);X=W*th;p=0.
    for j in range(l,r-1):
        if p+L[j]>=X-1e-15: q=min(1,max(0,(X-p)/L[j])); return [(j,1-q),(j+1,q)]
        p+=L[j]
    return [(r-1,1.)]
def curves(L,a,K,bad=0.):
    n=len(a);cnt=[0]
    def ask(i): cnt[0]+=1; return a[i-1]
    d1=best(ask,1,n,K,0.);k1=cnt[0];cnt[0]=0;d2=alt(ask,1,n,K,0.,bad);k2=cnt[0];assert k1<=K and k2<=K,(k1,k2,K)
    vals=sorted({0.,1.}|set(a)|set(d1.values())|set(d2.values()));ts=set(vals)|{v+1e-9 for v in vals if v<1}   # right-hand limits: the decoder jumps at believed values
    for x,y in zip(vals,vals[1:]): ts|={x+(y-x)*k/8 for k in range(1,8)}
    for d in (d1,d2):
        z=sorted({0.,1.}|set(d.values())); ts|={(x+y)/2 for x,y in zip(z,z[1:])}
    f=lambda d,t:sum(q*cost(L,a,t,j) for j,q in decode(L,d,t))
    ts=sorted(ts);return [f(d1,t) for t in ts],[f(d2,t) for t in ts]
def obj(L,a,K,eps,A,bad=0.):
    x,y=curves(L,a,K,bad);m1=max((1-eps)*u+eps*v for u,v in zip(x,y));m2=(1-eps)*max(x)+eps*max(y);return m1/A,m2/A,max(x)/A
eps=float(sys.argv[1]);low=sys.argv[2]=='low'
for n,K in (((2,1),(3,1),(4,1),(5,1),(3,2),(4,2),(5,2),(6,2),(4,3),(5,3)) if low else ((5,4),(6,4),(7,4),(6,5),(7,6))):
    L=[2.**-(i+1) for i in range(1,n+1)];A=H(n,K);g=[0,0,0]
    crit=[0.,1.]; 
    lo=0.;m=n;k=K
    while k>1:
        if k%2: m-=1;k-=1;continue
        c=lo+(1-lo)*cc(m,k);crit.append(c);lo=c;m-=2;k-=2
    def rnd():
        r=R.random()
        if r<.3: return sorted(R.random() for _ in range(n))
        return sorted(min(1,max(0,R.choice(crit)+(R.gauss(0,.01) if R.random()<.5 else 0.))) for _ in range(n))
    fixed=[[1.]*n,[0.]+[1.]*(n-1),[0.]*n]+[[0.]*q+[1.]*(n-q) for q in range(2,n)]
    seeds=[sorted(R.choice(crit) for _ in range(n)) for _ in range(800)]
    ones=obj(L,[1.]*n,K,eps,A)
    for which in (0,1):
        pool=sorted(((obj(L,a,K,eps,A),a) for a in seeds+[rnd() for _ in range(300)]),key=lambda z:-z[0][which])[:4]+[(obj(L,a,K,eps,A),a) for a in fixed]
        for o,a in pool:
            s=.05
            for it in range(220):
                b=sorted(min(1,max(0,x+R.gauss(0,s)*(R.random()<.6))) for x in a);q=obj(L,b,K,eps,A)
                if q[which]>o[which]: a,o=b,q
                else: s=max(s*.97,1e-5)
            g[which]=max(g[which],o[which]);g[2]=max(g[2],o[2])
    z=n-(K%2);k=K-(K%2);r=0. if K==1 else H(z-2,k-1)/H(z-2,k-2)
    print(f'n={n} K={K} eps={eps}: worst found, model I {g[0]:.5f}, model II {g[1]:.5f} of A* ; at a2=c predicted {1-eps+eps*r:.5f} ; list of ones: {ones[0]:.4f}, (3/8)(1-c)eps/A* = {0 if K==1 else .375*(1-cc(z,k))*eps/H(z,k):.4f}',flush=True)
```

### tworound.py: ChatGPT's section 4, simulated
```python
"""ChatGPT's section 4, exact fractions. (a) constants and inequalities as printed; (b) the two-round reader SIMULATED on lists, regret from the definition of the cost
(both slot versions); (c) witness profile. Control: skipping always the tail."""
from fractions import Fraction as F
import random
R=random.Random(3); w=lambda i:F(1,2**(i+1))
def c_run(ws,mix): s=sum(ws); return s/4 if mix else ws[0]*s/(ws[0]+s)
def regret_run(ws,mix): # from the definition: constant lists 0 and 1, all slots, max over t
    s=sum(ws);Pk=[sum(ws[:j],F(0)) for j in range(len(ws)+1)]
    if mix: return s/4
    ts=set()
    for j in range(len(ws)+1):
        for k in range(len(ws)+1):
            d=Pk[j]+s-Pk[k]
            if d: ts.add(Pk[j]/d)
    return max(min(max(p*(1-t),(s-p)*t) for p in Pk) for t in ts if 0<=t<=1)
def data(n,K,mix):
    ct=c_run([w(i) for i in range(K+1,n+1)],mix);b={i:(4 if mix else 2)/w(i) for i in range(1,K+1)};b[K+1]=1/ct
    nodes=list(range(K+1,0,-2)); return ct,b,nodes,sum(b[i] for i in nodes)
def regret(n,S,a,mix):
    kn=[(0,F(0))]+[(i,a[i-1]) for i in sorted(S)]+[(n+1,F(1))]
    return max([F(0)]+[(y-x)*regret_run([w(i) for i in range(l+1,r)],mix) for (l,x),(r,y) in zip(kn,kn[1:]) if r>l+1])
def reader(n,K,a,mix,skip=None):
    ct,b,nodes,W=data(n,K,mix);first=list(range(K,0,-2));v=lambda i:F(0) if i==0 else (F(1) if i>n else a[i-1])
    wid={i:(v(i+1) if i<=K else F(1))-v(i-1) for i in nodes};ok=[i for i in nodes if wid[i]<=b[i]/W];assert ok
    s=skip if skip else R.choice(ok);S=set(first)|{i for i in nodes if i!=s};assert len(S)==K and max(S)<=n
    return S,sum(wid.values()),W
bad=cases=0;eq=0;ctl=0;odd=0;badc=0;ineq=0
for n in range(2,8):
    for K in range(1,n):
        for mix in (False,True):
            ct,b,nodes,W=data(n,K,mix);assert all(b[i]<b[i+1] for i in range(1,K+1))
            ws=[w(i) for i in range(K+1,n+1)];badc+=c_run(ws,mix)!=regret_run(ws,mix)
            tail=c_run(ws[1:],mix) if len(ws)>1 else F(0);ineq+=not(tail<=ct/2 and tail<1/W)
            D={-1:F(0),0:F(0)}
            for j in range(1,K+2): D[j]=b[j]+D[j-2]
            wit=[D[i-1]/W for i in range(1,K+1)]+[F(1)]*(n-K);assert D[K+1]==W and wit==sorted(wit)
            top=F(0)
            for _ in range(250):
                k=R.random();a=sorted(F(R.randint(0,60),60) for _ in range(n)) if k<.4 else sorted(min(F(1),max(F(0),x+F(R.randint(-3,3),200))) for x in wit) if k<.8 else wit
                S,s,_=reader(n,K,a,mix);r=regret(n,S,a,mix);cases+=1;bad+=r>1/W;top=max(top,r);odd+=(s!=1-(a[0] if K%2 else 0))
                ctl=max(ctl,regret(n,reader(n,K,a,mix,K+1)[0],a,mix)*W)
            eq+=top==1/W
print('cases',cases,'regret above 1/W:',bad,'| attained exactly in',eq,'of',2*sum(n-1 for n in range(2,8)),'| width sum differs from 1 (even K) or 1-a1 (odd K):',odd,'| run constant wrong:',badc,'| residual tail inequality fails:',ineq,'| control always skip the tail, worst times W:',float(ctl))
```

### adapt.py: adaptive random readers, lower bounds
```python
"""Adaptive random readers, K=2, model I, ADVERSARY side LP (own formulation): weights on (list, threshold) pairs; the reader's best reply by backward induction
written as linear constraints. Every feasible point is a valid lower bound. usage: n thresholds... prices given in code"""
import sys, itertools, numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def bound(n,pr,ts):
    lam=[2.**-(i+1) for i in range(1,n+1)];Ls=list(itertools.combinations_with_replacement(range(len(pr)),n));nT=len(ts)
    v=lambda l,k:l*nT+k; nv=len(Ls)*nT; R=[];C=[];V=[];row=0
    cost=np.array([[[sum(x*(max(pr[a]-t,0) if i<j else max(t-pr[a],0)) for i,(x,a) in enumerate(zip(lam,L))) for j in range(n+1)] for t in ts] for L in Ls])
    obj=nv; nv+=1
    leaf={}
    for i,j in itertools.combinations(range(n),2):          # unordered: information after both reads
        by={}
        for l,L in enumerate(Ls): by.setdefault((L[i],L[j]),[]).append(l)
        for o,ls in by.items():
            for k in range(nT):
                m=nv;nv+=1;leaf.setdefault((i,j,o),[]).append(m)
                for s in range(n+1): R+=[row]*(len(ls)+1);C+=[m]+[v(l,k) for l in ls];V+=[1.]+[-cost[l][k][s] for l in ls];row+=1
    for i in range(n):                                       # first read i, value x, then best second read
        tops=[]
        for x in range(len(pr)):
            z=nv;nv+=1;tops.append(z)
            for j in range(n):
                if j==i: continue
                a,b=min(i,j),max(i,j);cs=[m for (p,q,o),ms in leaf.items() if (p,q)==(a,b) and o[0 if a==i else 1]==x for m in ms]
                R+=[row]*(1+len(cs));C+=[z]+cs;V+=[1.]+[-1.]*len(cs);row+=1
        R+=[row]*(1+len(tops));C+=[obj]+tops;V+=[1.]+[-1.]*len(tops);row+=1
    c=np.zeros(nv);c[obj]=-1;nw=len(Ls)*nT
    z=linprog(c,A_ub=coo_matrix((V,(R,C)),shape=(row,nv)).tocsr(),b_ub=np.zeros(row),A_eq=coo_matrix(([1.]*nw,([0]*nw,range(nw))),shape=(1,nv)).tocsr(),b_eq=[1.],bounds=(0,None),method='highs');assert z.status==0
    return -z.fun
A={3:1/80,4:3/176}; nine=[k/10 for k in range(1,10)]
for n,pr,ts,name in ((3,[0,.5,1],nine,'3 levels'),(3,[0,1/3,2/3,1],nine,'4 levels'),(4,[0,1/3,2/3,1],nine,'4 levels'),(3,[0,1/3,2/3,1],[k/24 for k in range(1,24)],'4 levels, 23 thresholds'),
   (3,[0,.15,.3,.45,.6,.8,1],nine,'7 uneven'),(3,[0,.2,.4,.7,1],[k/20 for k in range(1,20)],'5 uneven, 19 thr'),(3,[k/12 for k in range(13)],[k/12+1/24 for k in range(12)],'13 levels, midpoints'),(4,[0,.2,.35,.65,1],nine,'5 uneven')):
    f=bound(n,pr,ts);print(f'n={n} K=2 {name}: lower bound {f:.6f} = {f/A[n]:.4f} of A*',flush=True)
```
