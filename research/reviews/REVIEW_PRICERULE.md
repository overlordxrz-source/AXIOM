# Review of PRICERULE (1 January 2027)
Fresh reviewer, commit 1042c3f5. No existing file changed. Programs and logs: `experiments/PRICERULE/review/`.

**Verdict: stands with caveats.** The five theorems are proved and mean what the README says; the worst-case claim on paper is right. Against it: the checker can again be fooled (two ways, exit 0 for one), one of the four new "wrong versions" is a true statement, and the result does not carry over to xor views (counterexample at n = 5).

## Blind reading (written before any other file was opened, comments removed)
Setting: any yes/no question f on 2^n worlds; a representation is any permutation s of the worlds; a tree then answers f. Price = sum over all worlds of phi(questions asked there), phi from natural numbers to natural numbers.
1. **BestForAll:** if s allows the least plain total, then for each never-falling phi it allows the least phi total. The tree is chosen *after* phi, so "one way for all prices" is not said.
2. **SameForStrict:** for strictly rising phi, "best for phi" and "best for plain counting" are the same property of s.
3. **OneIdeaForAllPrices:** a best s for one strict price and a best r for another are the same idea.
4. **BestInWorst:** if any representation has a tree with never more than K questions, a best s has one too. That it is the *same* tree as the average-best one is not said.
5. **RisingNotEnough:** one example exists. The constant price 0 already does it.

Not said: unequal worlds, unequal things, restricted renamings, the cost of the renaming itself.

## Points
1. **Commits and rerun: PASS.** Spec, AlikeSpec, PriceSpec unchanged since a64cd8d4. check.py: exit 0, output identical to the recorded log. The proof (182 lines) followed 3.5 minutes after the statements: the commits show their order, not that no proof existed before.
2. **Meaning: PASS, with notes.**
   - The content is in BestForAll. SameForStrict follows by splitting phi into d plus something rising; OneIdeaForAllPrices is SameForStrict plus LEANALIKE; BestInWorst is BestForAll for "1 if more than K". RisingNotEnough is nearly empty (price 0). None is true by definition otherwise.
   - *Natural numbers are no real limit.* A price is a constant plus the sum of (phi(d+1) − phi(d)) × (worlds still undecided after d), and the comb has the least of each at once; this works for real numbers. Paper only, not in Lean. Seven real or fractional prices tested: no exception.
   - *Missing and true, proved here in Lean* (PriceExtra.lean, three standard axioms, own build, not in check.py): `best_for_any_price`: BestForAll holds for **every** phi, falling ones too, because a way may ask a pointless question again. `one_way`: every average-cheapest way itself has, for every K, the fewest worlds with more than K questions, so one tree serves average and worst case.
3. **Own brute force: PASS.** All tables, n = 1 to 4, 13 strict prices (plain, square, 100^d, root, logarithm, 1 − 10^−d, d^.05, six random): always one best idea, and always the *same set of tables* as for the average. Non-strict prices always contain it, often with others: min(d,1) up to 74, min(d,2) up to 6, "more than 2" up to 6. "Not strict" does not always mean several: max(d−1, 0) leaves one.
4. **Worst case (paper): PASS, the text has gaps.**
   - Least = n − v: right; checked for every m, n ≤ 10.
   - One idea if m or 2^n − m is 0 or a power of 2: right. The blocks are half-fixed pieces of at least 2^v worlds, so the yes set is one such block.
   - Several otherwise: right, but the existence of the two tables is only asserted. Fill-in: with k odd and below half on n' = n − v things, take k worlds of even parity (no neighbouring pair), or k worlds with a neighbouring pair. Above half, use the no worlds: yes pairs minus no pairs is fixed by k. With v idle things the pair count becomes 2^v·E + v·2^(v−1)·k, so the difference stays.
   - n = 5, all m from 0 to 32: agrees everywhere. One idea for 0, 1, 2, 4, 8, 16, 24, 28, 30, 31, 32; exactly 10 for 3, 131 for 5, 14 for 12 and 20; at least 3 for 6 (lower bound), up to 158,658 for 15 and 17.
