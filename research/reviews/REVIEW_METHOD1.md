# Review of METHOD1 (independent reviewer, 24 December 2026, 22:55 to 23:25)
**Result.** M1 stands and came out stronger than reported. M2 stays "not shown". Two things in [METHOD.md](../../results/DING2/METHOD.md) need changing:
1. **The two-step networks after middle practice do use bc.** The registered test missed it. In all six solved networks b and c matter after step 1 only through their product, but in a form that depends on a and d. "Readable but not used" is wrong for them.
2. **"Learning histories leave different methods" was not tested by the registered run**, because there the practice went on to the last update. I tested it: after a change of practice the old route stayed in 7 of 7 networks (in one of them it was unclear from the start). So the sentence can stay, resting on these few exploratory runs.

Programs and outputs are in `/private/tmp/claude-501/s/578582102183/scratchpad/review_method/` (temporary folder, copy if wanted). Below, *used* is the registered measure.

## 1. Registration and numbers
- *Checked:* registered 22:26:42, first output file created 22:26:48, raw files committed before scoring. Reader and programs unchanged since registration. 48 networks, 168 lines, error files empty.
- *Checked:* seed numbers 501 to 512 do occur in ORIGIN1, but with another program and task. In this family (depth, joins) they are unused.
- *Recomputed with my own reader:* all table entries, M1 8 of 9 against 0 of 7 (p = .0007), M2 7 against 6 of 12 (p = .50). Rules applied as written.
- *Replayed:* middle, two steps, seed 501: identical to the committed lines.
- *Small errors:* bc is readable at .68 to .97 in **six of six** two-step networks, not five of six. "7 of 8 networks learned (one at .85)" is 6 of 8 by the .95 rule.
- M2 hangs on the threshold: seeds 506 (.931) and 512 (.945) just miss. At .93 it would be 7 against 8. "Not shown" is right, "no price" would not be.

## 2. Is the "used" test sound?
**The swap proposed in my task cannot decide anything** (*proved*): two questions with the same a, d and bc have the same right answer, so swapping the whole state always gives 1.00 in a solved network. It did so for ab, bc and cd alike, also in the planted networks.

I used two other tests, both with the two remaining symbols held fixed, so that a form depending on them is caught:
- *averaged:* the state is replaced by the mean over all 60 pairs with the same product. The answer survives only if the single symbols are no longer needed.
- *move in context:* as registered, but with means taken at the same two other symbols.

|networks, after step 1|ab averaged / move|bc averaged / move|cd averaged / move|
|---|---|---|---|
|planted left to right|1.00 / 1.00|.01 / .00|.02 / .00|
|planted in pairs|1.00 / 1.00|.01 / .00|1.00 / 1.00|
|planted bc first (new, was missing)|.01 / .00|1.00 / 1.00|.01 / .00|
|left, 3 steps, all 7 solved|1.00 / 1.00|.01 to .02 / .00|.01 to .92 / .00 to .80|
|middle, 3 steps, seed 501|.02 / .00|1.00 / 1.00|.02 / .00|
|middle, 3 steps, seed 512 ("not identified")|.07 / .00|1.00 / 1.00|.00 / .00|
|middle, 2 steps, all 6 solved|.02 to .73 / .00 to .11|1.00 / .99 to 1.00|.01 to .29 / .00 to .04|

Averages over random pairs give .00 to .03. The planted bc-first network also passes the registered test (0, 1.00, 0).
- **1.00 for bc is not trivial**, and .00 for bc after left practice is not a blind spot: my tests find no bc there either.
- **The registered test has false negatives** when the product is stored in a form depending on the other symbols. "Not identified" must not be read as "not used".
- *Limit of the names:* cd is often half formed at step 1 in "ab first" networks. "ab first" against "ab and cd together" is a matter of degree; "bc or not bc" is not.

## 3. Partly a tautology?
- That bc is *present* after middle practice is expected. That the long question *runs through it* is not implied.
- *Three steps, same inner product:* in middle networks 501 and 603, means measured on short questions move long answers (1.00), and the reverse (1.00); the two sets of means agree (cosine 1.00). The same holds for ab in left 501 and 601.
- *Two steps, partly separate forms:* short means move long answers only at .09 to .26, cosine .52 to .85 (3 networks). A network with fully separate parts would show about 0 here.
- When practice stops, the short bc question is forgotten (right .01 to .03) but the long one still uses bc.
- *Selection of solved networks:* no sign that it makes the effect. With all 12 against 12, 8 against 0, p = .0007. In most unsolved networks the practised pair is used about as often as the answer is right (middle 507: .34 of .33; left 505: .28 of .32); left 507 and 512 are exceptions. None leans to the other pair.

## 4. The strongest rival: only the practised route can be learned
New seeds from 601, plus two registered seeds retrained; 15,000 further updates with other practice; three steps; only solved starts.

|change|networks|new short question|long question|route afterwards|
|---|---|---|---|---|
|middle, then left|501, 601, 603|ab 1.00|1.00|bc still first in 501, 603 (1.00); 601 unclear before and after (.25, .24); ab .00 in all|
|left, then middle|501, 601, 604, 605|bc 1.00|1.00|ab still first in all (1.00); bc .00|
|practice stopped|middle 501, 601, 603; left 501, 601|-|1.00|unchanged|

- **The first method stays**, although the other part is then available and the old short question is mostly forgotten. Long accuracy dipped only to .93 to .99 on the way at the points I looked at, so this is not relearning. One middle network that went on without practice dipped to .86.
- *Caution:* a solved network has almost no error left that would push it to change. This shows persistence, not that a switch is impossible.
- *Both pairs practised from the start (seeds 611 to 614, all solved):* two join ab and cd, one bc, one unclear (bc .19). With both parts at hand either route can be learned, and the start decides.
- The strict rival is wrong in one respect: left networks with two steps build cd, which was never practised. A weaker form remains open and likely: **the practised pair is the foothold from which the long question becomes learnable.** "Chooses" should be read in that sense.
- Middle practice does not always give a clean bc-first network: of my four, 601 is unclear and 604, 605 did not solve the task.

## 5. Two-step networks after middle practice
Answered in part, see section 2: bc is joined in step 1, mixed with a and d. This fits "bc first, then a*(bc)*d". *Open:* whether step 1 also attaches part of a or d (ab averaged .73 in seed 502 hints at it).

## 6. "What it means"
- *No symmetry forces the result:* **right**, and provable. The answer depends on a pair through one 60-valued product only for ab, bc, cd; for ac, bd, ad this fails because A5 has no centre. A symmetry of the places must keep the chain a-b-c-d, so it is the identity or the reversal, and both leave bc in the middle. This shows the methods are not renamings of each other, not that the result was surprising.
- *"ab with cd was equally possible":* say "possible". Equal ease was not measured.
- *"The short questions are what makes the long one learnable":* too strong for 0 of 4 at 15,000 updates. Say "without them none of four learned in that time".
- *"At equal accuracy":* right for the solved networks. *Not shown* about transfer and cost is properly stated.

**Not checked:** the seven other solved middle three-step networks with my second tests; other groups or sizes; longer or stronger pressure to change the route; the cited paper.
