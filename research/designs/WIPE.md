# The owner's wipe test: does a better way of finding remain after everything found is erased? (design, 25 December 2026)
*Owner's words: "whether a system can retain an improved ability to discover abstractions after every previously discovered abstraction has been removed", all costs charged ([message](../directives/2026-12-24_CROSS_ACCOUNT_CONTINUATION.md)). Earlier: MAPS1 (stored rules plus editing explained the saving; closed, not reopened), STRAT1 part B (withdrawn, peeling won).*
*Reviewed by a fresh agent ([report](../reviews/REVIEW_WIPE.md), [programs](../../results/WIPE/review/)): procedure and numbers confirmed, several conclusions narrowed or withdrawn, marked below.*

## 1. The point of the design
A gain on a new problem after the wipe can have ~~**four sources**, and only the last is what the owner asks for~~ *at least these four sources (the list is not complete: learning faster after the wipe, choosing a method by problem size, tuned settings and others are missing, and the owner's question also covers better discovery in a world **with** shape)*:
|source|what survived|dies when|
|---|---|---|
|1. leftovers|the old finds, hidden in the kept state|the problem is new|
|2. habits about names|"this building part is used often"|the parts get new names|
|3. shape of the world|"solutions tend to repeat parts", true under any names|the new world has no such shape|
|4. a better way of searching|fewer steps per possibility, or many possibilities ruled out at once|~~does not die: it needs only that solutions are built from parts~~ *survives only if half-finished solutions can be compared; with yes/no checks of whole candidates the proof below rules it out*|

So the test has four conditions after the wipe: **old** problems again, **new** problems in the same world, **renamed** world (parts exchanged, shape kept), **flat** world (new parts, every solution equally likely).
**Proved, for the flat world:** if the solution is equally likely to be any of M possibilities and each step checks one of them, every order needs (M + 1)/2 steps on average, whatever was learned. ~~*So a gain in the flat world cannot be a better order; it must come from checking more than one possibility per step.*~~ *The proof needs: exactly one solution, equally likely given everything known (the problem's text included), independent problems, yes/no replies on whole candidates, steps of equal price. Outside these conditions the sentence is false: an order that reuses common beginnings costs .19 once calculations are charged, and with several fitting solutions a random order passed the limit in 17 of 20 lives (reviewer). The same proof already stood in our record (CARRIED_OVER.md, section 5b).*
**Which level is wiped must be said.** If the better way of searching was itself found, it is an abstraction too. Wiping it as well moves the question one level up (what makes finding ways of searching cheaper?), with the same four conditions there. A claim always names the highest level wiped.

## 2. First step: is the measuring device right? (no learner yet)
World: 8 parts, solutions are chains of 6 parts (M = 262,144). Shape: parts drawn with shares proportional to 2^-j. Practice: 12 solved chains, then the wipe. Cost: steps, one per possibility tried in a one-way search (kind to the one-way search).
Systems with a **known** answer: *fresh* (random order); *leftovers* (old chains first, then random); *names* (order by part frequencies learned in practice); *shape* (order by learned share of "how many different parts", names ignored); *finder* (searches from both ends, 8^3 possibilities per side); *names + finder*; *leftovers + finder*.
**Reader, fixed now.** Mean cost of 40 problems per condition, divided by (M + 1)/2; below .7 = gain. Verdict = the last condition in the order old, new, renamed, flat that shows a gain: leftovers, names, shape, finder; no gain = none.
**Stop rule.** 100 lives per system. If any system is named wrongly in more than 5 of 100, the device is not used.
**Forecasts:** all seven right within the rule (.55); the weak point will be *shape* (.6, if any fails).

**Result of version 1: failed, not used** ([output](../../results/WIPE/device.txt), forecast missed). Six of seven systems were named right in 97 to 100 of 100 lives; *names* only in 68, taken for *shape* in 31 and for *finder* in 1. Cause: one renaming per life. In some lives the new names happen to fit the old habits (cost .14 to 1.86 of chance).

### Version 2 (written after version 1, before its own run; the only revision allowed)
*One change:* every problem of the renamed condition gets its **own** renaming, so luck averages out inside a life. Everything else stays: conditions, limit .7, reader, stop rule of 5 in 100. New random draws. Two harder systems are added: *names + shape* (true answer: shape) and *double* (random order, but rules out two possibilities per step: a finder that is only twice as good). If version 2 fails too, the device is dropped.
**Forecasts:** all nine within the rule (.75).

**Result of version 2: failed, the four-way device is dropped** ([output](../../results/WIPE/device2.txt), forecast missed). Eight of nine systems were named right in 97 to 100 lives; *names + shape* only in 46 (54 times "names"). Its habits about names mislead it so much in a renamed world that little of its true knowledge of the shape shows (cost .72 of chance, limit .7). *So one limit cannot take a mixed system apart into its sources.* No version 3.

## 2b. What is left: ~~one yes/no question, resting on the proof~~ *a control, not a pass mark*
*After review:* **the flat world is a good control in which gains from order must vanish. It is the wrong pass mark for the owner's question:** in it no abstraction about which solutions occur exists, so a system that got better at discovering such abstractions would score nothing. Also: one order-only life of version 1 did fall below the limit (.681); the 500 and 400 lives share 100 problem sets; a gain smaller than about 1.6 times is often missed.

*Is any of the gain a better way of searching, and not a better order?* Ask only in the **flat** world. An order-only system, whatever it has learned, needs (M + 1)/2 steps on average there. Calculated, not tuned: the chance that it falls below .7 of that in the mean of 40 independent problems is given [here](../../results/WIPE/flat_numbers.txt) (about 4.5 in 10,000; with 10 problems already 5 in 100). In version 2 no order-only system did so in 500 lives, and all 400 lives of systems with a better way did, down to a factor of two. *This use was picked after seeing the runs; the proof was written before.*
**Limits.** It proves "more than one possibility ruled out per step", nothing about who found that way. It needs a world in which every solution can be made equally likely, and honest counting of steps: a system that hides work inside one "step" passes falsely.

## 2c. Where our own best system stands (on paper)
Listing 983,396 strategies found the search from both ends ([STRAT1](../../results/STRAT/READING.md), part A, 1.38 billion calculations, in a language that supplied the pieces).
- **Wipe the solved chains, keep the way of searching:** the gain survives in the flat world, by the count above. It pays back after about ~~10,500~~ 10,600 problems with chains of 6 parts, 165 with 8, 3 with 10 *(for the textbook method; our find as written does not fit chains of functions, and the bill is in calculations, the saving in steps. In the find's own world: 38,000 to 64,000 questions)* (*calculated; assumes one calculation = one step and that the find carries over unchanged to these chains*). This is no triumph over known methods: search from both ends is in every textbook, and whoever has it from the start pays nothing.
- **Wipe the way of searching too:** nothing is left. The listing keeps no memory, so the next search for a way costs the same again. ~~*The owner's question, taken at this level, is answered "no" for everything we have built so far.*~~ **At this level the question is untested: no system we built keeps anything there.** *One level lower, MAPS1 wiped its rules and kept word frequencies; later finds became cheaper, practice included (.29 to .34 of a fresh start), but editing stored rules did at least as well, and with new names it did harm.*

## 3. Second step (not started, replaced by section 5; the condition "device holds" was not met, and 2b is a control only)
Rivals to be named in the registration: the best known method without memory at the same total bill (both ends, peeling, plain look-up), stored finds plus editing, and a fresh system given the bill of the practice. **Payback:** cost of finding the better way, divided by the saving per later problem, must be reached inside one life.

## 4. Count before any learner: are there enough ways of searching to find? (fixed 25 December 2026 before the run; proposed by the reviewer)
A better *finder of ways of searching* can only be shown where many different ones exist; the project's floor is 20 ([levels](CONSTRUCTING_KINDS.md)). Program of STRAT1 unchanged, all 983,396 strategies up to size 16. Settings: 8, 30, 100, 200 or 400 functions; 1, 4, 30, 200 or 1,000 questions; tables that keep all entries or only the last; one seed (201): 50 listings. ~~The form of the problem varies only between the two practice worlds of a listing.~~ *World 1 is always g(x,y); world 2 adds one f (review).*
*Counted:* different cheapest strategies by text, then by family (same tables, same ending). **Stop: fewer than 20 different families, then no learner is built in this language.** ~~This is an upper bound for the stricter rule "neither solves the other's problems at ten times the price".~~ *It is no upper bound for the stricter rule: one family can hold strategies that each solve only one form (review).* It covers this grid and size only.
**Forecasts:** stop (.93); at most 5 families (.75).

**Result: 3 families, stop.** *After [review](../reviews/REVIEW_BORDERS_LAWS.md): the gate was out of reach. Only 5 families solve both practice worlds at all in the setups checked, the whole language holds 14, and strategies made for one form of problem were excluded by construction (both worlds must be solved). So "3" is a finding about sizes for one kind of problem, not a count of ways of searching. "No learner in this language" stands.* ([listings](../../results/WIPE/ways/), [count](../../results/WIPE/ways_read.txt), both forecasts met.) Search from both ends wins 28 of 50 settings (two mirror-image texts), one table of all pairs 14, trying all pairs 8. These are the three already on record; no new one appeared. *Exact for this grid, one seed and programs up to size 16; larger programs or other forms of problem could hold more. ~~Not reviewed.~~ Among all improvements printed on the way there are only the same two families besides trying all pairs. STRAT1's ten seeds, with other forms of problem in each, gave the same three winners in its three settings.*

## 5. Where the owner's question stands
**Untested, and not testable in what we have.** To show that a finder of ways of searching gets better, there must be many ways to find; here only three different winners appeared (50 settings, programs up to size 16). No learner is built. The test needs, in this order:
1. a field with at least 20 clearly different ways of solving (or kinds of description), **counted before** any learner; best one not made by us;
2. a wipe that names its level, and learning allowed after it; what is measured is the bill for the *next* find;
3. a world with shape as the main condition; flat and scrambled worlds as controls in which the gain must vanish; exactly one fitting solution per problem, or chance measured with a fresh arm instead of (M + 1)/2; every calculation charged (the finder of section 2 costs .021 of chance that way, not .006);
4. rivals: a fresh start with the same total bill, stored finds with word-by-word editing, a fresh start with one short hint, the best textbook method.

*Reopen* when such a field is found. Candidates already refused: small machines (about four kinds), logic formulas (12, [GATES1](../../results/GATES/READING.md)), this language (three winners in 50 settings).

**~~The one candidate still open~~ *Counted since (section 6: stop)*: laws of one operation.** Gate K1 passed on published figures, K2 (at least 30 kinds?) was never decided, because nobody has counted ([record](../assessments/2026-12-23_WHEN_EXPERIENCE_CAN_PAY.md)). The count needs one file of the public project teorth/equational_theories (Apache 2.0): `data/full_entries.json`, 5.24 MB, which should name the source of every settled fact (*to be checked; not opened*). **A download needs the owner's yes.** My odds that it holds 30 kinds by our rule: .2; 20 kinds: .3.

## 6. Gate K2: how many ways of refuting do the laws of one operation need? (fixed 25 December 2026, before the count)
*Mike allowed this one file in the project chat (25 December, 04:09 local).* *(Confirmed in the owner's own words at 04:17: "I approved the previously requested download of the single 5.24 MB file data/full_entries.json from teorth/equational_theories", [message](../directives/2026-12-25_PRIMARY_AGAIN_WIPE_AND_ASTRA.md).)* Source: teorth/equational_theories, `data/full_entries.json`, version c680a76783d26778c910823416cc40a48df7518d, 5,239,151 bytes, SHA-256 e1d6129e25269715dcc2646dd51d31b35ce8931b225277c63bb26984666106af, kept in git-ignored `scratch/laws/`. Read as data only. Seen before this rule: its size, field names, three entries and the folder names of the project.

*Pair (A, B) refuted:* some table obeys law A and breaks law B. Everything that follows through the proved implications counts too (only entries marked proven and valid for infinite tables).
*Way:* all files of one folder under `Generated/` are one way; every other file is one way; files whose names differ only in digits at the end are merged.
*Small tables:* `Generated/All4x4Tables`, `Generated/TrivialBruteforce`, `SmallMagmas`. *Remainder:* refuted pairs that small tables do not refute.
*Counted:* **U**, ways that refute at least one pair of the remainder; **N**, ways that refute a pair of the remainder that no other way refutes.
**Stop: N below 20, the field is dropped for the wipe test.** N of 20 or more is *no pass*: the project kept only the proofs it needed, so another way might also do the job. Then comes a test by the rule "neither solves the other's problems at ten times the price", and gate K3.
*Controls:* the implications must not contradict any refutation; the refuted and implied pairs together must come close to the published 22,028,942 pairs.
**Forecasts:** U at least 20 (.75); N at least 20 (.25).

**Result by the rule: stop, N = 10** *(reviewed: number and stop confirmed; only 3 of the 10 ways use finite tables, which a system on one computer could build and test, the other 7 need infinite ones)* (U = 10; forecasts: U at least 20 (.75) missed, N at least 20 (.25) did not come true; [count](../../results/WIPE/laws.txt); not reviewed yet). Controls: no contradiction; 22,028,610 of 22,028,942 pairs settled (332 missing, ~~cause not looked up~~ *all of them mirror images, which the program does not add; with them everything is settled and N = 8, review*). ~~Small tables~~ *The folders counted as small, which hold tables of up to 197 places,* refute 13,852,793 pairs, the remainder is only 2,232 pairs on 424 laws.
**But the stop hangs on a flaw in my rule.** I merged files that differ only in their final number. That was meant for parts of one proof (`Confluence1` to `4`), but it also turned all files `ManuallyProved/Equation…`, named after different laws, into one way. Counted separately ([afterwards](../../results/WIPE/laws_split.txt)) ~~**N = 33**. The truth lies somewhere from 10 to 33~~ *N = 30 with hand-made proofs kept apart, 33 with no merging at all. The number of methods is unknown and may lie outside 10 to 33 (files can share a method, a folder can hold several)*: how many of the hand-made proofs share a method cannot be seen from this file.
*State:* **not used for now, because the registered rule says so; not shown to have too few ways.** Against it also speaks that most hand-made proofs serve one law and a few pairs, so a way once found is hardly used again *(per file: median 4 pairs; whether a method is reused cannot be seen, review)*. *Reopen* by reading the hand-made proofs and grouping them by method, by a rule fixed first. Those files are not on this Mac; a new download needs the owner's yes.

## 7. Third field counted, and what five counts say together (25 December 2026, 04:55)
**LIFT** (reading a list in pieces, [design and count](LIFT.md)): 13, 1 and 19 mutually foreign kinds in three word families; the rule asked for 20 in two of them, and a random try succeeds too often (.094, .063, .059; limit .05). **Fail, dropped for the wipe test.** A narrower design on the same field ([WIPE1](WIPE1.md)) is written and **parked unrun**: running it now would mean going round my own gate. Only the owner can decide otherwise, knowing that.

|field|different kinds counted|floor|
|---|---|---|
|ways of searching, own language|3 winners; only 14 families in the whole language up to size 16|20|
|small machines|about 4|20|
|logic formulas|12|20|
|laws of one operation|10 by the rule (8 with mirror images)|20|
|companions for loops|13, 1, 19|20|
|solving differential equations, stock made by others ([gate K3](STOCKS.md), 05:00)|17|20|

**So the owner's question is still untested, and the reason is always the same:** a language small enough to be searched completely holds few really different methods (five of five fields; an observation, not a theorem; "kinds" is counted differently in each field). A field with many kinds needs a language too large to list. Then nobody can count the kinds beforehand by listing, and the floor must be shown another way, for example from a stock of methods found by others. ~~*That is the next step here: choose such a stock, fix the rule for "different", count.*~~ *Done the same morning with one stock: 17, stop.* No seventh field is chosen now. Searching on until one passes would be choosing by luck.
