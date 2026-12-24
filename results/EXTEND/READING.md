# EXTEND1: can a system build a useful extension of its own language? (24 December 2026)
*[Registered before](../../research/preregistrations/EXTEND1.md) · [reader output](run1_read.txt) · raw files `run1/`. **Status: not yet independently reviewed.** A made world, a calibration.*

**Main test: passed by the rule fixed beforehand.** At 11 words and equal total calculation, the system that forms a helper from its own solved problems solves 17.33 of 20 new functions. The closest rival, plain search, solves 16.62 (lead 0.70 [0.43, 0.98]; limit 0.5). It also leads the arm that only stores parts of solved expressions by 1.04 [0.78, 1.31], so by the registered wording it is an abstraction and not mere reuse.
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

(Bold: best at equal calculation, *told*, *hindsight* and *cautious* left out.) A helper pays only in the middle. Short ones are not needed. For long ones the examples that use them can no longer be explained. Where none exists, forming one costs 0.9 functions against plain search.
**No change of complexity.** Against four times the calculation the lead is −0.05, +0.60, −0.04, −0.70 at 7, 9, 11, 13 words. It does not grow with length. The helper is worth a factor of about four at most lengths, not a new growth law.

## Telling the three causes apart
- *Outside the language:* recognised from four answers, at least 99.3% right, no line wrongly called outside. Known on paper.
- *Too long, but inside:* lines are proved inside, yet only about 20% are found after the extension. Here "search on" is the right diagnosis.
- *Too long or no structure* cannot be separated for a single function: 15 to 36% of the long expressions are found, no noise.
- *Longer search does not replace a new word:* four times the calculation with the first failed table solves 2.65 against 12.40 with a well chosen word (5 noise tables). Storing all tables is about as good (11.93, interval of the difference includes 0).

## The three possibilities
1. **Compositions and parts:** pay where the helper has one place (part 3: up to +4 functions over reordering). There plain storing of all solved tables does as well as anything cleverer, as said on paper.
2. **New abstractions:** pay in the window above, by a factor, not in growth.
3. **Improving the mechanism: not tested.** Room for it: a perfect choice among the same candidates would add at most about 1.0 function (part of that is automatic). The hidden helper itself is among the candidates in only 57 of 200 fields, and being told it adds 1.8. *Finding better candidates has more room than choosing better.*

**Forecasts:** 7 of 8 came true; the miss is recognition at 7 noise tables.
**Supplied by us:** the world, "one helper with one or two places, cut from solved expressions", easy examples before hard tests. **Says nothing about** natural problems, HRLR, the Vagalinski Conjecture, or the real Stitch and DreamCoder.
