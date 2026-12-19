# X8 run: did accumulated knowledge make discovery cheaper? (registered; [independently reviewed](../../research/reviews/REVIEW_X8_RUN.md), corrections applied 2026-12-19)

Protocol [X8_RUN.md](../../research/preregistrations/X8_RUN.md), stamped 06:00:16 GMT 2026-12-19, before any library or transfer arm touched a held-out family. [Scores](score_run.txt), [re-test of accepted H4 rules](posthoc_h4.txt), raw data in `run/`.

## Answer
**No. In this form, memory made discovery dearer, and the links between fragments added nothing.**
1. **The links (registered primary contrast, H4): not supported.** L-rel used fewer evaluations than L-norel in 3 of 5 orders, and 4 were needed. All three of those rules are also **wrong**. They passed 35 small instances and fail 1.8–4.6% of larger ones. Counting correct rules, L-rel scores 0 of 5, the same as L-norel. At checkpoint 4 L-rel is lower in 1 of 5 orders, again with a wrong rule. The three rules at checkpoint 7 are two distinct rules.
2. **Remembering raised the cost of later discovery.** Adding what was learned to the search cost 1.5–1.7 times as many evaluations over training, in 5 of 5 orders, and lost one family that the memoryless search solves. The gap comes from two families. T7 is a real loss. T5 (about 36,000 evaluations in 4 of 5 orders) is an artifact: no arm solves it, and plain search runs out of programs at about 163,800 while the library arms run to the 200,000 budget. On the other five families the costs are nearly equal.
3. **The specialist rules that a practitioner already knows win by three orders of magnitude** on training, about 258 evaluations against 241,000, and they solve H3 in 37.

## Training: cumulative evaluations over 7 families
|arm|order 0|1|2|3|4|families found|
|---|---|---|---|---|---|---|
|no memory (plain)|241,464|241,781|241,414|241,394|241,333|6 of 7|
|fragments, no links (L-norel)|400,466|400,390|400,417|364,227|400,450|5 of 7|
|fragments + links (L-rel)|400,480|400,390|400,425|364,237|400,450|5 of 7|
|fragments + frequency only (L-cooc)|400,298|322,687|400,277|364,079|400,272|5 of 7 (order 1: 6, one wrong)|
|fragments + rewired links (L-rand)|400,449|400,390|400,425|364,196|400,450|5 of 7|
|random fragments|400,795|400,402|400,665|364,227|400,462|5 of 7|
|S-train, textbook rules|258|258|260|259|258|7 of 7|

- Numbers for failed searches are capped at 200,000, so the true gap is larger.
- **The mechanism.** Every stored fragment becomes one more choice at every position. T7 needs a program of size 10. Knowing only `sort by one attribute` (from T6) was already enough to push T7 beyond 200,000 evaluations, against 77,000 without it. This is the known depth-against-breadth trade ([prior art](../../research/prior_art/X9_HIGHER_ORDER_LIBRARIES.md)), measured here with all search costs charged. It is not a new phenomenon.
- Programs whose expanded form was already tried are charged again (2.6–7% of L-norel's T7 candidates, 21–46% of L-rel's). This is not the cause: with duplicates free, L-norel still misses T7. It does change one cell: L-cooc would find T7 in order 2 at 174,105.
- **Without a budget (reviewer, order 1 only), T7 costs 77,099 with no memory, 408,324 with fragments, and 673,612 with fragments and links.**

## Held out
|family|no memory|L-norel|L-rel|L-cooc|random fragments|textbook (S-train / S-full)|
|---|---|---|---|---|---|---|
|H1 fractional knapsack|type not in the DSL|–|–|–|–|no / **no, see below**|
|H2 interval partitioning|0/5|0/5|0/5|0/5|0/5|no / yes|
|H3 (reported apart; a copy for S-train), after 4 families|5/5, ~36,000|3/5|3/5|**5/5**, 1,067–83,163|3/5|yes, 37|
|H3 after 7 families|5/5, ~36,000|**0/5**|**0/5**|5/5, 2,113–82,039|0/5|yes, 37|
|**H4 Johnson (primary)**, correct rules after 7 families|0/5|0/5|0/5 (3 wrong)|0/5 (2 wrong)|**1/5 correct**|no / yes|
|H5, H6 (NP-hard controls)|0/5|0/5|0/5|0/5|0/5|no / yes|

