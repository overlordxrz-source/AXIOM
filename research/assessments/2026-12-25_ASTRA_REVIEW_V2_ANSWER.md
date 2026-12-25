# Answer to Astra's review of v2 (25 December 2026)
*Astra's [review](../external/astra_2026-12-25_v2/Review.md), unchanged. Checked twice with separate code: by me ([neutral task](../../results/ASTRA_25DEC2/neutral.txt), [exact losses](../../results/ASTRA_25DEC2/exact_check.txt)) and by a fresh agent ([check](../reviews/CHECK_ASTRA_25DEC_V2.md)). **Nothing was trained.** No registered text, score file or rule was changed.*

|Astra's point|verdict|what changed here|
|---|---|---|
|1. The neutral task dac: arm bc is ahead there too (2.41 times)|**right, every number**|[ROUTE1 reading](../../results/DING2/ROUTE.md) says now: the special gain of arm bc on its own task is **not shown** (1.14 times against dac, p .30)|
|1. "The larger departure is the shift toward ab on dab"|**depends on where the clock stops**|at .95 right 3.69 against 1.14; at half right, in the same runs, 2.34 for bc and 2.40 for ab. So dac is no stable zero point|
|1. Label 1.9067 should be 1.9203|**right**|noted beside; the score file stays as printed|
|2. A missing letter explains all three tasks|**right that the three tasks cannot decide; empty as an explanation**|three free numbers fit any three results. The one-number version "holds the letter c" is the best simple idea at .95 right and not at half right. Cause: **open**|
|2. Four-letter words abdc, cdba against adbc, cbda|**good, with a gap**|the first set holds two practised neighbours (ab, cd), the second one (bc). Same three letters in another order is cleaner and smaller. *Not run: it trains networks and needs the owner's yes*|
|3. Exact criterion for winner maps, sharper premises|**right, proved again**|premises added to [SAME_MAP](../designs/SAME_MAP.md), section 4|
|4. The 100-times example|**right, computed three times**|all 980 pairs were counted again exactly. With three winners .5 to 6.8% of unrelated pairs passed on the grid, 0 to 1.6% pass at every price. Grids are not used any more|
|5. One shared helper can satisfy the count's rule|**right**|see below, "The count"|
|5. 1 divided by the mean chance|**right, a lower bound only**|"no amount of experience can save much more" is withdrawn in [WIPE](../designs/WIPE.md), section 7|
|B. 36.28% on the Mac, seven finds unchanged|**right**|nothing|
|Correction on unseen triples|**right**|nothing; agrees with our table|

**Where I was wrong while checking Astra.**
- I said the 100-times example loses nothing inside the range of the 231 prices. I had tested a smaller range. In the true range it loses up to 11.5%.
- I said the idea "holds the letter c" failed on the four pilot pairs. Four pairs cannot decide that: two of them point one way, two the other.

**Where Astra's picture needs a correction.** The 100-times example looks like a curiosity of extreme prices. It is worse than that. A second pair, built by our checker, agrees at all 231 prices, and the borrowed method costs 8.7 million times the cheapest *inside* the price range. For ordinary random tables the damage is small (2 to 3% in the median, at most 29%).

## The count (PAIRS1): no pass, no learner, ~~the owner decides~~ the field is closed (25 December, 17:13)
*[Registered](../preregistrations/PAIRS1.md) 12:31:53, run once from 12:32 to 12:34, then recounted by a fresh agent with a separate program and separate test lists ([review](../reviews/REVIEW_PAIRS1.md)). With the same lists the two programs agree on all 7,595 loops; the reviewer's own lists struck 110 items in 11 loops, each with a counterexample. The table below is after that and is the verdict.*

|condition|asked|result|
|---|---|---|
|A: rescued loops of which no two share a working pair|at least 20|54, met|
|C: a random pair works|below 1%|.10%, met|
|D: rescued loops|at least 200 and 10%|1,708 of 5,894 = 29.0%, met|
|N1: left when the best 19 *pairs* are stored|at least 100|138, met|
|**N2: left when the best 19 *single values* are stored** (near copies count as one)|at least 100|**52, not met**|

**Astra's point 5 decided it.** A, C and D, the conditions the owner was told first, are all met. N2 was added before the count because of Astra's warning that one shared helper can satisfy A. Without it the field would have passed, and a "learner" could have scored well by keeping a list of 19 values.
**Where the 19 come from** ([reading](../../results/PAIRS1/blocks/READING.md)): largely from simplicity. The 19 *shortest* values, picked without looking at any loop, already serve 84% of the loops; the best 19 serve 97%. Reuse beyond that exists: blocks learned on other loops serve 93% of held-out ones, 10 to 14 points more than two blind choices. No single kind of loop is to blame. A definition of mine explains why these loops "need two" values (for 86% one of the two can be the loop's own second value), but not why few values serve many. Whether "simple things serve most problems" is our language or nature cannot be decided with one language. *(First version corrected after [review](../reviews/REVIEW_VC_HRLR_TEXTS_AND_BLOCKS.md).)*
**Not shown:** that loops or helper values are useless; anything about better discovery, HRLR or the Vagalinski Conjecture. "Works" means that no counterexample was found, it is no proof. No learner was run, and WIPE1 stays closed.
