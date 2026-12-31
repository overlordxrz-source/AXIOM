# How many best ways are there to represent a question? (31 December 2026)
**Status:** counted by the rules of the [registration](../../preregistrations/BESTVIEWS.md) (de83e450); the count W came after the result. [Reviewed](../../reviews/REVIEW_BESTVIEWS.md): registered count confirmed by a separate program; my headline "usually one" was too strong; old words struck through. Programs: [views](../../../experiments/BESTVIEWS/views.py), [control](../../../experiments/BESTVIEWS/control.py), [words](../../../experiments/BESTVIEWS/words.py); outputs in [results/BESTVIEWS](../../../results/BESTVIEWS/).
**Answers:** the part of VC's first half that [ONE_IDEA](ONE_IDEA.md) left open (representations), for one small kind of question and one sort of view. Not the second half, not HRLR.

**Setting, Lemma 1 (ideas are looks), Theorem 2 (with every view allowed only the number of yes worlds counts), Corollary 3, Remark 4:** with proofs in the registration. The price part of Theorem 2 is also proved [in Lean](../../../formal/VC/README.md). In short: f is a yes/no question about n yes/no things; a view is n independent xors of them; its price is the least average number of its xors one must ask. N = number of cheapest views, D = how many of them are different up to a symmetry of the question, floor = price if any xor may be asked at any moment.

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
After asking a, the questions "b" and "a xor b" split the worlds alike. So two views can hold the same way of asking in other words. Join two best views if one best way can be asked in both, up to symmetry, and let W be the number of groups left. **Joining goes by chains, so two views in one group need not share any best way.** (Forecast before this second count, not separately committed: W = 1 in .45, largest about 25. Both missed.)

||n = 4|n = 5|by lot, n = 5|
|---|---|---|---|
|**W = 1**|**12 of 12**|**146 of 188 (.78)**|.60|
|largest W|1|4||
|*without chains (review):* one best way fits all best views, up to symmetry||**109 of 188 (.58)**|.32|
|*(review)* only one best way at all, up to order and symmetry||28 of 188 (.15)|.03|

- ~~The question with D = 335 has at most 4 truly different best representations.~~ The question with D = 335 forms one group (W = 1), but only through chains of up to 4 steps; it has 405 different best ways (review).
- W = 1 is not automatic: among views at the second-lowest price it holds in 74 of 187 kinds. For small D it nearly is (60 of 60 kinds with D up to 3, 33 of 68 with D of 11 or more) (review).
- The smallest number of yes worlds with W = 2 is 8 (kind 491783).
- **Smallest question for which one fixed view is not enough:** ab xor cd (n = 4). 48 against 44 with free choice of xors. Where one view falls short at all, it costs at most 1/6 more (n = 5).

## Reading
1. ~~In this small world a question usually has **one** best representation, once rewordings are taken out. But it is not a law: 42 of 188 kinds have two to four that cannot be turned into each other in this way.~~ Joined by chains of rewordings, the best views form one group in 146 of 188 kinds (.60 by lot). Without chains, one best way fits all best views in only 109 of 188 (.32 by lot), and the best way itself is unique in 28 (.03 by lot). **So several truly different best representations are common, and more common in questions drawn by lot.**
2. Counting cheapest views without taking out rewordings is misleading: N goes into the thousands and D up to 335, ~~for what is mostly one idea~~ and much of that is rewording.
3. "Best representation" has no meaning by itself. With every renaming of the worlds allowed, ~~the answer itself is the best view and nothing about the question's structure is left~~ the least price depends only on the number of yes worlds, and all best views look alike (Theorem 2; the answer itself is one question of the best view only if half the worlds are yes); and if an xor costs as much as its parts, no view beats the plain things (Remark 4). The conjecture's first half needs a stated sort of view and a price list, as it did for ways to answer.
4. No evidence for or against the second half: the kinds are defined by us through affine maps, so "same structure, same best view" is built in (affine maps carry the set of views onto itself).

## Forecasts
D = 1, n = 5: .55, came .10, missed. By lot .35, came .004, missed. n = 4: .85, came .50, missed. Largest D 12, came 335, missed. Floor n = 5: .35, came .69, missed; n = 4: .75, came .92, too low. Best/average .85, came .80, near. Control right at the first run (80%): yes, 17 of 17. *I forecast the opposite on both rules.*

**Fault on the way:** the first run for five things stopped before any price ([log](../../../results/BESTVIEWS/views_5_crashed.log)): the sorting into kinds took f and not-f as different when half the worlds are yes. Mended; the kinds then number 32 and 382 without merging, as published. The results for four things did not change.

**Correction to the registration's Theorem 2 (review):** "D = 1" there needs "same idea" to allow every renaming of the worlds that keeps f, not only the affine maps of its Setting (counterexample otherwise: n = 3, one yes world, at least 5 ideas). The price part holds as it stands.
**Known before us:** by the reviewer's derivation the price in Theorem 2 is the least expected number of fair coin flips for a chance of m/2^n (Knuth and Yao 1976), times 2^n. Near: complexity measures under linear maps (Zhang and Shi, arXiv 1004.0436); many equivalent decision trees (McTavish and others, arXiv 2506.14143). Search extracts only; no count of best views was found.

*Supplied by us:* the sort of view (xors), equal prices, all worlds alike, the meaning of "same". *Not covered:* unequal prices, finding the best view, worst case, more than five things, views with exceptions.
