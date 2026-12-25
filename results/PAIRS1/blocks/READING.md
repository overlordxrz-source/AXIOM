# Where do the 19 building blocks come from? (25 December 2026)
*Asked by Astra, passed on by the owner: does the concentration come from the supplied language, from the mix of problems, or from real reusable structure? **Exploratory:** existing pooled table only, no loop got a new label, no rule, seen after the result. *Reviewed the same day (final text of the [review](../../../research/reviews/REVIEW_VC_HRLR_TEXTS_AND_BLOCKS.md), part 3): the counted numbers reproduce, two of my explanations do not hold. Corrected below; what is withdrawn stays visible. My first correction, 16:24, was made from an unfinished draft of the review and took over three statements that the reviewer has since withdrawn; they are struck through below.* Programs: [blocks19.py](../../../experiments/pairs/blocks19.py) (self-test passed), [blocks19b.py](../../../experiments/pairs/blocks19b.py); outputs [1](blocks19.txt), [2](blocks19b.txt). Forecasts #251 to #254 logged before.*

~~**Answer: mostly from the language and from a choice of mine; not from one frequent kind of loop; and inside this language the reuse is real. Whether it holds outside cannot be decided with this table.**~~

**Answer, corrected: largely because the simplest formulas serve most loops.** The 19 *shortest* companions, taken without looking at a single loop, already serve 84.0% ([own check](../crosscheck/shortest19.txt)); all 15 one-word groups with 4 random longer ones serve 78.9%; the best 19 serve 96.9%. Blocks learned on some loops carry over to loops of quite another make: 92.9% of the held-out loops, against 83.3% and 78.5% for the two blind choices *on the same loops*. That lead of about 10 to 14 points is the reuse beyond simplicity. Whether "simple things serve most problems" comes from our language or from nature is open: there is only one language here.

**What the review overturned:**
|I had said|found|
|---|---|
|my definition ("extra" even if it is the loop's own value) did much of the concentration|it explains why loops *need two*, not why few blocks serve many. That it explains the concentration is **not shown**: with the own value free, the concentration stays strong (5 blocks 86%, chance level 19; as counted 74%, chance level 4). ~~The concentration rises~~ *(withdrawn: it must rise when one block is enough)*|
|the last item is common because 84% of the formulas read it|refuted: formulas that do not read it can use it nearly as often (79.7 against 85.0%)|
|"real reuse", 93.4% against 15.5% for random blocks|the yardstick was too weak; the fair one is the blind choice, see above. ~~81.5% (shuffled table)~~ *(withdrawn: circular)*|
|the shuffled table keeps popularity, 87.1%|it did not. With popularity and shape kept exactly: 82.0%. The real table is 15 points above, not 10|
|not the mix of problems|only shown: no single kind dominates. Not tested: the mix that comes from listing all short formulas|
|(left out)|all shares are among the 1,708 loops that my 147 allowed companions could rescue; 2,939 more had none. Forecast #254 (shuffled at 90% or more, .6) failed|

*The table below is the first version; what fell is struck through.*

|question|number|says|
|---|---|---|
|Does a valid pair contain the loop's *own* second running value?|1,464 of 1,708 = 85.7% (in every valid pair: 25.1%)|~~**My definition did much of it.**~~ PAIRS1 calls a value "extra" even if the loop already carries it. The textbook loops of [ARRANGE1](../../ARRANGE/READING.md) were counted the other way. With the own value for free, these 1,464 loops need **one** more, not two; 5 values then serve 86%, 19 serve all|
|Is "the last item" only the loop's own value?|no: 82.1% where the own value is something else (I had said 35% for "at least half")|~~84% of the formulas read the last item, and~~ every formula may read only three things: its own earlier value, the second value, the last item. For 41.6% a pair made only of the own value and the last item is enough|
|Does the choice of words matter?|19 blocks chosen on loops *without* a word serve those *with* it: els 100%, mul 96%, eq 89%, max 84%, min 73%, **add 63%**|the list of blocks is partly a list of our words|
|Is one frequent kind of loop to blame?|no: every kind of own value counted once, still 93.5% served; the most frequent kind holds 15.5%|~~not the mix of problems~~ no single kind dominates|
|Do blocks chosen on some loops serve others?|chosen on half of the 23 kinds of own value they serve 93.4% of the other half (81 to 98); 19 random ones 15.5%|~~**real reuse inside this language**~~ reuse, most of it had by taking the simplest formulas|
|Is it more than "some values are popular"?|a shuffled table ~~with the same popularity~~: 87.1%; the real one 96.9%; every value alike: 30.5%|~~mostly popularity, a little more~~|
|Outside sample: the 7 textbook loops that needed a value|6 of the 7 needed values are among the 19 (sum, length, smallest, first item, number of zeros); the seventh (smallest running sum) is shut out by my rule for companions|a hint only: 7 loops, chosen for being solvable, written by me in the same six words|

**What this means for using the field.**
- For the wipe test: a second reason against it (from the same table). "Needs two extra values" is for 86% of the loops "needs its own value and one more", which is close to the single-value field that failed before.
- As a benchmark for structural reuse: **only as a test bench for instruments.** Its strength is an exact answer key: for every loop we know all values that work, whatever the formula looks like. So a method that claims to place problems by build can be checked here first. Its weakness: one field, made by us. A success here is no evidence for HRLR or the Vagalinski Conjecture. Here I disagree with Astra's wording "benchmark for structural reuse".
- To separate language from nature, the same count would have to be made on loops written by other people for other purposes. That is a new count and needs the owner's yes. Not proposed now.
