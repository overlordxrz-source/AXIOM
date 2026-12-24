# What does a self-made word add to search from both ends? (design, 24 December 2026)
*Exploratory first, on practice fields. Question by the owner and Astra: does the abstraction give a computational advantage of its own once candidate order and caching are controlled?*

**Settled on paper.** Whether a function is solved depends only on *which* functions are listed, in *which order*, at *what price each*. A helper that can be written in the old words adds no new function. So it can act through **order** and **price per candidate**, nothing else. If both are held equal, nothing is left, *by construction*. A test that "finds" zero there has found nothing. The open questions are how the gain divides, and whether a learner can get the same order without forming a word.

**All arms:** the same search from both ends, the same total B, lists up to 4/5 of B, the rest a common pool for the backward steps on functions still unsolved (nothing is left over). Backward steps are ranked by each arm's own learned prices.
|arm|what it learns from the 10 solved training functions|
|---|---|
|plain|nothing|
|order|how often each of the four kinds of old word occurs|
|rich|also which kind follows which, and which numbers recur. No new word|
|helper|a helper, chosen as in EXTEND1; one application costs 1|
|helper, old prices, cached|*the same candidates in the same order*, but every application is paid in old words; each distinct operation on the same operands is paid once|
|helper, old prices, no cache|the same, everything paid each time|
|part|one-place helpers only|
|foreign|helper formed from another field's functions|
Discovery is charged alike in the three helper rows.
- **gain by cheap evaluation** = helper − same order at old prices with cache
- **gain by order** = same order at old prices with cache − order
- **order without a word** = rich − order

**Against the ceiling of 20:** the same fields at B = 100,000, 250,000 and 1,000,000. **Horizon:** 20 and 80 test functions (the extra 60 from a separate random stream). **Six against twelve answers:** forwards the number of answers cannot change what is solved (a function is solved if it is listed; checked field by field in `both.cpp`). Backwards both are run; with six answers all colliding candidates are kept and proposed.
**After practice:** one comparison, one margin, unused fields, forecasts first.
