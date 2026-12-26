# CARRY1: what must agree before a best method can be carried over? (26 December 2026, 20:16; corrected 20:26 after review)
*Exploratory, small, on finite grids. [Written before](../../research/preregistrations/CARRY1.md) · [program](../../experiments/vc/carry.py) · [table](table.txt) · other sizes: [program](../../experiments/vc/carry_more.py), `more_*.txt` (grids too coarse, see below) · **[reviewed by a fresh agent](../../research/reviews/REVIEW_CARRY1.md): arithmetic right, my main conclusion wrong** · [own check on finer grids](finer/).*

## Withdrawn (the first version said this, and the owner was told the first sentence)
- ~~Neither the question asked, nor the yardstick, nor when the threshold is known moves the best first query. The one thing that moves it is the budget.~~ **True only for four values and two reads.** With five values and one read, average instead of worst case moves the best first query from 1 to 2. With five values and three reads, a threshold known beforehand changes {1, 3} into {2, 3, 4}; with seven values and three reads it becomes {4} alone, which has nothing in common with {1, 3}. Reversed weights moved it even in my own table.
- ~~One more query costs little, 6%.~~ 11% (exactly 10/9) once the grid contains the worst answer 1/9; 10 to 25% at other sizes; one query fewer costs 57%.
- ~~Four of five read: weights do move the first query; three queries: 1/3 weights add one.~~ Effects of grids with only 7 and 9 values. They vanish on finer grids, as F010's theorem demands. I should have checked them against the theorem.
- ~~When what is known, and how fast weights fall, cost far more than changing the question.~~ Only for some thresholds and for weights falling by 1/3 at four values. Equal weights, which I had computed and left out here, cost at most 3%.
- ~~Whole old method unchanged.~~ Only the *reading plan* was kept; the final answer was chosen afresh and perfectly for the new task.

**Why it went wrong:** I looked at one size, wrote a general sentence, and read the follow-up at other sizes without the average and without asking why some lines said "best is 0". A general sentence needs at least three sizes *with every ingredient*.

## What stands
Four sorted values, two may be read; old task: insert a threshold with the least worst loss. Losses relative to the best (1.00 = nothing lost), grid values, up to about 5% off. Best to worst of all old best reading plans; the lower number needs knowledge of the new task, the upper one is guaranteed.

|changed|best first query|old first query, then perfect|old reading plan kept, answer chosen anew|
|---|---|---|---|
|scale only (control)|2|1.00|1.00|
|question: reconstruct all values|2|1.00|1.10 to 1.15 (continuous: 1.154)|
|question: weighted sum|2|1.00|1.06 to 1.41|
|slot drawn at random|2|1.00|1.07 to 1.10 (continuous: 1.06)|
|equal weights|any|1.00|1.00 to 1.03|
|weights fall by 1/3|2|1.00|2.04 to 2.14|
|average over all lists, nine values|2|1.00|1.04 to 1.13|
|threshold known beforehand|2|1.00|1.0 to 3.0; 8 for every threshold below about .115|
|one more query|1 or 3|1.06 (continuous: 1.11)|1.06 to 2.00|
|one query fewer|1|1.57|–|
|weights reversed (control: must break)|3|2.22|4.44|

1. **Changing only the question, or drawing the slot at random, left the best first query where it was at every size tried** (up to eight values; proved for reconstruction ([review of Proposition 1](../../research/reviews/REVIEW_PROP1_TWOBATCH.md), attack 5) and for the random slot ([F010](../../research/papers/F010/inspection_2026-12-26/F010_suggested.tex), Theorem 1.1); for the weighted sum only computed). The later steps can cost up to 41%.
2. **One query more or fewer moves the best first query to a set that shares nothing with the old one; two more keep every old best first query best.** Proved (F010, Theorem 1.1): with K queries the best first ones are exactly the ranks up to K with the same parity as K, for example {2} for two, {1, 3} for three, {2, 4} for four. ~~"The number of queries moves it", without this limit~~ (so written at 20:26, corrected 20:29; the same mistake again: a sentence wider than its source).
3. **When the threshold becomes known, and which yardstick is used, can move it too, depending on the size.**
4. **Astra's pair:** the two methods must part exactly when the first answer lies between 1/5 and 3/13. Copying costs 15/13 for every old best plan, one compromise plan for both tasks 65/63. Both right, for four values and two queries.
5. **Upper bound, proved:** compare the price of every way of not knowing something in the new and in the old task; *spread* = largest over smallest ratio. An old best reading plan loses at most the factor *spread*, if moves, number of reads and possible answers are the same, both tasks look at the worst case, the final answer is chosen anew, and nothing that was free now costs. It says nothing for a known threshold and was not computed for average, reversed and equal weights. No novelty claimed.

**Forecasts.** By the letter 4 of 5; clearly right 3. "At most 10%" passed only because of the grid (1.154 in the continuous game). "The yardstick moves the first query" was missed at this size and is true at five values.
**My own stop condition** ("the question costs as much as the others: drop the idea of a short list") **is partly met:** the weighted sum costs more than several other changes. So the three questions I had proposed for HRLR's checking step (same means? known at the same time? do the kinds of not-knowing cost alike?) are **a guess to be tested, no result**, and the yardstick is missing from them.
**Nothing here** says anything about language models or about problems from different fields.
