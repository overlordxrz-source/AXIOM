# OWNPROP2: does a learner find out by itself which of its experience fits a new field? No room, the line rests (31 December 2026)
**Status:** registered run finished ([registration](../../research/preregistrations/OWNPROP2.md), 557cde8c), one run, two seeds. [Reviewed](../../research/reviews/REVIEW_OWNPROP2.md): both verdicts stand, no fault in the programs, the reading corrected (old words struck through). [Output](verdict.log), all single prices in test_1.json and test_2.json. **Belongs to:** VC, second half; settles nothing about the conjecture as a whole.

## The three set-ups side by side
|set-up|did knowing the property help enough to test finding it?|came out|
|---|---|---|
|[NEXTQ](../NEXTQ/READING.md): best next question, full table known|told .436% extra price, untold .432%|no room, stopped|
|[OWNPROP](../OWNPROP/READING.md): 8 examples of a new field|3 of 6 fields, 4 needed; the net could not use even sums|no room, stopped|
|**OWNPROP2: 16 examples, learner shown to use every sort, 12 new fields**|**4 of 12 fields, 8 needed**|**no room, the line rests**|

## Result by the rules fixed beforehand
- **R, room: fails.** Only the four fields of even sums pass.
- **F, found:** does not count without room, and would have failed: the untold net gets .88 of the gain (.75 needed), but is within 5% of the told one in only 5 of 12 fields (8 needed).

|price of a state, mean of four fields|same sort (told)|all, untold|other sorts|best without stock|
|---|---|---|---|---|
|implies|9.35|9.35|10.04|12.66|
|exactly one of|14.04|14.54|15.14|15.94|
|even sums|10.40|11.93|25.44|19.88|
|all twelve|11.27|11.94|16.87|16.16|

"Best without stock" is the best of three ways picked for each field. Asking everything costs 20. **These ways are weak.** Two unlearned ways written by the review, after the result: naive Bayes pays 10.12 on implies and 14.67 on exactly one of; keeping every even sum of three things that held in all 16 examples pays 9.72 on even sums (written knowing the sort), **less than the net trained on that sort (10.40)**. With them the told net is nowhere 15% cheaper, and R passes in **0 of 12** fields ([output](review_unlearned.log)).

## Reading
1. **For two of the three sorts it hardly matters which experience one has.** Trained only on the *other* sorts, the net pays 7 to 8% more than with the right ones, and still less than ~~the ways without stock~~ *these three* ways without stock in 7 of 8 fields; against naive Bayes in only 4 of 8. Two explanations, not told apart by this run: a general way of reading examples that fits everything, or a structure the two sorts *share*. They do share one: once yes and no are swapped by lot, "exactly one of" also says "if this, then not that", which is an implication between two things. I overlooked that when I fixed the sorts. [Follow-up](../../experiments/OWNPROP2/cross.py), exploratory.
2. **For even sums the right experience decides much** (10.4 against 25.4, worse than asking everything). Untold mixed experience gets ~~nearly all~~ about 90% of that, but is 13 to 18% dearer than told in each of the four fields; part of this is fewer steps for each field (three times the steps, one seed: share over all fields .93, 7 of 12 within 5%, F would still fail). And an unlearned rule does it better than any net. So where a kind of structure is needed, the net does pick it up unasked. It has no notion of the field: it judges each group of three things by itself. That is not "discovering the property".
3. The mean share .88 comes almost wholly from the even sums. It must not be quoted as "the system finds 88% by itself".
4. "Knows the arrangement" is no lower limit: it asks greedily from 2,000 sampled states, and the told net beats it in three fields.

## Follow-up, exploratory: trained on one sort alone ([program with forecast](../../experiments/OWNPROP2/cross.py), e6751ab6; [output](cross.log); same twelve fields, two new seeds)
|played on|trained on implies|on exactly one of|on even sums|best without stock|
|---|---|---|---|---|
|implies|**9.44**|11.48|12.42|12.66|
|exactly one of|14.62|**13.96**|17.97|15.94|
|even sums|22.49|26.56|**10.14**|19.88|

- **Forecast half right.** Even sums alone on the one-of fields: above 17 expected, 17.97 came. On the implies fields above 13 expected, 12.42 came: **missed.** The rival (within 15% of the own sort on both, "one way of reading fits everything") fails too: 32% and 29% dearer.
- Single forecasts: one-of alone on implies 10.5, came 11.48; implies alone on one-of 15.5, came 14.62.
- Experience with *implies* serves the one-of fields nearly as well as their own (5% dearer; 8% without *dials*, where it is better than their own), as a shared structure would have it. The other way round it is 22% dearer, so the sharing is lopsided.
- So the nearness of the two sorts in the main run is at least partly a structure they share, and my choice of three "different" sorts was a mistake: it made room harder to find (with even sums alone as the "other" experience 10 of 12 fields would have passed against the three weak ways, none against the stronger ones). The gate stays failed.
- **This is no support for VC:** we put the structures into the fields ourselves, and that experience with a structure helps where the same structure recurs is what one would expect.

## Forecasts
R holds 45%: **no**. F's conditions 65%: **no**. Means same 14.5, all 15.0, other 20.5, best without stock 18, knows 8: came 11.3, 11.9, 16.9, 16.2, 8.2 (~~all easier~~ easier than I thought but for the last, the order right). Weakest for R implies, told against pairs: ~~yes~~ **no**; told beat pairs by enough in all four, it failed against the other sorts.

*Supplied by us:* the fields, the three sorts, groups of three, the cue, the prices. Two forms of the learner failed in development before this one; development was on spent fields only.

## What rests, and what would reopen it
The question "can a system find by itself the property that decides which experience helps" is **unanswered**: three made-up worlds did not let it be asked. Not to be tried in a fourth made-up world of the same kind. ~~It would need a real collection of problems where the right experience is already *known* to matter much in most fields.~~ It would need sorts shown beforehand to share no structure, and strong unlearned ways as rivals from the start; a real collection of problems is the better place.
