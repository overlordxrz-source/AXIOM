# SAMEWAY: result (1 January 2027), [reviewed](../../research/reviews/REVIEW_SAMEWAY.md): stands with caveats
[Registration](../../research/preregistrations/SAMEWAY.md). One run on the unseen papers ([log](fresh.log)), control ([log](fresh_shuffled.log)). 30,426 papers after the cap of 600, 92 cases, 22 methods.

|| needed | came out | |
|---|---|---|---|
|S1|mean at least .60, lower end above .57, two thirds of cases above .55|.695 [.672, .719]; 90 of 92|holds|
|S2|meaning minus words: range above 0|+.032 [.023, .042]|holds|
|S3|share of the own field's score: lower end above .5|.84 [.77, .91]|holds|
|control|.47 to .53|.501 [.495, .507]|in order|

~~By the rules the claim is made: **which way people choose follows something in the problem that unrelated fields share.**~~ *The rules hold, my wording does not (review):* a third of the labels are not choices, and the fields are not shown to be unrelated. Forecasts: S1, S2, S3 and the claim right; own field rising more than the other with more papers wrong (+.033 against +.049).

## After the review
**Fair sentence:** from the first sentence of a summary, a reader trained only on other fields puts papers with and without a given method in the right order in about 70% of pairs from one subfield (50% is guessing); about 66% when nearby fields are left out; about 62 to 66% among methods that could do the same job. So the methods authors name go together with something in how problems are described that carries across fields.

|the reviewer's test|score|
|---|---|
|same topic under another label? nearer half of the other subfields left out|.660 [.639, .685], 83% of the signal|
|that, and no sentence with a method's jargon|.614 [.599, .629]|
|**only methods that compete for the same job**|**.663 [.632, .699]**; .621 with papers that really use the method and no jargon|
|wording says the method is used|.668|
|style and year alone|.559|

- **Nearest to VC** is the third line: it is not only the kind of task.
- ~~Share .84~~: too high, small own-field sets. Where the own field has 400 papers or more: .75 [.69, .79]. S3 still holds.
- S2 is small and may be the language model's knowledge of synonyms.
- **Labels:** 38 of 60 read papers really use the named method (one reader).

**For VC, second half:** it passed a test it could have failed; weak support. **Not shown:** that structure was found or decides anything, that the chosen way is the best, that habit or the model's own knowledge does not explain it.
**What would go further:** cases in which somebody measured which way was better, not only which was chosen.
