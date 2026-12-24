# EXTEND1: can a system build a useful extension of its own language? (24 December 2026)
*[Registered before](../../research/preregistrations/EXTEND1.md) · [reader output](run1_read.txt) · raw files `run1/`. **Status: [independently reviewed](../../research/reviews/REVIEW_EXTEND1.md) and corrected the same day.** A made world, a calibration.*

> ## The result after review: the helper wins its registered test and still loses to a rival I had left out
> **The registered numbers are real.** The reviewer's own program on 400 fresh fields gives the same leads (+0.84 over plain search, +1.02 over parts, +1.39 over reordering). Billing, timing and program are clean.
> **But every registered rival searches forwards only.** Search *from both ends* builds expressions forwards and also works backwards from the answers (undo φ, subtract a known function). It forms no new word and learns nothing. I rebuilt it with [my own program](../../experiments/extend/both.cpp) on the registered fields ([output](after_review/read.txt)); added after the run, so exploratory:
>
> |hidden helper|plain|self-made helper|**both ends, no helper**|both ends + helper|
> |---|---|---|---|---|
> |none|19.43|18.55|**20.00**|19.98|
> |5|19.55|19.27|**20.00**|20.00|
> |7|18.55|18.92|**19.92**|19.98|
> |9|17.07|18.22|**19.07**|19.65|
> |11 (200 fields)|16.62|17.33|**18.97**|19.44|
> |13|15.33|15.68|**18.60**|18.83|
>
> At 11 words the helper is 1.64 [1.35, 1.93] *behind*, although search from both ends uses less calculation (0.81 against 1.00 million). Reviewer, other fields and other code: 1.72 [1.49, 1.94].
> **What is left for the helper:** added to the better search it still gains 0.47 [0.34, 0.60] at 11 words and cuts the failures from 1.03 to 0.56 of 20. The limit of 0.5 is not shown to be reached there.
> *Later the same day, [EXTEND2](helper_or_order/READING.md): with leftover calculation used and order learned on both sides, the helper's extra gain over search from both ends is real but smaller, and mainly order: ~~75 to 91%~~ 51 to 91% of it, depending on the comparison; an expanded searcher that keeps its by-products beats the helper, and with nothing to find the helper does harm.*
> **So the claim shrinks to:** *a system can form a useful abstraction from its own solved problems, and at 9 and 11 words it beats every registered rival at equal total. A better search that we supplied, using only the old words, is worth more.* (It loses to plain search with no helper or 5 words, misses the margin at 7 and 13, and only ties four times the calculation at 11.)
> **Where the lead comes from:** +1.79 over plain search in the 57 fields where the hidden helper itself was among the candidates, +0.27 ± 0.26 in the other 143. *Added later: a comparison of two groups, not a cause. The groups start level (plain 16.70 and 16.59, search from both ends 18.93 and 18.99). On top of search from both ends the helper adds +0.88 [0.59, 1.16] in the 57 and +0.31 [0.17, 0.44] in the 143, so it helps in both.*
> **Limit of the comparison:** backward work is paid per test function, a helper once per field. With many more than 20 functions the ranking could turn; not tested.
> **My omission.** The same project had written down the night before that the strong rival is search from both ends ([check](../../research/assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md)). I did not carry it into this registration. It needs words that can be undone, which φ and + can; not every world allows that.

*What follows is the first reading, with the sentences the review overturned struck through. The main test at W = 11 and the harder test functions were chosen after practice rounds.*

**Main test: passed by the rule fixed beforehand.** At 11 words and equal total calculation, the system that forms a helper from its own solved problems solves 17.33 of 20 new functions. The closest rival, plain search, solves 16.62 (lead 0.70 [0.43, 0.98]; limit 0.5). It also leads the arm that only stores parts of solved expressions by 1.04 [0.78, 1.31], so by the registered wording it is an abstraction and not mere reuse *(in a narrow sense: the hidden helper has two places, and that shape was supplied)*.
**Second test: half passed.** With 5 of 10 examples noise it recognised a common structure in 54 of 60 fields (needed 80%). With 7 of 10 noise only in 32 of 60, 53% (needed 60%): **failed.** Controls: pure noise 0 of 60, no noise 60 of 60.

