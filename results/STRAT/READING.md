# STRAT1: patient listing finds search from both ends; ~~and the find can be used on its own search~~ using it on its own search did not pay (24 December 2026)
*[Registered before](../../research/preregistrations/STRAT1.md) · [reader output](run1_read.txt) · raw files `run1/` · practice and withdrawn readings: [STATE.md](STATE.md). **[Reviewed](../../research/reviews/REVIEW_STRAT1.md): part A confirmed; the conclusion of part B withdrawn, see below.** The reviewer's programs and outputs: `experiments/strat/review/`, `review/`. A made world.*

**A. Listing all 983,396 strategies up to size 16, ten fresh seeds. All three rules met.**
|situation|cheapest strategy|price against trying all pairs|
|---|---|---|
|200 functions, 4 questions|**search from both ends, 10 of 10**|.043 to .067|
|30 functions, 200 questions|one table of all pairs, 10 of 10|.074 to .083|
|8 functions, 1 question|try all pairs, 10 of 10|1|

Every winner solves every question in new worlds of three kinds with formulas of 3, 5 and 7 words. With 200 functions exactly **8** strategies share the lowest price, in every seed.

**Whose achievement is it?** The language's and the listing's. There is no learner here. I chose tables, look-ups, loops over single values and the problem itself as a word, knowing the answer. Nothing in the language says "backwards" or "meet". The find is dear: ~~about 1.35 billion~~ 1.36 to 1.38 billion calculations.
*Added after review:* that sentence is true of the names and says too little about the content. **A table that may be written under a computed result and stores an input is a way to invert, and a look-up that can join is a way to meet. The language does not say to use them together, nor to put PROBLEM in the key.** Taking away any one of four supplied parts (loops over values, the two-key table, PROBLEM as a word, the look-up ending) leaves nothing cheaper than all pairs up to size 16. What the listing adds is the assembly. *(Bill, not in the program's header: a look-up stops at the first empty place. Charging those reads makes both ends 3 to 6% dearer; it still wins.)*

**B. ⚠ Conclusion withdrawn after review; the numbers stand, the comparison was unfair.** The found strategy, run ~~unchanged~~ *(same program text, but the runner was changed: two lists, and all matches returned)* on the search for further strategies, 40 formulas of 11 words each:**
|formulas|median price against ~~the best rival~~ one rival (earlier find kept as a template with one gap)|cheaper in|
|---|---|---|
|5 outer layers to undo|**.18**|40 of 40|
|3 outer layers|**.28**|40 of 40|
|no outer layer|52|0 of 40|
|random|43|2 of 40|

**Why it falls.** The rival was not allowed to undo f; the self-used find was, through a table I supplied. The reviewer gave a plain rival the same help: undo the outer f one at a time and look each result up in the list. **It is cheaper than the self-used find in 160 of 160 formulas**, 2.6 to 2.8 times on layered ones, 38 to 46 times on the others, and one method then serves both kinds. *(I replayed ten of these formulas: same output.)* An ordinary look-up in place of the find is also cheaper: with PROBLEM set to "is equal" the backward half of the find has nothing to do. For five layers even one of my own arms (all pairs) beat the rival I quoted; against it the ratio is .365, not .18. And most of the 43 to 52 times loss was my weak screen (one solved example), not self-use.
**What stands:** undoing outer layers pays; using the find for that does not. *Not tested:* a world where the halves really branch, for example where g can be undone too. There self-use could still pay, and peeling and a plain look-up are the rivals to beat.

~~So self-use is possible and pays **only where the problem can be taken apart from both sides.**~~ On an even mix of layered and random formulas, running both methods in turn (at most 28.5 million) is dearer than the template alone (23.5). ~~A system would have to notice beforehand which kind it faces; that was not tested.~~ *(Withdrawn: peeling handles both kinds.)*

**What this does and does not say about "improving the mechanism that discovers".** ~~It is one concrete case in which a strategy found at one level makes finding the next strategies cheaper at the level above, without change.~~ *Withdrawn: no such case has been shown.* Also, I wrote the search for strategies as a "find the matching pair" problem; that step, seeing that one's own search has the same form as the problem just solved, is the inventive one, and it was mine. The shape of the strategy was given to every arm.
**Forecasts:** #95 to #99 all fell on the stated side (.90, .80, .80, .90 yes; .15 no). *They were forecasts of the numbers. None asked whether the rival was fair, which is what went wrong.* `merge` failed in 8 of 160 runs, which my reader did not print; "no outer layer" and "random" share 18 of 40 formulas.
