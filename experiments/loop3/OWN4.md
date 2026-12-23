*Read together with [OWN7](OWN7.md): with a quarter of the places instead of a third or half, own links do help. What follows holds for equal shares.*

# Own memory on fresh fields: does what a learner proved itself make later proofs easier, and more so the more it has?
*Rule and forecasts, 23 December 2026, written before any engine run on these problems. Everything the [review](../../research/reviews/REVIEW_HELP_OR_HURT.md) faulted in [OWN2](OWN2.md) is fixed beforehand.*
**Prior art.** Inside: OWN2 (numbers; own links undecided). Outside: provers that learn from their own proofs in rounds and then prove more are known (MaLARea and its successors). So a gain from own memory would be a *known kind* of effect. What is asked here is narrower: do *links* add to use counts at equal places, and does *more* experience help on the *same* problems.

**Problems.** Sequences and maps, each on its own, in library order. Own memory was never tried there. (Human memory was, in gate C and X18, so the fields are not untouched.) Tried: every theorem with at least one needed fact. Scored: at least two needed facts, no near copy, *not* provable by the engine without any fact.
**Engine.** The three finishers of loop 3. A proof counts only if the kernel accepts it and it uses nothing declared at or after the theorem, apart from the solver's internal theory. For each proof the handed facts it *really uses* are read off.
**Closed** means: for at least one accepted proof, all handed facts it uses are in the bundle. (A replay: the engine is not run on the bundle itself. That loses some, in every arm.)
**Bundle.** 64 *different* facts from all earlier theorems; the orders take turns, repeats are skipped at no cost. Second size: 32.
**Orders.** S resemblance to the statement; C use counts and recency; L facts used in the proofs of the 100 most resembling remembered theorems.
**Memory.** Starts empty in each field. A theorem is remembered only if it was closed from that arm's own bundle, with the facts its proof used. Theorems closed without facts are not remembered.
|arm|orders|remembers|
|---|---|---|
|none|S|–|
|counts|S, C|own|
|links|S, C, L|own|
|dummy|S, C, L with re-dealt proofs|own|
|counts-all, links-all|as above|every theorem the engine can prove from its needed facts, in reach or not|
|first third, first two thirds|S, C, L|own, but nothing after that point|
|latest|S, C, L|own, but only the latest proofs, as many as "first third" holds|

## Questions and fixed verdicts (bundle 64; 95% intervals, files resampled)
1. **Do own links pay for their places?** YES in a field if links − counts and links − dummy are both above 0 with their intervals. Overall YES only if in both fields.
2. **Does more experience help on the same problems?** On the *last third* of each field: YES if all − first third is above 0 with its interval, and first two thirds is not below first third.
3. **Is it the amount, or only that the newest proofs are nearest?** AMOUNT if all − latest is above 0 with its interval. Otherwise NEARNESS cannot be excluded.

"Progressively cheaper" in the sense of this replay needs 2 and 3 in both fields. It would still concern one engine, one library, human statements in human order, and a budget of one bundle.
**If 1 is no in both fields:** the loop is built with counts, without links, and says so. **If 2 is no in both:** this world does not show the main claim, and the loop is not built on it.

## Forecasts
own counts beat none, both fields .75 · question 1: sequences .4, maps .5, both .25 · question 2: sequences .7, maps .75, both .6 · question 3: sequences .3, maps .4, both .2 · links-all beats counts-all in both .7

---
# Outcome (23 December; raw engine outcome committed before scoring, 22d85c8; not yet reviewed)
166,398 tries on 27,733 theorems. Full tables: [sequences](../../results/LOOP3/own4_sequences_64.txt), [maps](../../results/LOOP3/own4_maps_64.txt).
|closed, bundle 64|sequences (6,358 scored, 2,194 closable)|maps (7,883 scored, 3,163 closable)|
|---|---|---|
|**no memory**|**1,202**|471|
|own counts|1,106|527|
|own counts and links|1,144|490|
|the same, links re-dealt|987|442|
|counts from *all* provable theorems|1,440|969|
|counts and links from all provable theorems|1,536|953|

## The fixed verdicts
1. **Do own links pay for their places? NO, in both fields.** Links − counts: +38 [−2, 82] and −37 [−79, −2]. They beat re-dealt links in both (+157 [97, 228], +48 [16, 95]), so they carry information, as on numbers. The gain on numbers (+63 [13, 117]) did not repeat.
2. **Does more experience help on the same problems? YES by the rule, in both fields:** all − first third, last third only: +62 [22, 125] and +16 [2, 34].
   **But the rule had a hole, and the YES is hollow.** I did not require that experience beats having *none*. On those same problems all own experience closes 373 and no memory 384 in sequences; 61 and 61 in maps. Little experience is *worse* than none (−73 [−147, −27] in sequences), and more of it only makes up for that.
3. **Amount or nearness? Cannot be excluded that it is nearness,** in both: all − latest +8 [0, 18] and +11 [0, 26].

**"Progressively cheaper" is not shown,** not even in this narrow sense: it needed 2 and 3.
**The main finding was not among my questions: own memory did not beat no memory.** Sequences −96 [−141, −53] with counts (memory *hurts*), maps +56 [−27, 183]. On numbers own memory with links was ahead of none.

## What it says about the loop
By the rule written beforehand: *"If 1 is no in both fields: the loop is built with counts, without links."* But a loop whose memory does not beat an empty one has nothing to accumulate. So [version 4](../../research/designs/HRLR_LOOP_V4.md) is **not** to be built as drafted either.
The gap to the teacher's memory is large (+392 and +463 problems). What differs is what is remembered: own memory holds only proofs that were already in reach. [OWN5](OWN5.md) looks at that, as exploration.

**Forecasts.** Own counts beat none in both (.75): **no.** Question 1 in sequences (.4) no, maps (.5) no, both (.25) no. Question 2: yes as worded (.7, .75, both .6). Question 3 (.3, .4, both .2): no. links-all beats counts-all in both (.7): **no**, only in sequences (+96 [41, 172]; maps −16 [−88, 43]).