5. **Checker: FAIL as a guard, no effect on this proof.** Read in full: PriceProof contains no axiom, macro, notation or file access.
   - *Attack A (attack.py A):* `axiom cheat : BestForAll` in PriceProof plus a new meaning for `#print axioms`. **The whole check.py passes, exit 0**, best_for_all unproved. Cause: PriceCompare looks at types but not axioms, the replay accepts any axiom, and Audit prints the list *after* reading the proof file.
   - *Attack B:* PriceProof rewrites PriceSpec.olean while it is built, so BestInWorst becomes "True or …", and switches the kernel off for one theorem. Comparison, replay and axiom list all pass. The full check.py with all controls was not run on B.
   - *Repair:* AxiomCompare.lean reads the axioms from the finished proofs as data. It accepts the real proofs and refuses A. It does not stop B; for that the statement files must be built again apart, or their .olean hashes compared at the end (proposed, not tested).
   - *New wrong versions:* **"best for any price, also a falling one" is TRUE** (`best_for_any_price`), so it is no false statement; replace or relabel it. The other three are false, proved in Lean (`w2`, `w3`, `w4`). w4 only falls through K = 0. This is the mistake already corrected once in LEANVIEWS.
6. **Where it stops (EXPLORATORY).**

|Assumption dropped|Does the best representation change with the strict price?|
|---|---|
|Worlds with unequal weights, n = 3, 48 cases, all 40,320 renamings|No, same best set each time|
|Things with unequal prices, n = 3 and 4, 200 cases|No, same single idea|
|Yes and no of one thing priced differently, n = 3 and 4, 200 cases|The table can turn, the idea stays|
|Three answers, n = 3|No, but there can be **several** ideas: 5 for 3, 3, 2 worlds|
|Xor views only, n ≤ 4, all 47 kinds|No, though up to 3 ideas tie; the worst case adds more|
|**Xor views only, n = 5, 38 sampled kinds, all 83,328 views each**|**Yes. In 4 of 38 no view is best for all six prices; in 6 more the best sets differ but overlap. In 6 of 38 some average-best view is not best in the worst world**|

   - Witness (witness.log, two codes): yes worlds 1, 4, 6, 10, 13, 14, 15, 17, 18, 19, 21. Two views both have the least average total, 102. For d² one costs 350, the other 358; for the root 56.571 against 56.443. No view is best for both.
   - *Why unequal worlds and things do not matter (paper):* after d questions the decided yes worlds are a multiple of 2^(n−d), likewise the no worlds. The comb reaches the largest multiple for both at every d; put the heaviest worlds first and ask the cheapest things first. So **the assumption that carries the result is that every renaming is allowed**, not equal weights.
   - boundary.log shows some "overlap" for unequal things; that was rounding with 50^d. The exact rerun (boundary2.log) has none.
7. **Registration and README: PARTIAL.** The rows of the table are justified. Change: name the true "wrong version"; add the xor counterexample beside the result, since VC mostly works with restricted views; say that rising_not_enough rests on the price 0.

## Strongest fair sentence
"Proved in Lean: for one yes/no question on n yes/no things, all worlds counted equally and every permutation of the worlds allowed as a representation, the representations that are cheapest on average are exactly the cheapest ones for every price that strictly rises with the number of questions, and they are one idea; they also need no more questions than necessary in the worst world."

**May not be said:** that every problem has one best way; that the best way never depends on the price (false for xor views, n = 5); that there is one best way to *ask* (the one table can have several cheapest trees); that this holds for several answers; that it is the only best one in the worst case; that structure does not matter, or that VC is supported or refuted. Allowing every permutation, at no cost, removes the structure of the question beforehand: only the number of yes worlds is left.

## Not checked
n above 5; exact counts for m = 6, 10, 14, 18, 22, 26 at n = 5 (lower bounds only); all 188 xor kinds at n = 5 (38 sampled); real-valued prices, unequal worlds and unequal things in Lean; Lean's kernel and exporter; novelty.
