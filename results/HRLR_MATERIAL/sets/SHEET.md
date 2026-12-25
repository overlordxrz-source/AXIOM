# How many sets does this comparison need?
A solver answers problems with a checkable answer (right or wrong). Each problem belongs to one **kind**. The same problem is given to the solver in several **arms**, which differ only in the text handed over with it:

`nothing` · `random` example · `false` relative · `far` relative alone · `package` (far relative plus dictionary) · `unpaired` (the package with the dictionary's pairs broken up) · `dictionary` alone · `near` relative.

**Words.** Points = problems solved per 100. Every comparison is a difference of two arms, with a 95% interval over *kinds* (first the mean within a kind, then a t interval over the kinds). **Beats** = the whole interval lies above 0. **Below 5** = does not beat, and the upper end of the interval lies under 5 points.

**Verdicts**
- **Pass:** `far` beats `nothing`, `random` and `false`; **or** `package` beats all three *and* beats `unpaired`.
- **Open pass:** `package` beats all three, but it is not a pass.
- **Stop:** neither pass nor open pass; `near` beats `random`; *and* each of `package`, `far` and `dictionary` is below 5 against the best of `nothing`, `random` and `false` (the one with the highest mean in this run).
- Everything else: undecided.

**The world.** `nothing` solves about 45 of 100. Problems differ in difficulty, and a hard one is hard in every arm. Answers are drawn at random, so the solver does not always give the same answer to the same text; also the same text can suit one problem better than another. The *true* lead of one arm over another differs from kind to kind by 10 points (standard deviation). You choose how to model this; say how, and show how much your answer moves with the choices nobody can know.

**True leads over `nothing`, in points** (`random` and `false` 0 throughout):

|case|package|far|unpaired|dictionary|near|wanted verdict|
|---|---|---|---|---|---|---|
|A|7|3|0|3|10|pass|
|B|7|3|3|3|10|pass|
|C|5|2|2|2|10|pass|
|D|10|5|5|5|10|pass|
|E|0|0|0|0|10|stop|
|F|0|0|0|0|5|stop|

**Wanted:** the smallest number of kinds with which the wanted verdict comes in at least 8 of 10 runs, for 1, 2, 4 and 8 problems per kind, each with 1 and with 4 answers drawn per problem and arm (with 4, the share of right ones counts). Also the chance of every *other* verdict at that number, above all a stop where a pass is wanted.
