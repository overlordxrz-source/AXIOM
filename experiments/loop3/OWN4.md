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
