# SKIP1: what does it cost to know that a question can be skipped, and does recognising the kind of puzzle make it cheaper? (registered 27 December 2026, before the run)
**Founding question:** VC, second half, with the thinking counted. The owner, 27 December, 16:23: "investigate the cost of recognizing unnecessary computations, including knowing when a question can be skipped"; and the question for VC and HRLR together: can a useful structural relationship be found and verified for less than it saves?
**Nearest tried:** [LOOK2](LOOK2.md), different now: there seeing what follows was free, here every look at a condition is charged. X1, X1c, E001 (trying everything beat recognising), different now: the ways of thinking and their costs are measured on one and the same question, and the ceiling is proved beforehand ([SKIP_REASONS](../foundations/H1/SKIP_REASONS.md)).
**Known before the run, not under test:** worst cases (some kinds are hard); a solver that shares its time pays at most (number of ways + 1) times the bill of an all-knowing one. **Open:** how much of that room is really there in ordinary puzzles, and whether the *build* of the rule, or its plain *look*, takes it.
**Competing explanation:** ordinary puzzles are not worst cases. Cheap following sees nearly everything whatever the kind, so recognising the kind has no job.

**World** ([program](../../experiments/skip/bill.py)). n = 12, 48 or 192 yes/no things; 0.5, 1, 1.5, 2 or 3 conditions per thing, all of one kind; all 79 kinds of rule on three things (order of places ignored); hidden setting by lot, conditions by lot among those it obeys; 8 puzzles per cell (4 at n = 192). Things are asked in a fixed order. **Bill = price of a question times questions asked, plus everything read while thinking** (one look at a condition = 3; one entry of an equation = 1). Prices: a question costs 1, 10, 100, 1,000, 10,000 looks.
**Ways:** ask all; follow single conditions; follow and probe; complete search; equations; equations and following; *budget* (follow, then search and equations, each for at most the price of the question). **All-knowing solver:** the same ways, but it knows beforehand which question is worth thinking about, and by which way.
**Three choosers of a way**, each trained on the other kinds of rule only; all know size, density and price: *blind* (nothing else), *look* (number of combinations the rule allows), *build* (which of the four operations keep it).
**Measure:** bill divided by the all-knowing solver's, mean over the 15 cells, then over the 78 kinds that forbid something. Intervals: kinds drawn again 4,000 times, 99%.
|label|when|what follows|
|---|---|---|
|NO JOB FOR A RECOGNISER|at every price blind is less than 10% dearer than look and than build|recognising the kind of rule is dropped as a way to cheaper thinking in small lists; go to where the list of ways is long or the way must be built|
|BUILD HAS A JOB|at some price blind and look are both at least 10% dearer than build, both intervals above 1|next: can the build be recognised from a description, cheaply (HRLR)|
|LOOK IS ENOUGH|at some price blind is at least 10% dearer than look, interval above 1, and the line above does not hold|structure is not needed here|
|NOT SETTLED|else|say so|

**Beside, no label:** share of all skips seen by following, by probing, by equations, by build; how often thinking about an open question is in vain.
**Controls:** the log's "follows" against the list of all settings on small puzzles (passed before the run: 1,880 questions, 0 differences; equations complete exactly for rules kept by sums, 0 differences); a rule that forbids nothing (no skips; thinking must be a pure loss); rules kept by sums only (equations must see all skips, probing not).
**Seen before the registration:** running times and the dearest single searches of about 100 puzzles with other lots, no bills.
**Forecast:** NO JOB .55, BUILD .20, LOOK .15, NOT SETTLED .10. Probing sees at least 95% of all skips even for kinds kept by nothing: .60. Budget never above 3 times all-knowing: .85.
**Limits:** one rule per puzzle, by lot; real puzzles have more order in them. Search and equations are plain versions.
