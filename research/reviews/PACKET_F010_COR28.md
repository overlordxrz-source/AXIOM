# Review packet: F010 manuscript, Corollary 2.8 (the value of adaptivity)

**Claim.** For 1 ≤ K < n, the least regret of a nonadaptive reader (fixed read set) is N(n,K) = 2^{-K}U(n−K),
attained only by {1,…,K}. For 2 ≤ K < n, A/N = 6M(3−2x)/(26M−e−(20M−e)x) > 9/13, and it tends to 9/13 as K and
n−K grow. B/N = (3−2x)/(4−3x) → 3/4. Suggested by ChatGPT (whose own 94-read-set check we have not seen); proof and
checks by the author.

|step|file|replay|expected|
|---|---|---|---|
|1|research/papers/F010/adaptive_reading.tex, Corollary 2.8 and its proof in §6|read; check every step|sound|
|2|experiments/f010_nonadaptive_check.py (uses f010_direct_eval.py, the previous reviewer's evaluator)|`.venv/bin/python experiments/f010_nonadaptive_check.py` into scratch|176 checks, 0 failures|
|3|results/F010_nonadaptive/check.stdout|includes 2,223 closed-form ratio checks|0 failures|

**Attack points.**
1. Does "nonadaptive regret = sup_a ρ(S,a) = max over runs of 2^{-i}U(m)" really follow from Lemma 3.3? Check the
   input that is 0 up to i and 1 from i+m+1, including runs touching the ends (i = 0, or i+m = n).
2. The claim "any other S leaves some r ≤ K unread, so a run with i ≤ K−1" — is the run containing r guaranteed to
   have i ≤ K−1, and m ≥ 1?
3. The inequality 2^{-K}/4 > 2^{-K}U(n−K): uses U < 1/6. Check U's range.
4. The algebra of A/N and the strict inequality > 9/13 for all 2 ≤ K < n; the limit.
5. The grid check covers only inputs on a grid. Is the upper side (no input beats the formula) carried by
   Lemma 3.3 alone, as stated?
6. Is "adaptivity cuts regret by less than 4/13, approached" worded correctly (supremum not attained)?
