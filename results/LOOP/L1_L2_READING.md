# L1 and L2, reading (22 December 2026; exploratory counts; [reviewed](../../research/reviews/REVIEW_LOOP_DESIGN.md) on 23 December, part C: established, with the two corrections marked)
## L1: a world of finite tables with two operations ([output](l1.txt), [code](../../experiments/loop/l1_room.py))
Task: find laws that allow a fast program. 16 development domains, 8 families (7 have such a licence). Bill relative to the best possible order, families weighted equally:

|order of testing laws|bill|
|---|---|
|by size, no experience|113|
|by frequency over **all** 16,265 candidate laws|**73**|
|by frequency over the six licence laws only (the learner is *told* which laws matter)|1.44|
|links, same six laws|1.44|
|perfect|1|

**Conclusion, narrow:** once a learner knows *which laws matter*, links add nothing to frequencies, and 31% of the bill is left, under my bar of 40%. The large gap, a factor of about 50, lies in learning which laws matter. Frequency of being *true* does not reveal it. Counting *use* does, after a single solved domain (1.41 times the perfect bill, measured in the review), if the learner is given that operations and arguments may be swapped. That first domain costs the full blind price. So there is little to learn there over time, and the world is not used. *My written stop rule did not say which frequency arm it meant: the told arm meets it (31%), plain frequencies do not (98.6%).* The sealed fields were not opened.
**Forecasts:** size over 3 times dearer (.8) hit. Frequencies close over 80% of the gap (.8): **missed** for plain frequencies, true only for the arm that is told the laws; my forecast did not say which. Room for links under 40% (.8) hit, for the told arm. Confirming the true laws over half of the perfect bill (.9) hit, trivially.

## L2: how early are kinds of reduction met? ([output](l2.txt), [code](../../experiments/loop/l2_reductions.py))
|kind|applies to|saves where it applies|met after (median / 95%)|
|---|---|---|---|
|one variable enters as a power|74%|8.6 bits|1 / 3|
|joint rescaling|42%|12.2|2 / 6|
|sum or difference|8%|15.5|8 / 31|

**Forecasts:** powers in over 70% (.85) hit. Joint rescalings save most per use (.5) **missed**: sums and differences do. All three met within five formulas in over 90% of orders (.6) **missed**: 36%.
**Conclusion:** two kinds are met almost at once, the third late. That a learner can *use* a kind after meeting it, and that the gain then stops, was not measured. Bits are description length, not tries, and the price of the tests is not included. All three kinds together save 14.5 bits averaged over all 120 formulas; gate A's 16.4 is over the 80 that need a search.
