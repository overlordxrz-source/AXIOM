# Where do the 19 building blocks come from? (25 December 2026)
*Asked by Astra, passed on by the owner: does the concentration come from the supplied language, from the mix of problems, or from real reusable structure? **Exploratory:** existing pooled table only, no loop got a new label, no rule, seen after the result. Not reviewed yet. Programs: [blocks19.py](../../../experiments/pairs/blocks19.py) (self-test passed), [blocks19b.py](../../../experiments/pairs/blocks19b.py); outputs [1](blocks19.txt), [2](blocks19b.txt). Forecasts #251 to #254 logged before.*

**Answer: mostly from the language and from a choice of mine; not from one frequent kind of loop; and inside this language the reuse is real. Whether it holds outside cannot be decided with this table.**

|question|number|says|
|---|---|---|
|Does a valid pair contain the loop's *own* second running value?|1,464 of 1,708 = 85.7% (in every valid pair: 25.1%)|**My definition did much of it.** PAIRS1 calls a value "extra" even if the loop already carries it. The textbook loops of [ARRANGE1](../../ARRANGE/READING.md) were counted the other way. With the own value for free, these 1,464 loops need **one** more, not two; 5 values then serve 86%, 19 serve all|
|Is "the last item" only the loop's own value?|no: 82.1% where the own value is something else (I had said 35% for "at least half")|84% of the formulas read the last item, and every formula may read only three things: its own earlier value, the second value, the last item. For 41.6% a pair made only of the own value and the last item is enough|
|Does the choice of words matter?|19 blocks chosen on loops *without* a word serve those *with* it: els 100%, mul 96%, eq 89%, max 84%, min 73%, **add 63%**|the list of blocks is partly a list of our words|
|Is one frequent kind of loop to blame?|no: every kind of own value counted once, still 93.5% served; the most frequent kind holds 15.5%|not the mix of problems|
|Do blocks chosen on some loops serve others?|chosen on half of the 23 kinds of own value they serve 93.4% of the other half (81 to 98); 19 random ones 15.5%|**real reuse inside this language**|
|Is it more than "some values are popular"?|a shuffled table with the same popularity: 87.1%; the real one 96.9%; every value alike: 30.5%|mostly popularity, a little more|
|Outside sample: the 7 textbook loops that needed a value|6 of the 7 needed values are among the 19 (sum, length, smallest, first item, number of zeros); the seventh (smallest running sum) is shut out by my rule for companions|a hint only: 7 loops, chosen for being solvable, written by me in the same six words|

**What this means for using the field.**
- For the wipe test: a second, independent reason against it. "Needs two extra values" is for 86% of the loops "needs its own value and one more", which is close to the single-value field that failed before.
- As a benchmark for structural reuse: **only as a test bench for instruments.** Its strength is an exact answer key: for every loop we know all values that work, whatever the formula looks like. So a method that claims to place problems by build can be checked here first. Its weakness: one field, made by us. A success here is no evidence for HRLR or the Vagalinski Conjecture. Here I disagree with Astra's wording "benchmark for structural reuse".
- To separate language from nature, the same count would have to be made on loops written by other people for other purposes. That is a new count and needs the owner's yes. Not proposed now.
