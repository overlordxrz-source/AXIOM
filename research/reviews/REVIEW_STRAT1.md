# Independent review of STRAT1 (24 December 2026)
*Fresh reviewer, no share in the work. Labels: **proved** (argument), **recomputed** (own program, same worlds), **measured** (new run), **assumed**. Scripts: /private/tmp/claude-501/s/578582102183/scratchpad/review_strat1/ (temporary, may be cleared; copy them if they are to be cited). Limits I broke once: two listings without the warm-up ran as one command for more than two minutes, and the small Python pricer ran beside the second.*

## Result
1. **Part A stands.** Numbers, rules, seeds and prices are right, and the warm-up cut off no cheaper strategy in the seeds tested.
2. **Part B: the registered rules were met, but the conclusion does not survive.** "Self-use pays only where the problem can be taken apart from both sides" rests on a rival that was not allowed to undo f. A plain rival that peels outer f one at a time is cheaper than the self-applied find in **160 of 160** formulas, on every kind.
3. **The loss of 43 to 52 times is mostly not a loss of self-use.** 87 to 89% of that bill is full tests of accidental matches, because halves are screened on one example only.
4. **The language contains more of the find than the reading admits**, and three statements in the assessment are wrong or too strong as worded.

## 1. Numbers and registration (recomputed)
- Registered in f4aa4b4 at 14:50:40; first raw file 14:56. flat.cpp, boot2.cpp, the run script and the registration are unchanged since. The reader `read_strat1.py` was written after the run (15:01). Seeds and settings are the registered ones.
- My own reader gives the same table for A (10/10, 10/10, 10/10; prices .043 to .067 and .074 to .083), 8 ties in each seed, and B medians .179, .282, 52.2, 43.1; even mix 23.46 against 28.48 million. Three raw A or B files, and all 16 B files in my extended program, replay byte for byte.
- **"Best rival" is wrong for 5 outer layers.** There `pairs` (median 138,816) is cheaper than `gap` (282,601). Against the best arm of the run the median is **.365**, not .18. (3 layers: .28 stays.)
- `merge` failed in 8 of 160 runs (2, 1, 2, 3 by kind). The reader hides this by taking absolute values and does not print it.
- "No outer layer" and "random" share seeds: 18 of their 40 formulas coincide (seed and formula), 14 of them with identical bills in every arm. They are not two independent confirmations.
- The bill at the first find is 1.364 to 1.377 billion, not "about 1.35".

## 2. Is the bill in flat.cpp fair?
- **Recomputed:** an independent Python pricer of the three winning strategies reproduces the winner's price and the price of all pairs exactly in all 30 seed/setting cases. *My first version, written from the bill in the file header, missed in all ten 200/4 cases:* the program stops a look-up at the first empty place, which the header does not say. With all four reads charged, both ends costs 2.7 to 5.9% more and still wins by far; in seed 104 the cheaper of the two mirror images changes. By hand, 30/200 costs 900·8 + 900·12 + 200·8 + 200·12 = 22,000, the raw value.
- **Warm-up (measured):** with the warm-up removed, all strategies up to size 16 were run again. 200/4, seeds 101 and 103: up to 1,000 above the winning price there are only the 8 winners and their 8 mirror images. 30/200, seed 101: only the one table. 8/1, seed 101: nothing at or below all pairs. Other seeds were not repeated.
- **Size limit (measured, seed 101, warm-up kept):** none of the 3,364,867 strategies of size 17 costs 13,473 or less.
- **Small undercharge:** reading a place that holds several entries costs 1, whatever their number. In the winners' worlds a look-up yields on average 1.0 (kind 1) or 0.7 to 1.8 (kind 2) candidates, so I see no way for this to change a winner. I did not re-list with a dearer read.
- **Not expressible:** tables cannot hold targets, so "make each pair once and compare it with all targets" is outside the language. It costs 402,599 to 630,816 at 200/4 and would not win.
- Both practice worlds use formulas of only 3 and 4 words. The new worlds go to 7.

## 3. How much of the find is already in the language?
**Judgement: the sentence "nothing in the language says backwards or meet" is true of the names and misleading about the content.** A value table that may be written under a *computed result* and that stores an *input* is a table of the inverse once PROBLEM is put in its key. "For function x: propose (x, T[key])" is a meeting: one side is stored under its content, the other computes the content.
- **Counted:** 4,864 strategies up to size 16 have the skeleton "two-key value table + index over functions". 16 of them are the find (8 and 8 mirrored), so about 1 in 300 once the skeleton is given. The smallest legal program with this skeleton has size 14, the find 16.
- **Ablations (measured, 200/4, seed 101, everything up to size 16; the unablated control reproduces the raw file):**

|removed|strategies left|cheaper than all pairs|
|---|---|---|
|loops over single values|881,415|nothing|
|only the two-key value table|977,916|nothing|
|PROBLEM as a word (this also removes the table of all pairs)|160,995|nothing|
|only the ending "for x: propose (x, look-up)"|388,748|nothing|

- Each supplied part is necessary up to this size (these runs kept the warm-up and its limit of 40,000). What the listing contributes is the assembly.
- **Fair wording:** "The language supplies a table that can invert, and a look-up that can join. It does not say to use them together, nor to put PROBLEM in the key."

## 4. Self-use (boot2.cpp)
**The arms do not get the same help (proved from the code).** `join` and `pairs` may undo f through a ready table F, an inverse supplied by hand. `gap` and `merge` have the reading half fixed to t and may not. All 160 winning reading halves are t, F[t], F[F[t]] and so on; none uses g or x. So .18 and .28 measure "may undo f" together with "uses the find". READING does not say this.

