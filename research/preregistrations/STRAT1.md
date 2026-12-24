# STRAT1: blind listing finds search strategies; the find used on its own search (registered before the run, 24 December 2026)
*Programs [flat.cpp](../../experiments/strat/flat.cpp), [boot2.cpp](../../experiments/strat/boot2.cpp); practice and its withdrawn readings in [STATE.md](../../results/STRAT/STATE.md) (seeds 1, 7, 8, 11). A made world. Nothing here credits a learner: part A is plain listing.*

**Supplied by me, the designer, who knew the answer:** loops over functions and over single values, tables written and read under keys that keep all entries, the problem itself as a word (forwards only), the final check. **Not supplied:** an inverse, "start from the goal", the meeting of two lists. All pairs and "one table of all pairs" can be written in the language.

**Part A, seeds 101 to 110, all 983,396 strategies up to size 16.** Settings: 200 functions and 4 targets; 30 functions and 200 targets; 8 functions and 1 target.
- A1: with 200/4 the cheapest strategy is search from both ends (a table over single values under two keys, one of them PROBLEM, then a look-up among functions) in at least 9 of 10 seeds, and solves every target in new worlds of three kinds with formulas of 3, 5 and 7 words.
- A2: with 30/200 it is one table of all pairs in at least 9 of 10; with 8/1 nothing beats trying all pairs in at least 9 of 10.
- A3: with 200/4 exactly 8 strategies share the lowest price.

**Part B, seeds 101 to 104, 40 formulas of 11 words per kind** (5 outer f; 3 outer f; none; random). *join* = the found strategy run unchanged on "which writing agrees with which reading"; *gap* = the earlier find as a template with one gap. Both screen on one solved example.
- B1: with 5 outer f the median of join/gap is at most 1/2. B2: without outer f and on random formulas the median is above 1.
- B3 (question): on an even mix of "5 outer f" and "random", is running both in turn (at most twice the cheaper one) cheaper in total than gap alone?

**Stop:** if A1 fails, part B is reported without a claim about self-use. **What no outcome can show:** that a system invents strategies in general; that it thought of using its find on itself (I wrote the search for strategies as a pair problem); anything about natural problems, HRLR or the Vagalinski Conjecture.
