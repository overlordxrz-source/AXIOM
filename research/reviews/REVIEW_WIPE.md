# Review of WIPE (25 December 2026)
*Independent reviewer, no share in the work. Reviewed: [the design](../designs/WIPE.md) at commit b151169. My programs and outputs are temporary, in `/private/tmp/claude-501/s/578582102183/scratchpad/review_wipe/` (`checks.py`, `worlds.py`, `learner.py`). Labels: **proved**, **recomputed** (their figure), **measured** (my own toy), **read** (from code or notes), **assumed**.*

**Result first**
1. **The procedure was clean.** Rules came before runs, both outputs replay byte for byte, the drop was applied as written. One fact that speaks against 2b was left out (section 1).
2. **The flat-world proof is right, but only for a narrow case, and the design draws too much from it.** A system that has learned nothing can pass the flat test (several fitting solutions), and so can a pure order once calculations are charged instead of steps.
3. **The flat world is a good control and the wrong pass mark.** Nothing is regular there in *which solutions occur*, so a system that became better at discovering that kind of abstraction shows *no* gain. (One that finds search methods, or links between a problem's text and its solution, can show one.) The owner's question is narrowed too far.
4. **Two sentences in 2c must go:** that our find carries over to the chains, and "answered no for everything we have built so far".
5. **No learner is worth building now.** The smallest honest step is a count (section 6).

## 1. Order of events
- **Read (git, file times):** design and rule 01:18:34, output 1 from 01:18:34 to 01:19:09; version 2 rule 01:19:36, output 2 from 01:19:36 to 01:20:31. My replays took 36 and 56 s, which fits. Git cannot show trial runs before the first commit.
- **Recomputed:** both outputs identical. "97 to 100", 68, 46 and .72 are right. Without the harder system the author added himself, version 2 would have passed: that speaks for him.
- **Is 2b a third version?** Partly. It is the old device cut down to its fourth condition, with the same limit (.7) and the same 40 problems, picked after seeing that this condition worked. The author says so. The proof gives the average for orders. It does not give the limit, the 40, or the reading "better way of searching". 2b needs its own registration and new controls.
- **Left out:** 2b says no order-only system fell below .7 "in version 2 in 500 lives". In version 1 one did: *names*, life 13, .681 (recomputed). About .2 such lives were to be expected in 400, so it is no contradiction, but it must be stated.
- **The 500 lives are not 500 tests.** All systems meet the same 100 sets of flat problems (read: the seed depends only on the life). The same holds for "all 400 lives". Three of those four systems are 170 times cheaper than chance, so they say nothing about sensitivity.
- **Recomputed with exact fractions:** .00045, .0097, .0505 are right. `flat_numbers.txt` has no program in the repository.

## 2. The proof
**What is proved:** one fitting solution, equally likely among M *given everything known, the problem's text included*; independent of earlier problems; the only reply is yes or no to one whole candidate; no repeats; search until found. Then the average is (M + 1)/2. (Knowing the last one without a check saves 1/M. Repeats only cost more.) This is already in [CARRIED_OVER](../foundations/H3/CARRIED_OVER.md), section 5b, with the ways out listed; WIPE does not cite it.

|hidden assumption|what happens without it|status|
|---|---|---|
|the text of the problem says nothing about the solution|a learned table "what the output looks like, so the last part is probably this" tries one candidate per step and costs **.13** of chance (20 lives, largest .23). *Same parts as in practice:* this breaks the program as written, not the design as worded ("new parts"), where the table would have to be learned again|measured|
|one fitting solution|with s of them a random order needs (M+1)/(s+1); s = 2 gives .667|proved|
|same, with real functions|parts = random functions on 31 values, 4 examples: *fresh* costs .61 of "chance" and **falls below .7 in 17 of 20 lives, having learned nothing**; random permutations 1 of 20|measured|
|a step has a fixed price|going through chains in dictionary order and keeping the shared beginning costs 1.14 joins per chain, not 6: ratio **.19**, by order alone|proved|
|problems are independent|the same solution twice, or one table shared by 40 problems, gives a gain|proved (trivial)|
|search goes on until found|giving up after a quarter: mean .44 of chance, solved 25%. Per *solved* problem it is 1.75, so failures must be charged|recomputed|
|only yes or no|if the reply says how many parts are right, the order of questions matters and can be learned|argued|

So "a gain in the flat world cannot be a better order" holds only for orders that ignore the problem, with every step equally dear. It also clashes with the design's own row 4, which counts "fewer steps per possibility".
**"Does not die" is false in general.** If only whole chains can be checked, the proof itself forbids search from both ends. That method needs a halfway state that can be computed from one side and undone or tabulated from the other.

**The converse fails, and this is the main finding.**
- *Proved, by the same proof:* a new abstraction that only makes some solutions shorter, and so earlier, is worth nothing in the flat world. The best discoverer of such abstractions scores 1.0 there.
- *Measured, same chains world:* after the wipe a system keeps one fact, "shares of parts fall like 2^-j, I do not know for which part". No name and no chain is kept, and it learns inside a life of 40 problems under new names. Whole bill .61 [.56, .67] of a fresh learner, 60 lives; in the flat world 1.01 [1.00, 1.02]. *This is weak support:* about 90% of the gain is on problem 1, before any chain is seen, so it is the design's own source 3. On problems 2 to 40 the ratio is about .92, no interval computed. I supplied the fact, and a fresh start given it as one of three hints does as well. **The converse rests on the proof, not on this toy.**
- Learning a *new* world faster is close to what the owner asked for ("improved ability to discover abstractions"); the design has no place for it. [CONSTRUCTING_KINDS](../designs/CONSTRUCTING_KINDS.md), section 5, has the right measure: the cost of the *next* kind, with the lower levels wiped, against a fresh start.
- Learning *what to ask* pays only where useful questions recur ([KEYS](../../results/ASK/READING.md)), so I expect no gain in a flat world either (argued, not run).

## 3. Are the four sources complete? No
|candidate|covered?|
|---|---|
|**faster learning after the wipe**|**no, and the device cannot see it (read from the program):** no system learns after the wipe, and version 2 gives every renamed problem its own names, so there is nothing to learn|
|knowing which method fits which size (STRAT1 has three winners for three situations), splitting effort, choosing the next practice problem|no; order of *methods or problems*, not of possibilities|
|knowing when to stop|cannot help per solved problem if all problems are alike (proved); helps if they differ in size|
|a better language for solutions|partly: as an order it is source 3; if it makes a check cheaper, source 4; if it makes learning faster, none|
|stored facts about parts (tables), tuned settings|no; to be named as leftovers of their own|

## 4. The device programs
- *names* and *shape* are fair as simple systems. *names + shape* adds two overlapping scores and never notices that its habits fail. Its .72 is a true reading of a poor system, so "one limit cannot take a mixed system apart" rests on one artificial mixture. Dropping the device was still right by the rule.
- *finder* contains no search: the program reads the halves off the known answer. Not charged: joining, undoing the second half, false matches, memory (512 entries at 6 parts, 262,144 at 12). In calculations it costs 3,080 against 149,800 for a one-way search that reuses beginnings: .021 instead of .006. **The verdict does not change**, not even with the finder ten times dearer (.21).
- *double* is a rank divided by two. Its .5 is built in, so it tests arithmetic, not a method. **Sensitivity of 2b (exact):** a true ratio of .61 is seen in 95 of 100 lives, .7 in 50, .8 in 9. "No gain" therefore means "less than about 1.6 times", not "none".
- The table says the flat world has *new* parts; the program keeps the old ones. For blind orders this is the same; for the learned table in section 2 it is not.

## 5. Section 2c
- **Bill, recomputed from ten raw files:** 1.364 to 1.377 billion *when the winner first appears*. Knowing that it is the *cheapest* needs the whole list, whose bill is not printed (roughly 7% more, my estimate: the winner is no. 919,979 of 983,395 listed, equal cost per strategy assumed). Not included: that size 16 was enough, and the choice of the pieces.
- **Payback:** 1.38 billion / 130,304 = 10,590, so "about 10,600", not 10,500; 165 and 2.6 are right. But the bill is in calculations and the saving in steps. In calculations: 1,750 problems (one-way search joins every chain anew) or 9,350 (it reuses beginnings).
- **The find may not be carried to these chains (read: the winner's text in `run1/` and `evv` in `strat.cpp`; the rest of `flat.cpp` only in part; not run).** It inverts a join that works place by place on two values, table T2[a, PROBLEM(a,b)]. Doing one function after another is not such a join: the second function is needed at the place where the first one landed. Cutting a chain into two lists of halves is also not in the found program. What pays back in the table is the textbook method, not our find.
- **In its own world:** 4,700 to 8,000 practice sets of 8 questions, that is 38,000 to 64,000 questions of that size (recomputed, ten seeds).
- **"Answered no for everything we have built so far" is wrong as a finding.** (a) If everything acquired is wiped, nothing is left for *any* system; that is a definition, not a result. (b) STRAT1 keeps no experience, so it was never a candidate. (c) The ledger and [the record](../assessments/2026-12-24_WHAT_IS_ON_RECORD.md) say "never tested". (d) One level lower there is a gain on record: MAPS1 wiped every rule after finding it, kept word frequencies, charged practice and needed .29 to .34 of a fresh start. That is the design's source 2, habits about names: with private names it cost 3 to 4 times a fresh start, a word-level editor of stored rules did better, and its review allows "capability 2 at most". (e) A second kept number, the learner's own share for memory (OWN7, OWN8), was no better than a random share in two of three fields and was never put to a wipe test.
- **Replacement:** "*At this level the question is untested: no system we have built keeps anything there. One level lower, MAPS1 wiped its rules and kept word frequencies; that made later finds cheaper, practice included, but editing stored rules did at least as well, and with new names it did harm.*"

## 6. The smallest honest second step
**Build no learner. Count first.** A better finder of strategies can only be shown where there are many different strategies to find. On record are three. How many clearly different cheapest strategies does the STRAT1 language give when number of functions, number of questions and form of the problem are varied? "Different" by the project's rule: neither solves the other's problems at ten times the budget. **Stop below 20** (the project's own floor is 20 to 31). My odds of reaching 20: 1 in 10 (assumed).
Only if it passes: strategies wiped, bill for the *next* one, learning allowed after the wipe, in new worlds that have a shape. Flat and scrambled worlds serve as controls where the gain must vanish. Rivals: a fresh lister with the same total bill, a word-level editor of stored strategies, a fresh start with one short hint.

**Not checked:** other worlds for the toy counts; the bill of the full list; MAPS1, KEYS and OWN8 figures (cited, not rerun); every result folder (search by words only).
**Slip of mine:** two early word searches ran over whole folders and dropped the two excluded files and LIVE2 only from the *output*, so the search program opened them. Nothing of their content was shown or used; later searches excluded them properly.
