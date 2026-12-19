# Independent review: X8 run (packet items 1-7), 2026-12-19

Reviewer: fresh agent with no shared context. No existing file was changed and nothing was committed. Scratch code and outputs were in a temporary directory, so the numbers below are the record.
Two kinds of check, kept apart:
- **Own code:** grammar, enumerator, evaluator, T7 cost and brute-force optima, Johnson tests, and tables from the raw JSONL. Nothing is imported from the repo.
- **Replay:** repo modules used read-only, with one thing changed at a time.

## Verdicts
|item|verdict|
|---|---|
|1 primary contrast (L-rel against L-norel, H4)|**established with caveats**: 3/5 and all three rules wrong, so "not supported" stands. L-rel has a relation bug (below), which does not explain the result in the cells I re-ran|
|2 memory dearer, loses T7, cause is added leaves|**established with caveats**: real breadth, not duplicates. The 1.5-1.7x is a ratio of budget-truncated numbers|
|3 L-cooc on H3, sums, "more experience was worse"|numbers **established**; "simple frequency beat the relations" **not established** as worded; "more experience was worse" is **confounded**|
|4 both Johnson keys|**established**|
|5 arms faithful to the addenda|**not established**: one bug and several undeclared departures|
|6 cap, memo, code hashes|**established with caveats** (the duplicate charge changes one cell; provenance limits)|
|7 H1 rows invalid because of rounding|**S-full: established. S-train: wrong**, that row is valid|
|Correction 3 in READING.md|withdrawal of the gate verdict **right**; three statements need repair|

## 1. Primary contrast
- My recomputation from raw data agrees. Checkpoint 7: L-rel 200,000 / 67,954 / 200,000 / 134,889 / 63,947 against L-norel 200,000 in every order. The audits of the three accepted rules are 284, 295 and 282 of 300.
- They are two distinct rules, not three: orders 1 and 4 accepted the same one.
- **Checkpoint 4 is missing from the reading**, although addendum 2 asks for "each checkpoint". L-rel is lower in 1/5 orders (order 3, 141,065, rule wrong, 295/300).
- L-rel did reach *wrong* rules sooner in 3 orders, so it is not identical to L-norel on H4. The "correct rules" criterion was applied after the outcome. It is conservative here.

### Why L-rel performs like L-norel
1. **Order acts only inside a size level (registered).** It cannot help if the budget ends before the target's level. With fragments from T2 (orders 0, 3, 4), T7 searches stop at size 9, and the rule has size 10.
2. **No back-off.** A (parent, slot) never seen in a solved program gives every child the same score. No `gpack` program had been stored by L-rel, so all `gpack` slots are uninformative. In order 1, T7, the 105,376 candidates of size 9 share **3** distinct scores. Ties fall back to plain order, which is L-norel's order.
3. **What signal there is points to what is already known.** It ranks `argsort(attribute)` and its stored copy first. In that search 46% of L-rel's charged candidates repeat an already tried program, against 2.6% for L-norel.

