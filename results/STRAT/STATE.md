# STRAT: state (24 December 2026, practice only, nothing registered, not reviewed)
**Question:** can a system find search from both ends itself, and can earlier finds make the next find cheaper?
1. **First language** (`strat.cpp`, `find.cpp`): the step where the two ends meet was built in. Only working backwards (writing a table) was found. *Told to the owner as a correction.* A table with one entry per place works in all 55 worlds with a single answer per question and fails in all 53 with several.
2. **Flat language** (`flat.cpp`, separate count `flat_count.py`, equal at every size 7 to 16): no "backwards", no "meet"; all pairs and "one table of all pairs" are members. 983,396 strategies up to size 16. **Listing all of them finds search from both ends** (seed 1: 0.058 of the price of all pairs, all targets solved in new worlds of three kinds). Credit: the language and the listing, not a learner. The designer of the language knew the answer: table, look-up, PROBLEM as a word, loops over single values were supplied.
3. **Three different winners over nine settings** (seed 11, `practice/map_seed11/`): all pairs, table of all pairs, both ends.
4. **Learned weights of building blocks, on paper** (`boot_count.py`): after one earlier find (the big table) search from both ends comes 2.7 times earlier; ceiling, learned from the target itself, about 80 times. Forecast "at least 10 times" (.80) missed.
**Next:** a builder that reuses whole pieces, not only weights, against that weight learner and blind listing; then register on new seeds.

## 5. The find used on the search that found it (toy, `boot.cpp`, 5 formulas, practice)
**Idea (mine, prior art not searched):** a strategy that writes a table and reads it is right when *what is written under* k(a,b) equals *what is asked for* e(PROBLEM(a,b),a). So "invent a strategy" is itself "find the pair", with PROBLEM = "is equal". The both-ends program found by listing can be run on it **unchanged**.
**Test:** PROBLEM may not be used as a word, so every formula needs its own strategy. Calculations until a working strategy is found:
|formula|find applied to itself|earlier find as a template with one gap|plain listing in the same family|
|---|---|---|---|
|3 words, 1 formula|0.054M|0.022M|0.58M|
|5 words, 3 formulas|1.14 to 1.15M|0.15 to 0.21M|6.3 to 7.8M|
|7 words, 1 formula|5.50M|0.83M|112M|

~~**Reading:** the saving over listing grows with size (11, about 6, 20 times on these few formulas, not smooth). **The template learner is 2.5 to 8 times cheaper than the self-applied inventor in every case.** So this does not show that self-application is the better way to improve an inventor: here all strategies share one shape, and remembering the shape is enough.~~
***Withdrawn the same day, table included (fault found by a second opinion, checked by me):*** *the self-applied arm tried 1, 28 and 136 pairs before each find, exactly the pairs one can form from 2, 8 and 17 reading halves that never look at the question t. They cannot work, each ran into the limit of 40,000, and they are nearly the whole bill. The flat language excludes them, this program did not. Without them the order of the arms would turn round, but that would show nothing either: only the self-applied arm was allowed to screen halves on one solved example, and in all five finds the reading half was trivial, so meeting in the middle had no work to do. What stands: the found strategy runs unchanged on the pair problem and returns a right partner.*
**Faults to repair before anything is registered:** (a) the full list of agreeing halves is made by direct comparison in the test program; the found strategy itself only returns the first partner. (b) That inventing can be written as "find the pair" was my doing, not the system's. (c) One domain kind, one family of strategies. (d) Merging halves that behave alike is a strong rival not yet built. (e) The bill of the first find (about 1.3 billion for listing 983,396 strategies) is not in the table.

## After the review (24 December)
Part A stands. **The self-use result (BOOT2, STRAT1 part B) is withdrawn as a conclusion:** the rival could not undo f. A plain peeling rival wins 160 of 160. Details in [READING.md](READING.md) and [the review](../../research/reviews/REVIEW_STRAT1.md).
