# Second review of KNOWING.md: factor 4, Theorems 7 and 8 (fresh reviewer, 28 December 2026)
**Verdicts.** (A) Factor 4: **right** for facts of one number; rests on Seymour's list (recalled, not re-read). (B) Theorem 7: **right**, n is exactly best; one sentence loses a factor. (C) 8(a): **right**; 8(b): **wrong as written** (false for Theorem 6; the factor 4 fails too).
Own programs, logs: `scratch/review_knowing2/` (only `theirs.py` calls the author's code).

## (A) Outside theorems, from memory
- **Seymour 1976:** a pattern is a port exactly if no minor is 12,23,34; 12,23,24,34; 23,24,134; or {1..s} with all {i,s+1}, s ≥ 3. Complete; agrees with the circuit rules on 166 of 166 patterns (4 facts) and 2,725 of 2,725 drawn (5 facts). Minor = facts known or ignored: right; leaks carry over.
- **Tutte 1958, circuit form:** real vectors exist exactly if every circuit D has a w_D, nonzero exactly on D, such that any three circuits inside one set of nullity 2 have dependent w's. Used correctly; no connectedness needed; I re-proved it (dually, from a basis).
- **Lehman:** not needed. "M has vectors, so F has a map" is trivial; step 4 plus Theorem 4(a) shows that no map exists.

|step|verdict|reason|
|---|---|---|
|0, 1|right|Complete.|
|2|right|All cases recomputed; all 5,989 non-ports (4, 5 facts): never above 3 found.|
|3, start|right|Facts in no smallest set get vector 0.|
|3(i)|right|Larger series classes are handled. "Differ everywhere on P3" needs its reason: w3 = αw1+βw2, α+β = 1, w3 = 0 there, w1 not.|
|3(ii)|repairable|Count 4 is right (d' lives on D, so the support stays in T). Unsaid: *some* T exists for each D. Take a circuit C through q meeting D, a circuit X of M/D with q in X, X inside C−D; T = D+X. (Were X a circuit of M, it would equal C.)|
|3(iii)|repairable|Same repair for T' (M/T). Case split complete; the lines r−pi are distinct and miss p.|
|triples|complete|Three through q: (i); two and D: (ii); q outside T: (iii).|
|4|right|4 reached.|

**Search for a counterexample** (exact weights, hill climbing, also from nearly fitting real vectors): 1,124,227 weightings on ports, and duals, of Fano, Fano + free point, AG(2,3) with and without one point removed, Vámos, AG(3,2) with and without one plane relaxed, non-Pappus. Cheapest leak 2, 3 or 4, **never more, never none**; 4 for Fano, its dual, AG(3,2). Controls: Pappus (has vectors) reaches "no leak"; a path with one smallest set not cheap gives 7. Limit: where dimension alone allows 5 to 7, the search reached only 3; there the proof carries the claim.

## (B) Theorem 7
Both arrows proved ("some a" = at most a). 602,537 own cases, none broken; with R_(a−1) the first arrow breaks 39,006 times.
- **Sharper:** f(A | K) ≤ dim((R_a+K)/K)·a ≤ (n − |K|)·a.
- **n is best**, even for one question: readings q+x₁, x₁+x₂, …, x_(n−1): dim R₁ = n, q costs n. No other spaces do better: the first arrow forces everything here. The author's path meets n − |K| exactly, so "up to 1 or 2" is too weak.
- **Chain:** nested, so at most n increases, whatever the prices.
- **Loses a factor:** R₁, R_n, R_(n²), … alone fix prices only up to **n²**. n = 2: things at 3 each, against q+x, q−x at 4 each: same R₁, R₂, R₄, …, but q costs 3 and 8. Factor n needs all R_a and the prices where they change.

## (C) Theorem 8
**(a)** Proof complete; own check 184 of 184. The author's control says little: its weights also fail on 70 of 126 patterns that *have* a map.
**(b)** Theorems 4, 5: right, if "map" means spaces of at most b_i dimensions. Theorem 7: right, n = number of *numbers*. **Theorem 6: false.** Fact 2 = (x₂, x₂'), readings q+x₁+x₂, q+x₂'+x₃: 12 and 23 cost 1, 13 costs ∞, and 1 and 3 are not tied. Cancelling a shared fact needs one number.
**Factor 4 fails for bundles.** Facts = corners of the Petersen graph, two numbers each; helpful = its 15 edges. No map with two dimensions exists (a leak with ≤ 5 always does), yet generic weights need **5**. With b numbers, suitable graphs need at least 2b+1.

## Wording to change
1. Factor: "4, whatever the number of facts, *each one number*; rests on Seymour's list."
2. Theorem 7: "n − |K|, reached"; "n with the whole chain, n² with the powers".
3. 8(b): "Theorems 4, 5, 7 hold; Theorem 6 and factor 4 do not." Strike "The proofs never use ...".
4. "About B³ bits describe the worth" repeats the sentence struck under Theorem 5: *each map* fits; prices come on top.
5. Program headers: theorem numbers 7 and 8 are swapped.
