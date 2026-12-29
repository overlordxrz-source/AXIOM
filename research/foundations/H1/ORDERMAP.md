# The file plan that cannot cut the board

29 December 2026 · [registered checks](../../preregistrations/ORDERMAP.md) · [independent review](../../reviews/REVIEW_ORDERMAP.md), established in the stated model.

## What the library conflates

[INNER4 catalogue](../../../results/INNER4/merged.json), group R24, assigns a single rule to merging sorted files, cutting ordered pieces from a plank, pumping liquids and freight. The rule assumes binary merges charged by combined size, with free choice of the two groups. Preserve this cost in reverse, charging each cut the length of the piece being cut. A board must preserve the order of its pieces. Its reverse merges must be adjacent. Even granting the catalogue cost, the shared optimum does not follow.

For sizes **1, 5, 1**, files can merge the ones first. Cost 2+7=9. To cut a board, either first cut costs 7 and leaves a length 6 piece to cut. Cost 13. One or two leaves cannot distinguish these two models. If every cut instead costs one, every plan costs two for three pieces. The [source text](../../../results/INNER4/texts.json) discusses number of cuts and does not specify the length price. We are testing the catalogue's proposed transfer under an explicit convention, not claiming a physical price for sawing.

The [coverage check](../../../results/ORDERMAP/coverage.log) finds the plank as one endpoint on 11 of the 840 scored ASKSHELF jobs, five directly with the file example. Counts include repeats. This is a risk to the meaning of the labels. It does not show 11 solver errors. Keep historical labels and registered results intact. Report these as catalogue matches, never as verified equivalences. The other R24 items would also require explicit action and price checks.

## Three levels of transfer

Use positive weights w_i and a full binary tree. Every merge charges all leaves underneath it once, so the total is the sum of w_i times leaf depth d_i. For an unrestricted optimum, place two lightest leaves at a deepest sibling pair, exchanging leaves without increasing cost. Contract that pair to a leaf of their combined weight. The contracted problem has exactly the original cost less that combined weight. Induction proves the greedy rule with arbitrary tie choices.

1. Does this **tree** run? Exactly if the leaves below every node occupy an interval in the prescribed order, allowing child flips. Necessity follows from adjacency. Conversely the two child intervals partition their parent interval, so building each child recursively and merging them works.
2. Do these **named depths** run? This is weaker. With sizes (2,1,1,1) and ties by smallest original index, the unrestricted tree merges the first and fourth items after merging the middle two. That first/fourth group cannot be built. Yet the ordered balanced tree preserves every depth and costs 10.
3. Does this **total** survive? With (2,2,1) the same tie rule gives depths (2,1,2), impossible in order. The ordered depths (1,2,2) still cost 8. Positive costs do not force the same depths in every optimum.

## Certificate and repair

Give each named leaf a slot of width 2^(−d_i) packed left to right from zero. These widths sum to one by successive halving. Let B be the positions whose slot start is not a multiple of its width. A full ordered tree with these exact depths exists iff B is empty. Halving from the root gives the necessary alignment. Conversely, aligned slots are nodes of the binary subdivision of the unit interval. Their interiors are disjoint and they cover the interval, so their ancestors form a full binary tree. The test scans once, using integer units of the smallest width. This is a linear number of arithmetic operations, not a bound on bit operations.

If B is nonempty, **each bad position can be repaired with at most one extra level**, and no good position must get deeper. Keep aligned slots. Inside every bad slot choose the leftmost aligned cell of half its width that fits. Such a cell exists since rounding the start up to a half-width boundary moves it by less than half the width. The chosen cells are disjoint. Take the tree of their ancestors and contract all nodes with only one occupied child. This preserves order, only shortens paths, and yields a full tree.

**Stronger bound found after the first enumeration.** Let S be half the sum of widths at B. Let b(S) count ones in the finite binary expansion of S, with b(0)=0. When the source tree is optimal, the ordered optimum minus the unrestricted one lies between zero and

    sum_{i in B} w_i − b(S) min_i w_i.

The provisional depths cost the source price plus the first sum. Every unary node before contraction has one missing child. Those missing children partition the discarded area S into powers of two. There are at least b(S) of them, since adding equal powers until all are distinct only decreases the number of terms. Each unary contraction saves at least the minimum weight. This gives the bound including B empty. For (1,M,1) with M>1, the middle slot alone is bad, S=1/4, and the gap equals the bound M−1. For (2,2,1) the deterministic repair costs 9 despite the ordered optimum of 8. This is a guaranteed fallback and an upper bound, not a general optimal algorithm.

## Exhaustive small checks

[Initial program](../../../experiments/ordermap/check.py) · [initial log](../../../results/ORDERMAP/first.log) · [repair](../../../experiments/ordermap/repair.py) · [repair log](../../../results/ORDERMAP/repair.log). Every sequence of 3 through 7 weights from 1 through 4, total 21,824 under the stated tie rule. The first test compared unrestricted subset and ordered interval recursions, ordered depth profiles and a looser repair bound. The sharper formula came after those counts.

|What survives|Sequences|
|---|---:|
|Original tree up to child flips|1,030|
|Same depths but original tree illegal|3,510|
|Same optimum but selected depths impossible|5,441|
|Ordered optimum costs strictly more|11,843|

This artificial grid says nothing about prevalence in the literature. Verification should ask what the caller needs to transfer, then keep the exact condition, a failing witness and a fallback.

The original legality checks included one logically duplicate assertion. The reviewer independently simulated adjacent merging and confirmed the classifications.