**The budget hides a loss for L-rel.** With the budget removed (order 1, T7, T6's fragments only; replay):
|arm|evaluations to the exact T7 rule|
|---|---|
|no memory|77,099|
|L-norel|408,324|
|L-rel|673,612|

So on T7 the links made search 1.65 times dearer than the same fragments without links. The run logs both as 200,000. One order only.

## 2. Is the loss of T7 caused by added leaves, or by charged duplicates?
**Own code.** Program counts for the subset type are 16, 24, 1,768, 4,904, 157,056 and 663,048 at sizes 6-11. The cumulative counts are 163,768 (size <= 10) and 826,816 (size <= 11), the same as the repo's.

|T7|found?|evaluations|
|---|---|---|
|plain, repo order, replay (4 orders)|yes|77,099-77,227|
|plain, **my** within-level order|yes|145,873 and 145,782 (2 seeds)|
|+ T6's fragment, my order, 200,000 budget|**no**|200,000|
|same, no budget|yes|703,912|
|same, no budget, duplicates free|yes|598,151|
|+ T6's fragments, repo order, no budget|yes|408,324|
|same, duplicates free|yes|341,332|

- "Near 77,000" is right for the repo's enumeration order, and only for it. Another legitimate order doubles it. All 163,768 programs up to size 10 fit in the budget, so plain search finds T7 in any order. The library arm's failure is robust in both orders I tried.
- **Duplicates are charged, as suspected**, but they are not the cause. A duplicate here is a candidate whose library-expanded form was already tried in the same search. `Task.check` returns the stored cost and `search` adds it again.

|T7 search, share of candidates that are duplicates|order 1|order 2|order 0|order 3|
|---|---|---|---|---|
|L-norel|2.6%|2.6%|7.0%|7.0%|
|L-rel|46%|46%|21%|24%|
|L-cooc|12%|14%|17%|not run|

- With duplicates free, L-norel still misses T7 in orders 0-3 and L-rel in orders 0-2 (not run in order 3).
- **One cell does change.** L-cooc in order 2 finds the *exact* T7 rule at 174,105 (2,000/2,000 fresh instances) when duplicates are free. The run logs a failure. It is still 2.3 times dearer than plain.
- The cause is breadth: a size-1 leaf for `argsort(attribute)` brings programs of plain size 11 into the size-10 levels. There are 112,408 candidates up to size 9 instead of 6,712.
- T6 gives two fragments, not one. The second, `listsched(...)`, has the wrong type here and cannot be used, so the reading's sentence is right in effect.

**The headline ratio.** Recomputed: 1.66, 1.66, 1.66, 1.51, 1.66 (L-cooc 1.33 in order 1). The gap comes from two families only:
- **T7**, about 122,800-122,900 per order: a real loss, truncated by the budget.
- **T5**, about 36,000 in 4 of 5 orders: neither arm solves it. Plain *exhausts* size <= 10 at about 163,800, and the library arm stops at 200,000. This is an artifact of cap and budget, not dearer discovery of anything.
- On the other five families L-norel differs by +2 evaluations in total. L-cooc is cheaper there by 116-176.
- Without T5 the ratio would be about 2.6, still truncated. The direction stands.

## 3. L-cooc and H3
- The sums are right: 180,227 plain; 185,450 and 327,189 for L-cooc; 10 of 10 found, all audited 300/300.
- **L-cooc is not the registered control.** Addendum 2 ranks *fragments* by how often they occurred. The code ranks *every node*, including primitives, attributes and constants (a unigram model over programs). This is not declared.
- I ran a version that ranks by fragment counts only (sum of counts of the stored fragments used, ties in plain order). Results on H3 at checkpoint 7:

|order|0|1|2|3|4|
|---|---|---|---|---|---|
|L-cooc as coded (logged)|80,791|2,113|82,039|81,263|80,983|
|fragments ranked only|not found|10,000|not found|not found|not found|

- So the 10/10 cannot be credited to fragment frequency alone. The addendum gives no formula for a whole program, so my version is one reading of it, and it was run after the outcome.
- The 1,067 and 2,113 results (order 1) use the fragment `le(d, col d)`, which came from the **wrong** T7 rule accepted in that order. The reading mentions the wrong rule but does not link it to its best H3 number.
- "More experience was worse" matches the counts (3/5, then 0/5). But at checkpoint 4 the failures are exactly the two orders that already knew T2 (0 and 3), and at checkpoint 7 every order knows T2. The variable is *which* fragments are stored (8 bound leaves instead of 4), not the amount of experience.

## 4. Johnson keys
**Proofs: correct, including ties.**
- *Size 12.* p1 < p2 gives -1/p1; otherwise the key is 1/p2. Signs separate the groups. Equal keys occur only for equal p1 in the first group or equal p2 in the second, and both are harmless in Johnson's rule.
- *Random library.* p1 <= p2 gives p1 + 1/p2, with 0 < 1/p2 <= 1. 1/p2 = 1 only for p1 = p2 = 1 (key 2), and the next p1 value gives a key above 2, so different p1 never collide and the order by p1 is strict. p1 > p2 gives about 1e18/p2.

**Own check in floating point.** Over all pairs in 1..29, 1..200 and 1..1000, every Johnson class lies strictly below the next: 0 violations for both keys. Brute force over all sequences, n <= 6: both optimal on 3,000/3,000. The near miss 1/p2 - 1/p1 fails on 109, so the test can fail.

**Range.** The random key is exact only while p1 is small against the gap 1e18/p2^2. It passed my tests at 1e5 and fails at 1e8. By the bound, it is safe while max p^3 is below about 1e18. "Positive integers of this size" is therefore the right wording.

## 5. Fidelity of the arms (arms.py, run_arms.py, read line by line)
**Bug: `derived-from` links everything to everything.** `diff()` returns 1 whenever two fragments differ at the root operator, so replacing a whole tree counts as "one edit". After all training, **56 of 56** ordered fragment pairs are "one edit apart" in every order, 50 of them with different root operators. Addendum 1 defines the relation as "obtained from another by one edit". In L-rel it is a uniform smear at half weight and carries no information.

*Does it matter here?* I re-ran L-rel with a strict definition (operator swap with equal arguments, or one proper subterm):

|L-rel on H4, checkpoint 7|order 0|1|2|3|4|
|---|---|---|---|---|---|
|as run (replay equals the log)|not found|67,954|not found|134,889|63,947|
|strict one-edit links|not found|67,858|not found|133,761|63,819|

The accepted rules are the same wrong ones in orders 1, 3 and 4.

In order 1, H3 at checkpoint 4 (40,575) and T4 (212) are identical. T7 and H4 at checkpoint 4 hit the budget in both versions, so they say nothing. The bug does not produce the negative result in these cells, but the registered "relations" were only half tested.

**Departures not declared in X8_RUN.md or RUN_READING.md**
- L-cooc ranks primitives too (section 3).
- The design promises exact and near-optimal results separately, cumulative cost over N instances with break-even N*, and the utility measurement. None is reported or declared dropped.
- Maintenance cost: addendum 2 says it is charged to L-rel; X8_RUN says it is "reported on its own". It is logged, but RUN_READING neither charges nor reports it. It is tiny (92 operations at checkpoint 7), and held-out rows show only the snapshot's last rebuild, not the cumulative cost.

**Consistent with the registration**
- L-norel and L-rel have the same fragments and reachable set wherever their solved families agree, which is true in all five orders.
- L-random matches the number of fragments. NN, L-flat and cache are as described in X8_RUN.md. They store the *plain* arm's solutions, so they know T7's rule when the libraries do not; say so.
- Keeping every subterm of size >= 2 differs from the design's "used at least twice", but addendum 2 fixes `engine.schemas_of`.
- I found no error in how fragments are bound to attributes.

## 6. Cap, memo, stamps
- **Cap:** no row is flagged, and the largest number scored in a whole search is 1,935,294, below 2,000,000 for a single level. It changed nothing.
- **Memo:** verdicts are deterministic. Every logged count I replayed with a fresh memo or another arm order came out identical. It saves time only. Duplicate charging is a separate matter (section 2).
- **Stamps:** all six X8 receipts verify with both authorities. A copy with one line added fails. X8_RUN is stamped 06:00:16 GMT.
- **Hashes:** the 3 files in `code_sha256.txt` match, and so do the DSL, training, specialist and held-out freezes. No file used by the run changed after commit 03f88c7.
- **Limits.** The stamped text contains no code hash, so the link from stamp to code rests on local git dates. The manifest omits `fast_enum.py` and `engine.py`, which the run uses.
- **Order of events.** The raw files were created at 01:00:17 local, one second after the stamp, and first committed at 02:07:38, before scoring. No held-out result of a library arm appears in git before the stamp, except the disclosed size-7 counts. `score_run.py` was committed at 01:03:46, while outcomes were already being written. "Before any outcome was read" is the author's statement; git cannot show it.

## 7. H1
- **S-full: confirmed.** On the run's own instances the ratio rule passes 18, 25, 19, 21 and 18 of 35 against the rounded optimum, and **35/35 in every order** against the unrounded one.
- **S-train: the claim is wrong.** It has no rule for the solution type "fractions" (0 candidates), so it fails whatever the rounding. The row is valid.

## Correction 3 (READING.md)
Right: the size-7 cap was the error, T7 and H3 are reachable, and the counts 77,096 / 35,891 / 826,950 fit my program counts. "Every program tried" for T5 up to size 11 matches my 826,816. To repair:
- The H4 row says "not up to size 7; sizes 8-12 not exhausted". `deep_search.txt` exhausted size 8 (131,252 programs, none exact).
- Size 12 is superseded: the run found an exact key of size 10.
- "An exact program would put an NP-hard problem in P" holds for unbounded inputs only. The generators bound the numbers (below 30 or 50), where both problems have polynomial dynamic programmes.

## Other claims in RUN_READING.md
Confirmed from raw data: both tables; S-train 258-260; 8 of 11 forecasts; Brier .259; five distinct wrong rules; failure rates 1.8-4.6%; the HiGHS counts and medians. "Discovery buys nothing over a standard solver" for T5 and T7 was measured at n = 12 only.

## Required corrections (exact wording)
1. **RUN_READING, answer 2, append:** "The gap comes from two families. T7 is a real loss. T5 (about 36,000 evaluations in 4 of 5 orders) is an artifact: no arm solves it, and plain search runs out of programs at about 163,800 while the library arms run to the 200,000 budget. On the other five families the costs are nearly equal."
2. **RUN_READING, mechanism, append:** "Programs whose expanded form was already tried are charged again (2.6-7% of L-norel's T7 candidates, 21-46% of L-rel's). This is not the cause: with duplicates free, L-norel still misses T7. It does change one cell: L-cooc would find T7 in order 2 at 174,105. Without a budget, in order 1, T7 costs 408,324 for L-norel and 673,612 for L-rel, against 77,099 with no memory."
3. **RUN_READING, faults, add:** "L-rel's derived-from relation was defective: `diff()` counts replacing a whole fragment as one edit, so all 56 of 56 fragment pairs were linked. A strict definition changes H4 at checkpoint 7 by at most 1,128 evaluations and no verdict. The registered derived-from relation was therefore not tested."
4. **RUN_READING, replace "Simple frequency beat the relations. Ranking by how often a piece occurred (L-cooc)" with:** "A unigram model over all program nodes beat the relations on H3. L-cooc as coded ranks primitives and attributes as well as fragments, which addendum 2 did not register. Ranking by fragment counts alone finds H3 in 1 of 5 orders at checkpoint 7 (post hoc test by the reviewer)."
5. **RUN_READING, after "1,067 evaluations against 36,285", add:** "using a fragment taken from the wrong T7 rule accepted in that order; the same fragment belongs to the exact T7 rule".
6. **RUN_READING, replace "More experience was worse." with:** "Under L-norel, L-rel and L-rand, libraries holding T2's fragments did not find H3 (L-cooc's did). At four families that is orders 0 and 3; at seven it is every order. Amount and content of experience are not separated."
7. **RUN_READING, H1, replace "H1's S-full and S-train rows are invalid" with:** "H1's S-full row is invalid (the rule passes 35/35 against unrounded optima). The S-train row is valid: it has no rule for this solution type."
8. **RUN_READING, answer 1, add:** "At checkpoint 4 L-rel is lower in 1 of 5 orders, again with a wrong rule. The three rules at checkpoint 7 are two distinct rules."
9. **RUN_READING, limits, add:** "Not reported, though registered: near-optimal scores, cumulative cost over N instances and break-even, search cost per candidate against library size, and maintenance charged to L-rel."
10. **READING, Correction 3, H4 row:** "yes (size 10, found in the run; relies on the DSL's 1/0 = 1e18) | not up to size 8; larger sizes not exhausted". H5/H6 row: add "for unbounded inputs".
11. **HANDOFF.md** still says "nothing run on held-out yet". Update it.

## Note on versions
An unfinished draft of this file was committed by another session in 92b5529, and corrections were taken from it into RUN_READING.md and READING.md. This version supersedes it. These differences matter:
- The draft had two unfilled placeholder tables (sections 3 and 5).
- The draft said the strict-link change is "at most about 130 evaluations". The right figure is 1,128 (order 3).
- The draft's wording for correction 6 omitted "Under L-norel, L-rel and L-rand". As now written in RUN_READING it is **false for L-cooc**, which holds T2's fragments and finds H3 in every order.
- RUN_READING now says maintenance is "at most 92 operations". That is the held-out snapshot value; the cumulative L-rel value logged in training reaches 195.
- The fragments-only test of L-cooc (1 of 5) was not in the draft, so correction 4 is incomplete in RUN_READING.

My statements about what the reading says or omits refer to commit de1a76e, the version I was asked to review.

## What I could not check
- Whether anyone looked at the outcome files between 01:00:17 and the scorer commit, and whether the two blind agents read only what they declared.
- Whether an exact H4 key of size 9 exists, or any exact program for H2.
- The X8 baselines' historical forecasts beyond the arithmetic of their scores.
- The full run. I replayed selected cells, not all 1,050 rows. T7 in order 4 and the strict-edit variant on H3 at checkpoint 7 were not run.
- The within-level order of the repo's enumerator was replayed, not derived independently. My own enumerator uses a different order.
- Packet items 8-11 (X9) were out of scope.
- Process note: for about two minutes I had four compute processes running, one over the limit I was given; I stopped one. Counts are deterministic, so no number depends on it.