## The window
|length of the hidden helper|self-made helper|plain|reordering only|reordering, 4 × calculation|blind short helpers|parts only|
|---|---|---|---|---|---|---|
|none|18.55|**19.43**|18.82|19.53|18.52|18.52|
|5|19.27|**19.55**|19.32|19.67|19.23|19.25|
|7|**18.92**|18.55|18.17|18.97|18.48|18.27|
|9|**18.22**|17.07|16.35|17.62|16.65|16.92|
|11 (200 fields)|**17.33**|16.62|16.00|17.36|16.09|16.29|
|13|**15.68**|15.33|14.92|16.38|14.85|15.17|

(Bold: best at equal calculation, *told*, *hindsight* and *cautious* left out.) ~~A helper pays only in the middle.~~ *Among forward searches* a helper pays from about 9 words, and up to 13 at least (reviewer, 150 fields: +0.78 [0.43, 1.13]; my 60 fields were too few). Short ones are not needed. ~~For long ones the examples that use them can no longer be explained.~~ Where none exists, forming one costs 0.9 functions against plain search.
**~~No change of complexity.~~ A change of complexity is not shown.** Against four times the calculation the lead is −0.05, +0.60, −0.04, −0.70 at 7, 9, 11, 13 words. It does not grow with length. ~~The helper is worth a factor of about four at most lengths, not a new growth law.~~ *Against plain search at 11 words it is worth about three times the calculation (four not excluded), and the factor differs by length. One factor at four lengths cannot decide about growth. The hidden helper itself, given for free, is worth more the longer it is (0.65, 2.17, 2.47, 3.75 at 7, 9, 11, 13).*

## Telling the three causes apart
- *Outside the language:* recognised from four answers, at least 99.3% right, no line wrongly called outside. Known on paper.
- *Too long, but inside:* lines are proved inside, yet only about 20% are found after the extension. Here "search on" is the right diagnosis.
- *Too long or no structure* cannot be separated for a single function: 15 to 36% of the long expressions are found, no noise.
- *~~Longer search does not replace a new word~~ Longer search does not replace a well chosen word:* without noise, four times the calculation with the first failed table as the word solves 4.97 against 18.57 ~~(2.65 against 12.40 with 5 noise tables)~~ *(with noise the first table is noise half the time, so that comparison was unfair)*. Storing all tables is about as good (11.93, interval of the difference includes 0).

## The three possibilities
1. **Compositions and parts:** pay where the helper has one place (part 3: up to +4 functions over reordering). There plain storing of all solved tables does as well as anything cleverer, as said on paper. *(Part 3 was not reviewed and not compared with search from both ends. That search winning in part 2 is no evidence for this possibility either: we wrote it, the system did not discover it.)*
2. **New abstractions:** ~~pay in the window above, by a factor, not in growth.~~ *help every forward search, but less than searching from both ends; on top of that a small gain remains.*
3. **Improving the mechanism: not tested.** Room for it: a perfect choice among the same candidates would add at most about 1.0 function (part of that is automatic). The hidden helper itself is among the candidates in only 57 of 200 fields, and being told it adds 1.8. ~~*Finding better candidates has more room than choosing better.*~~ *That does not follow from these numbers (0.96 for choosing, 0.80 for the rest). A split test of the reviewer points the same way but is not decisive: honest choosing adds only 0.10 ± 0.29.*

**Forecasts:** 7 of 8 came true; the miss is recognition at 7 noise tables.
**Not billed, for any arm:** comparing the lists with the test answers, looking up training tables. A candidate's table is charged once although it is filled at each step (changes *effect* by 0.02).
**Supplied by us:** the world, "one helper with one or two places, cut from solved expressions", easy examples before hard tests. **Says nothing about** natural problems, HRLR, the Vagalinski Conjecture, or the real Stitch and DreamCoder.
