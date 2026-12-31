# How many best ways are there to represent a question? (31 December 2026)
**Status:** counted by the rules of the [registration](../../preregistrations/BESTVIEWS.md) (de83e450); the count W came after the result. Not yet reviewed. Programs: [views](../../../experiments/BESTVIEWS/views.py), [control](../../../experiments/BESTVIEWS/control.py), [words](../../../experiments/BESTVIEWS/words.py); outputs in [results/BESTVIEWS](../../../results/BESTVIEWS/).
**Answers:** the part of VC's first half that [ONE_IDEA](ONE_IDEA.md) left open (representations), for one small kind of question and one sort of view. Not the second half, not HRLR.

**Setting, Lemma 1 (ideas are looks), Theorem 2 (with every view allowed only the number of yes worlds counts), Corollary 3, Remark 4:** with proofs in the registration. In short: f is a yes/no question about n yes/no things; a view is n independent xors of them; its price is the least average number of its xors one must ask. N = number of cheapest views, D = how many of them are different up to a symmetry of the question, floor = price if any xor may be asked at any moment.

## Result by the rules (n = 5, the 188 kinds of question that need all five things in every view)
|rule|outcome|forecast|
|---|---|---|
|"mostly one best representation": D = 1 in more than half|**fails: 19 of 188 (.10)**|.55|
|"one view is enough": best view reaches the floor in more than half|**holds: 130 of 188 (.69)**|.35|

||n = 4, all 12 kinds|n = 5, all 188 kinds|n = 5, 4,000 questions by lot|
|---|---|---|---|
|D = 1|6|19|.004|
|largest D|3|335||
|floor reached|11|130|.614|
|N, of 840 and 83,328 views|24 to 840|48 to 83,328||
|best against average view, middle|.83|.80|.82 (mean)|

## After the result: most of the variety is words
After asking a, the questions "b" and "a xor b" split the worlds alike. So two views can hold the same way of asking in other words. Join two best views if one best way can be asked in both, up to symmetry, and let W be the number of groups left. (Forecast before this second count: W = 1 in .45, largest about 25. Both missed.)

||n = 4|n = 5|by lot, n = 5|
|---|---|---|---|
|**W = 1**|**12 of 12**|**146 of 188 (.78)**|.60|
|largest W|1|4||

- The question with D = 335 has at most 4 truly different best representations.
- The smallest number of yes worlds with W = 2 is 8 (kind 491783).
- **Smallest question for which one fixed view is not enough:** ab xor cd (n = 4). 48 against 44 with free choice of xors. Where one view falls short at all, it costs at most 1/6 more (n = 5).

## Reading
1. In this small world a question usually has **one** best representation, once rewordings are taken out. But it is not a law: 42 of 188 kinds have two to four that cannot be turned into each other in this way.
2. Counting cheapest views without taking out rewordings is misleading: N goes into the thousands and D up to 335, for what is mostly one idea.
3. "Best representation" has no meaning by itself. With every renaming of the worlds allowed, the answer itself is the best view and nothing about the question's structure is left (Theorem 2); and if an xor costs as much as its parts, no view beats the plain things (Remark 4). The conjecture's first half needs a stated sort of view and a price list, as it did for ways to answer.
4. No evidence for or against the second half: the kinds are defined by us through affine maps, so "same structure, same best view" is built in (Lemma 1).

## Forecasts
D = 1, n = 5: .55, came .10, missed. By lot .35, came .004, missed. n = 4: .85, came .50, missed. Largest D 12, came 335, missed. Floor n = 5: .35, came .69, missed; n = 4: .75, came .92. Best/average .85, came .80. Control right at the first run (80%): yes, 17 of 17. *I forecast the opposite on both rules.*

**Fault on the way:** the first run for five things stopped before any price ([log](../../../results/BESTVIEWS/views_5_crashed.log)): the sorting into kinds took f and not-f as different when half the worlds are yes. Mended; the kinds then number 32 and 382 without merging, as published. The results for four things did not change.

*Supplied by us:* the sort of view (xors), equal prices, all worlds alike, the meaning of "same". *Not covered:* unequal prices, finding the best view, worst case, more than five things, views with exceptions.
