# EXTEND2: what a self-made word adds to search from both ends (24 December 2026)
*[Registered before](../../../research/preregistrations/EXTEND2.md) · [reader output](run_read.txt) · raw files `run/`. **Not yet independently reviewed.** The made world of EXTEND1; its verdict is unchanged.*

**200 unused fields, 80 test functions each, 300,000 calculations for everyone, all arms with the same search from both ends and nothing left over:**
|arm|solved of 80|helper minus this, 95%|
|---|---|---|
|plain|75.09|+1.20 [0.79, 1.60]|
|learned order of the old words|75.09|+1.20 [0.84, 1.55]|
|richer order: which word follows which, which numbers recur|75.67|+0.61 [0.29, 0.93]|
|parts only|75.56|–|
|**self-made helper**|**76.28**|–|
|*same candidates, same order, paid in old words, each step once*|76.17|+0.11 [0.04, 0.18]|
|*the same without a cache*|75.98|–|
|helper from a foreign field|74.58|+1.71 [1.33, 2.09]|

1. **Does the word still help on top of the better search? Yes** (rule met against all three rivals). It leaves 3.72 instead of 4.33 to 4.91 functions unsolved, 14 to 24% fewer.
2. **Through what? Mainly order** (registered rule met). How much depends on what the expanded arm may do and on the rival:
   - against the learned order of old words, expanded arm *with* a cache: price 0.11 of 1.20, so 91% is trying the right things earlier;
   - the same *without* a cache: price 0.30 of 1.20, so 75%;
   - against the strongest rival, the richer order, with a cache: price 0.11 of 0.61, so 82%.
   
   ~~"Caching hardly matters."~~ *Withdrawn the same day, before review: the cache is worth 0.19 [0.09, 0.29], more than the price part that is left once it is there. Naming a pattern and remembering its results are two ways to get the same saving.*
3. **Size:** 0.6 of 80 over the best rival, far below the margin of EXTEND1 (2 of 80). The 46% fewer failures of the earlier comparison do not hold up: there 19% of the calculation was left unused, and only the helper's side had also learned an order.
4. **From experience in this field? Yes.**

**Other settings, no verdict:** at 100,000 calculations no lead over the richer order (+0.01 [−0.38, 0.41]); at 1,000,000 +0.79 [0.34, 1.24]. Without a hidden helper every arm solves 80 of 80.
**Six or twelve answers** before the backward search: identical numbers of solved functions on 60 practice fields, 0.3 wrong proposals per field more.

## What this means
**Settled on paper first:** a word that can be written in the old words cannot add anything beyond order and price. So "an advantage of its own after controlling for both" is zero by construction, and no experiment can find one. What an experiment can find is the split, and it is order.
**Why the two help each other.** Work until success = (place of the solution in the order) ÷ (candidates ruled out per calculation). A self-made word moves the solution forward: it changes the *first* factor. Search from both ends changes the *second*: one backward step compares a whole list of candidates at once by a single look-up. Different factors multiply, so neither makes the other useless. That is an account that fits these numbers, not a law shown by them.
**Limits:** one made world; helpers of 11 words; *rich* is the strongest order learner without a word that I built, not the strongest possible. An order learner that raises whole patterns with open places *is* the helper under another name. Where a helper is applied inside itself many times, price could count for more.
**Forecasts:** 3 of 5 events came true (stated .75, .85, .10, .97, .80): the two that did not were "at least 2 of 80" (.10) and "helper below plain without a hidden helper" (.80, a tie at the ceiling).