- **Under L-norel, L-rel and L-rand, libraries holding T2's fragments did not find H3 (L-cooc's did).** At four families that is orders 0 and 3; at seven it is every order. Amount and content of experience are not separated. *(Corrected: this first read "more experience was worse".)*
- **A unigram model over all program nodes beat the relations on H3.** L-cooc as coded ranks primitives and attributes as well as fragments, which addendum 2 did not register. Ranking by fragment counts alone finds H3 in 1 of 5 orders at checkpoint 7 (post hoc test by the reviewer). L-cooc as coded kept H3 reachable in 10 of 10 tests. Once (order 1) it took 1,067 evaluations against 36,285, using a fragment taken from the wrong T7 rule accepted in that order; the same fragment belongs to the exact T7 rule. Summed over orders it still cost more than no memory: 185,450 against 180,227 after four families, 327,189 after seven.
- **A random library found Johnson's rule. The learned ones did not.**
  - In order 3 random fragments led to the key `p₁ + (1/[p₁ ≤ p₂])/p₂`, of size 10. It is exact on 20,000 of 20,000 fresh instances.
  - Proof: for p₁ ≤ p₂ the key is p₁ + 1/p₂, which sorts by p₁ with harmless ties. For p₁ > p₂ the DSL's protected 1/0 = 10¹⁸ makes it about 10¹⁸/p₂, so those jobs come last, in decreasing p₂. That is Johnson's rule, for positive integers of this size. It leans on the DSL's division convention.
  - One success in five orders is not evidence that random memory is good. It does show that the family was reachable and that learned content gave no advantage.
- **Wrong rules entered memory.** In order 1 L-cooc accepted a wrong rule for T7 (277 of 300 on audit) and built on it.

## Conventional solver, n = 12, 20 s limit ([data](run/conventional.jsonl))
HiGHS proves optimality on all 5 instances in a median of 0.002–0.08 s for T5, T6, T7, H1, H2, H3 and H6. So the two families that dominate all search costs here, T5 and T7, are ones where discovery buys nothing over a standard solver. It struggles on T1 and T2 (0/5 proved), T3 and T4 (3/5), H4 (0/5) and H5 (2/5).

## Forecasts: 8 of 11 on the right side of 50%, Brier .259, worse than always saying 50% (.25)
|#|p|outcome|
|---|---|---|
|F1 no DSL arm finds H4|.95|**miss**: at checkpoint 7, six arm-and-order cells accept a rule; one is correct|
|F2 none finds H2, H5 or H6|.97|hit|
|F3 plain finds H3 5/5|.90|hit|
|F4 L-norel finds H3 in ≥ 3/5 at checkpoint 7|.25|did not happen (0/5)|
|F5 L-rel < L-norel on H3 in ≥ 4/5|.20|did not happen (0/5)|
|F6 S-train solves H3|.95|hit|
|F7 experience makes discovery dearer|.80|happened, 5/5|
|F8 L-rel's training cost < L-norel's in ≥ 4/5|.30|did not happen (0/5)|
|F9 knowing T2 hides T7|.85|hit; understated, since T6 alone is enough|
|F10 no memory arm solves what S-train cannot|.93|**miss**: H4 by random fragments|
|F11 some accepted rule fails its audit|.10|**miss**: five distinct rules do (four for H4, one for T7)|

The three misses were all held with high confidence, which is why the Brier score is poor.

## Faults and limits
- **Verification was too weak.** 35 instances with n ≤ 7 accepted rules that are wrong on 1–8% of larger cases. Any future design needs a counterexample search or a proof step before a rule enters memory.
- **S-full shows no solution for H1**, although its ratio rule is exact there. Probable cause: my Task rounds solver optima to integers, which is right for the integer-valued families and wrong for fractional knapsack. H1's S-full row is **invalid** (the rule passes 35/35 against unrounded optima). The S-train row is valid: it has no rule for this solution type. No DSL arm ran on H1, so nothing else is affected.
- **L-rel's derived-from relation was defective.** `diff()` counts replacing a whole fragment as one edit, so all 56 of 56 fragment pairs were linked ([own check](controls/check_diff_bug.txt)). A strict definition changes H4 at checkpoint 7 by at most 1,128 evaluations and no verdict. The registered derived-from relation was therefore not tested.
- **Not reported, though registered:** near-optimal scores, cumulative cost over N instances and break-even, search cost per candidate against library size, and maintenance charged to L-rel (tiny: 92 operations per held-out snapshot, up to 195 cumulative in training).
- NN, L-flat and cache store the plain arm's solutions, so they know T7's rule when the libraries do not. The stamped protocol contains no code hash, and the hash list omits `fast_enum.py` and `engine.py`.
- Budget and size cap are choices. "Not found" means not within 200,000 evaluations at size ≤ 10.
- Seven training families share little structure: even a told prior moves T5 only 6.6 times closer ([count](../X9/count_prior.txt)). X8 therefore tests this library design on a thin curriculum. **It does not refute H3-Search in general, and it says nothing about H3-See.**
- Five orders share the same families, so they are not five independent replications.

**Correction note (2026-12-19).** The first round of review corrections (commit 92b5529) was taken from an unfinished draft of the review. One sentence from it was false for L-cooc, and two numbers were wrong. They are fixed here against the final review.

**Second correction note (2026-12-19).** The X8 close manifest was stamped at 07:31:44 GMT, before the reviewer's last wording changes. Three small wording fixes were made after it (L-rand added, origin of the fragment, maintenance figure). No number in a table and no verdict changed. The stamped manifest is left as it was; `MANIFEST_CLOSE_2.sha256` covers the current files.
