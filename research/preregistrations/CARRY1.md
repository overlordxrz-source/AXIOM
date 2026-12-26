# CARRY1: which ingredient of a problem decides which method is best? (26 December 2026, evening)
*Written before the run. A small exact table, seconds of computing, exploratory: it decides nothing about VC in general. Not reviewed.*

**Why.** The owner's second priority: two problems can share their structure and still need different best methods; what else must agree? Start: [F010](../papers/F010/README.md) and Astra's pair (threshold insertion against reconstruction, four prices, two queries: same best first query, incompatible second ones; [reviewed](../reviews/REVIEW_PROP1_TWOBATCH.md)).
**The three questions the owner wants answered before a run.**
1. *Which fundamental question?* VC, second half: does shared structure decide which ways are best, and how far?
2. *Which competing explanation can it remove?* "The best method is fixed by the structure (sorted values, shrinking weights) whatever is asked, and with whatever means." If one ingredient alone, structure untouched, moves the best first query, that is out *for this family*.
3. *Which decision follows?* If some ingredients (means, yardstick) break the method and others (the question asked) hardly do, HRLR's checking step has to compare those first. If all of them matter about equally, no short list is justified and a found relative can only be tried out.

**Set-up.** Sorted lists of n values in [0,1] from a finite grid, weights 1/4, 1/8, … ; K values may be read one after the other. Exact solution by working backwards. One ingredient at a time is changed:
objective (insertion, reconstruction, weighted sum) · slot drawn at random · budget K+1 · weights shrinking by 1/3, equal, reversed · yardstick (average over all lists instead of the worst) · threshold known *before* reading.
For each change: the set of best first queries; **opening loss** = best result after the old first query, continued perfectly, over the true best; **copying loss** = result of an old best method used unchanged, over the true best (least and greatest over all old best methods). 1 = nothing lost.
**Controls.** Loss times 3: everything must stay (1.000). n−1 of n values read: insertion, reconstruction and sum have the same losses, so copying must cost nothing. Reversed weights must move the first query.

**Forecasts** (logged #382 to #386): the objective leaves the best first queries unchanged, both times (.7) · a budget one larger makes the two sets of best first queries *disjoint* (.9; proved for the continuous game) · average instead of worst case changes the set (.55) · copying insertion's method to reconstruction costs at most 10% in the best case (.8) · the greatest opening loss comes from budget, weights or yardstick, not from the objective (.8).
**What would make me drop the idea of a short list:** the objective costs as much as the others.

---
**Result:** [reading](../../results/CARRY1/READING.md), corrected after a [review](../reviews/REVIEW_CARRY1.md): the first conclusion ("only the budget moves the best first query") held for one size only and is withdrawn. Stop condition partly met.