**Added arms (measured; same formulas, same full test, same price list; designed by me after seeing the run).** *peel*: list the writing halves by size and compare each with t, F[t], F[F[t]], ... through a 31-place index, all charged, the table F too (only the 11 index entries are not). *look-up*: same halves and same growth as join, matched by an ordinary table (4 per write, read and match). *2nd example*: matches must also agree on a second solved example, charged. *slow growth*: the reading half grows only while its predicted list stays below the writing list; it does not look at the answer.

|median price against `gap`|5 outer|3 outer|none|random|
|---|---|---|---|---|
|join, as run|.179|.282|52.2|43.1|
|**peel**|**.070**|**.100**|**1.12**|**1.09**|
|ordinary look-up in place of the find|.097|.171|50.8|41.7|
|join + 2nd example|.178|.282|5.8|5.6|
|join + 2nd example + slow growth|.179|.233|3.2|3.1|
|join on f-chains only + 2nd example|.116|.185|2.05|1.97|

- **peel is cheaper than join in 40 of 40 for every kind:** 2.6 and 2.8 times on layered formulas, 38 to 46 times on the others. Its worst case is 1.37 times gap. Fresh seed 205 (10 formulas per kind) agrees: 40 of 40.
- **"Peel was told that only f-chains matter":** so is join in the last row. Peel is still cheaper than that join (with one example) in 160 of 160, by 1.7 to 1.9 times in the median.
- **Even mix:** peel 10.6 million, gap 23.5, join 426. So "a system would have to notice beforehand which kind it faces" falls too: one method serves both kinds.
- **Where the 43 to 52 come from:** a median of 772 (none) and 625 (random) full tests per formula, all but the last on accidental matches. The second example removes most of it, slower growth some more. What remains is about 3 times, and join never beats gap on formulas without an outer layer.
- `gap` gains almost nothing from a second example (it has almost no accidental matches). The one-example screen looks equal for all arms but hurts only the arms that compare many pairs.
- **What the find adds to a look-up: nothing (proved).** With PROBLEM = "is equal", its value table stores b under (a, a=b) and is read at (x, yes). That is the identity: x goes in, x comes out. The backward half is idle; only the index works. The ordinary look-up is 1.85, 1.65 and 1.03 times cheaper on the same lists.
- **"Unchanged" is too strong.** The program text is the same, but the runner was changed: two separate lists instead of one, and it returns every match instead of stopping at the first.

**Does the sentence survive? No.** What stands: *a hand-made pair search containing the found strategy beat a rival that could not undo f, on formulas with outer f. Undoing outer f pays; using the find for it does not, against peeling or an ordinary look-up.* **Assumed, not tested:** self-use could pay where the reading half really branches, for example if g could be undone as well. That is the test the sentence needs, with peel and look-up as rivals.

## 5. The assessment
- **Table in section 1:** sizes, storage and orders of work are right for this world. Three limits. (a) All pairs stops at the first hit and does about half of N² (.50 to .54 measured). (b) "N per question" needs nearly unique inverses; true here. (c) "All three always give a right answer" needs tables that keep all entries.
- **"Smallest program ≠ least work ≠ shortest chain" suggests three different winners; there are two.** All pairs wins size *and* waiting time, as its next sentence says. Only work parts from them. "Loses on work" also fails at 8/1.
- **A, B and C: sound in part.**
  - Growth of total work separates C from A and B. It does not separate B from "one table", which is also N².
  - "A and B do the same work" is off by about 2, since B cannot stop early. "Similar time" for B and C needs about N² processors.
  - **The removal test names the wrong structure.** Without the value table M the needed value can be found by 31 forward trials, and work still grows no faster than N. Without the *index over functions* each function found must be compared with the list, up to N² comparisons. Measured per question from N = 200 to 800: both ends 1,572 to 3,412; without M 14,885 to 38,128 (2.6 times); without the index 13,817 to 116,617 (8.4 times; below 16 probably because accidental solutions end the search earlier at large N, assumed). *This does not contradict section 3:* the 31 trials test a single place against t, which I see no way to write in the listed language. Inside that language, removing M does destroy C up to size 16.
  - In a network of fixed size the work per pass is fixed by its design. "Growth of work" would have to become growth of the size or steps needed. That is not said.
- **"Exactly 8, one idea in 2 × 2 × 2 ways": right**, in all ten seeds. The three swaps leave the bill unchanged (proved: renaming, key order, order of two independent statements). Two corrections: the third swap reorders and does not rename; and the mirror image is not always "a little dearer", it **wins** in seeds 103, 108 and 110.
- **The argument against one universal scalar is not valid as worded.** That the winner changes with N and T refutes a ranking of strategies that ignores the situation. It does not refute "one number belonging to the problem", because N and T are part of the problem: under a fixed price list the least bill is such a number. The conclusion holds by another argument from the same table: *at the same 200/4, all pairs wins storage and waiting, both ends wins work. So no number can name the best strategy until the prices of work, storage and waiting are fixed.*
- **"At most about 2^size" mixes units.** Size here counts words, and each further word multiplies the number of strategies by about 4.3. Up to size 16 there are 983,396, which is 15 times 2^16. It holds for size in bits.
- **Payback:** the registered seeds save 28,584 per question on average (21,402 to 36,428), so about 48,000 questions, not 58,000.

## Not checked
The literature note's sources; the withdrawn boot.cpp; the warm-up on the other seeds, for strategies priced well above the winner, or in the ablations; ablations on other seeds, settings or larger sizes; a dearer set read; a world where g can be undone; anything in LIVE2 or the two excluded files.
