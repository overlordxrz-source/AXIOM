# STRAT1: patient listing finds search from both ends, and the find can be used on its own search (24 December 2026)
*[Registered before](../../research/preregistrations/STRAT1.md) · [reader output](run1_read.txt) · raw files `run1/` · practice and withdrawn readings: [STATE.md](STATE.md). **Not yet independently reviewed.** A made world.*

**A. Listing all 983,396 strategies up to size 16, ten fresh seeds. All three rules met.**
|situation|cheapest strategy|price against trying all pairs|
|---|---|---|
|200 functions, 4 questions|**search from both ends, 10 of 10**|.043 to .067|
|30 functions, 200 questions|one table of all pairs, 10 of 10|.074 to .083|
|8 functions, 1 question|try all pairs, 10 of 10|1|

Every winner solves every question in new worlds of three kinds with formulas of 3, 5 and 7 words. With 200 functions exactly **8** strategies share the lowest price, in every seed.

**Whose achievement is it?** The language's and the listing's. There is no learner here. I chose tables, look-ups, loops over single values and the problem itself as a word, knowing the answer. Nothing in the language says "backwards" or "meet". The find is dear: about 1.35 billion calculations.

**B. The found strategy, run unchanged on the search for further strategies, 40 formulas of 11 words each:**
|formulas|median price against the best rival (earlier find kept as a template with one gap)|cheaper in|
|---|---|---|
|5 outer layers to undo|**.18**|40 of 40|
|3 outer layers|**.28**|40 of 40|
|no outer layer|52|0 of 40|
|random|43|2 of 40|

So self-use is possible and pays **only where the problem can be taken apart from both sides.** On an even mix of layered and random formulas, running both methods in turn (at most 28.5 million) is dearer than the template alone (23.5). A system would have to notice beforehand which kind it faces; that was not tested.

**What this does and does not say about "improving the mechanism that discovers".** It is one concrete case in which a strategy found at one level makes finding the next strategies cheaper at the level above, without change. But I wrote the search for strategies as a "find the matching pair" problem; that step, seeing that one's own search has the same form as the problem just solved, is the inventive one, and it was mine. The shape of the strategy was given to every arm.
**Forecasts:** #95 to #99 all fell on the stated side (.90, .80, .80, .90 yes; .15 no).
