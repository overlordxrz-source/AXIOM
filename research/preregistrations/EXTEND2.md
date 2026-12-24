# EXTEND2: what does a self-made word add to search from both ends: order or price? (registered before the run, 24 December 2026)
*[Design](../designs/HELPER_OR_ORDER.md), program [decomp.cpp](../../experiments/extend/decomp.cpp), reader [decomp_read.py](../../experiments/extend/decomp_read.py), practice on fields 970000 to 970059 ([outputs](../../results/EXTEND/helper_or_order/practice/)). The made world of EXTEND1, not enlarged. The verdict of EXTEND1 stays as it is.*

**Run:** 200 unused fields (3000 to 3199), hidden helper of 11 words, B = 300,000, 80 test functions, 12 answers before the backward search. Chosen after practice because the score is not at its ceiling there (about 75 of 80). **One size, one setting; everything else is reported without a verdict** (the same fields at B = 100,000 and 1,000,000; fields without any hidden helper, 3000 to 3059).
**Arms:** plain, order, rich, helper, cached (same candidates in the same order at old prices), uncached, part, foreign.

**Questions and rules**
1. *Does the word help on top of the better search?* Yes, if *helper* leads **each** of plain, order and rich with a 95% interval above 0.
2. *Through what?* Price part = helper − cached. Order part = cached − order. "Mainly order" if the price part is below a quarter of the total (helper − order) and the interval of the order part lies above 0. "Mainly price" the other way round. Otherwise "undecided".
3. *Is it as large as the margin of EXTEND1* (0.5 of 20 = 2 of 80) against the best of the three rivals? Reported as yes or no.
4. *Does it come from experience in this field?* helper − foreign, interval above 0.

**What no outcome can show:** an effect beyond order and price together (excluded by construction, because the helper can be written in the old words); anything about natural problems, HRLR or the Vagalinski Conjecture. *rich* is the strongest order learner without a word that I built, not the strongest possible: a learner that raises the probability of whole patterns with open places would be the helper under another name.
**Forecasts** (ledger): 1 yes .75. 2 "mainly order" .85. 3 yes .10. 4 yes .97. Without a hidden helper *helper* is below *plain*: .80.
