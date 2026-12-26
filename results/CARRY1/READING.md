# CARRY1: what must agree before a best method can be carried over? (26 December 2026, 20:16)
*Exploratory, small, exact on finite grids. Not reviewed. [Written before](../../research/preregistrations/CARRY1.md) · [program](../../experiments/vc/carry.py) · [table](table.txt) · other sizes, looked at afterwards: [program](../../experiments/vc/carry_more.py), `more_*.txt`.*

Four sorted values, two may be read. The old task: insert a threshold with the least worst loss. One ingredient is changed, the old best method is carried over. 1.00 = nothing lost.

|changed|best first query|old first query, then perfect|whole old method unchanged (best to worst of the old best ones)|
|---|---|---|---|
|nothing but the scale (control)|2|1.00|1.00|
|what is asked: reconstruct all values|2|1.00|1.10 to 1.15|
|what is asked: the weighted sum|2|1.00|1.06 to 1.41|
|slot drawn at random|2|1.00|1.07 to 1.10|
|weights shrink faster (1/3)|2|1.00|2.04 to 2.14|
|yardstick: average instead of worst case|2|1.00|1.04 to 1.13|
|threshold known before reading (nine thresholds)|2|1.00|1.0 to 3.0, once 8.0|
|**one more query**|**1 or 3**|1.06|–|
|**one query fewer**|**1**|1.57|–|
|weights reversed (control: must break)|3|2.22|4.44|

**What it says, for this family only.**
1. **The first step is shared, the way on is not.** Neither the question asked, nor the yardstick, nor when the threshold is known moves the best first query. All of them spoil the later steps. For part of these changes the first half is a theorem (F010: the first query depends on the number of queries alone, for weights that at least halve); sum, average and known threshold are new here and only computed.
2. **The one thing that moves the first query is the budget,** and then the best first queries have nothing in common with the old ones. So "same structure" does not fix the best start; the means do. That sounds dramatic and costs little: 6% for one more query.
3. **Astra's pair is a real but narrow case.** Insertion and reconstruction must part ways after the first answer only if that answer lies between 1/5 and 3/13, about 3% of the range. The loss from copying is 15/13, 15% at most in the continuous game for the best copy; one compromise method for both loses 65/63, 3%. "Structure stops being enough" is right as a yes-or-no statement; as a price it is small here.
4. **When what is known, and how fast weights fall, cost far more** (2 to 8 times) than changing the question.
5. **A simple upper bound, proved in two lines.** Compare, for every way of ending up not knowing something, its price in the new task with its price in the old one. Let *spread* = largest ratio / smallest ratio. In worst-case problems with the same moves and budget, any old best method loses at most the factor *spread*: new loss ≤ M·(old best) ≤ (M/m)·(new best). It held in every case computed (1.15 ≤ 1.20; 1.41 ≤ 2.00; 2.14 ≤ 3.38) and says nothing if something that was free before now costs, or the reverse. Our earlier additive bound ([22 December](../../research/assessments/2026-12-22_TRANSFER_CORRECTION.md)) is its sister. No novelty claimed.

**Forecasts:** 4 of 5 came true. Missed: I expected the yardstick to move the first query (.55). The one on "at most 10%" came true by the letter only: 1.100 on this grid, 1.154 in the continuous game.
**What it does not say.** One family of toy problems whose sorted order and weights do most of the work. Five values gave the same picture where it could be computed (three queries: also 1/3 weights add a first query; four of five read: weights do move the first query, 1.25 to 1.33). Nothing about language models, nothing about problems from different fields.
**For HRLR.** A found relative needs three cheap questions before its method is trusted: *same means? known at the same time? do the kinds of not-knowing cost about the same relative to each other?* Whether such questions, asked without solving the new problem, really forecast the loss is the next test; in [F028](../../research/reviews/REVIEW_F028.md) certifying a carried method cost as much as solving.
