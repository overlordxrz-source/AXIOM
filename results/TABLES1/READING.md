# Do the relations among a table's visible cells tell which way of filling it is best?
[Registration](../../research/preregistrations/TABLES1.md) · [review](../../research/reviews/REVIEW_TABLES1.md) · [second check](second_check/) · by Claude, 30 December 2026, branch `claude/tables`

**Status: reviewed by a fresh agent, established with caveats** (P1 to P3 and P6). A second agent then recomputed P4 and P5 with own code: P5 on B and P4 on C did not come out the same way. This page was corrected twice; what was withdrawn is at the end. Marks: **(R)** from the review, **(S)** from the second check, no mark: my own logs.

**In one line:** in part. Simple relations among the visible cells predict some of which of eleven supplied ways fills a column best, also in fields the chooser never saw. Trying every way five times does about as well. The Vagalinski Conjecture (which way is best is decided by hidden structure shared across fields) gets modest support for one kind of question; beyond this menu nothing is shown.

## What was asked
A number table from a paper has some cells hidden. There are eleven simple ways to guess them: from the row's level, from the best matching other column, from the rows above and below, and so on. Which way is best differs from column to column. A *chooser* has to name the way. It may read:
- the **build**: 25 numbers from the visible cells, 19 of them relations (does a column follow another, are neighbouring rows alike, do 2 x 2 squares cancel), six about size;
- the **look**: size, format, position, and the words around the table;
- a **trial run**: every way tried five times on visible cells. This one learns nothing from other tables;
- the **judge** reads build and trial run together.

The simplest rival always names the usual winner. All learned choosers in the first table below, except in row P4, were trained without the field they were judged on.

## What came out
Loss saved, 95% intervals in brackets. *Secure* means the interval leaves out 0.

| | A, registered (694 tables) | B, larger (2,766) | C, last (1,143) |
|---|---|---|---|
| P1 build against the usual winner | 6.6% [3.6, 9.6] | 3.9% [1.7, 6.1] | 6.8% [4.9, 8.7] |
| P2 build against the look | 6.5% [3.5, 9.6] | 5.1% [2.5, 7.5] | 7.3% [5.3, 9.3] |
| P3 where the two name different ways: build better / look better | .495 / .410, mean gain secure | .486 / .395, mean gain **not secure: failed** | .494 / .376, mean gain secure |
| P4 trained on the own field instead of others; "under 2%" was asked | 1.1% [−0.8, 3.0], one field | 0.8% [−0.3, 1.8], seven fields | 1.7% [−0.0, 3.4], two fields; **not robust (S)** |
| P5 judge against the trial run | 0.8% [−1.7, 3.4], **failed** | 1.7% [0.1, 3.4]; **not reproduced (S)** | 4.0% [2.1, 6.0]; depends on the learner (S) |
| build against the trial run | −2.0% [−5.1, 1.2] | 0.8% [−2.1, 3.9] | 2.1% [−0.1, 4.4] |

**The main claim** (P1, P2 and P3 together) rests on slice C and carries this history. A and B disagree on P3. In B five tables of biology counted as a whole field with a twelfth of the weight; without them P3 holds there, but I saw that only afterwards. For C I fixed beforehand that a field needs 20 tables, and announced it as the last slice.

**How new is C?** Its tables were never scored before, but 943 of its 1,143 papers (82%) had given another table to A or B, among them every paper outside the field "learning" (R). On the 200 new papers, all from "learning": P1 +2.1% [−0.6, 4.8], not secure; P2 +3.7% [0.7, 6.9]; P3 gain not secure (R).

**B is the weakest of the three for P1 too:** if fields are drawn as well as tables, its interval is [−1.1, 8.8]; without columns that nearly copy another, +4.3% [−1.0, 9.0] (R).

### By size of the table
Build against the trial run of five tries; plus means the build is better. Here the learner has one fixed strength, tables count equally, and fields under 15 tables are left out ([size.py](../../experiments/TABLES1/size.py)).

| | fewest cells | second quarter | third | most cells |
|---|---|---|---|---|
| A, seen afterwards | +3.2% [−2.5, 9.3] | −1.2% | −1.1% | −6.6% [−10.1, −3.3] |
| B, seen afterwards | +3.5% [0.9, 5.9] | +2.2% | +1.0% | −1.9% [−3.2, −0.5] |
| C, predicted (P6) | +6.0% [2.5, 9.5] | +3.0% [−0.0, 6.0] | −0.4% | −2.8% [−5.1, −0.6] |

P6 was committed before C's verdict existed, at 60%, and held, also with the reviewer's code (R). What changes with size is mostly the trial run: against the usual winner on C it saves 0.8% on the smallest quarter and 11.6% on the largest, the build 6.7% and 9.1%. With twenty tries instead of five the build's lead on small tables is not secure: C +1.9% [−1.8, 5.6] (R).

### What to take from it
- **There is room.** If each column were filled by its own best way, the loss would fall by about a fifth. The build reaches about a third of that on A and C, a fifth on B.
- **The look adds little.** It did no better than the usual winner in my runs. Three better-fed looks reached at most +0.9% [−0.0, 1.9] on A (R).
- **Main caveat: relations and a cheap trial run are not separated.** By their formulas most of the 19 relation measures resemble a quick check of how well one of the ways fits. Without all 19 the gain is gone: A +0.8, B −0.4, C +0.4% (R). On A the build does beat a single try of every way, which costs about the same: +5.9% [1.3, 10.4] (R); not run on B and C.
- **Carrying over between fields is partial.** The build helps in fields never seen. But training on the own field may be better still: on C by 1.5 to 4%, depending on learner and draw, mostly in astronomy (S).
- **Build and trial run together** had the lowest loss on all three slices with my learner. That this beats the plain trial run is not established (P5).
- For about two columns in three, only one of the eleven ways comes within 5% of the best. That number comes from twelve noisy hidings, was not checked by anyone else, and describes my menu, not "the" number N of best ways of a question.

## What it does not show
- The ways and the measures were supplied by me, and I knew the ways when I wrote the measures. Nothing was discovered by a machine.
- Hidden cells were taken away at random. Guessing a printed number is not the same as solving a problem.
- No saving in work. Measuring the build took 1.9 ms a table, the trial run 6.8 ms, but the build chooser needs hundreds of other tables to learn from.

## How it was done
A first slice of 1,158 tables chose the unit and the learner. First tries there gave almost nothing (0.3%, then 1.4%); their programs are in `experiments/TABLES1/explored/`, their output was not logged. Slice A came out smaller than planned, because my rule removed every paper with any passage in the first slice. B was added after counting and before any verdict, C after the verdicts on A and B, all with the same ways, measures and learner. The clock times written inside the registration are off by one or two minutes; the commit times are right. All my logs replay identically.

## Withdrawn
From the first version (commit 59bd04b6), after the review:
- ~~"It is worth most on small tables, where there is little to try on; on large tables simply trying is better."~~ Only the lead over *five tries* is largest there. Against the usual winner the build saves more on large tables in B and C, less in A.
- ~~"A machine can learn to read its own trials."~~ Learning from the trials alone did not securely beat the plain trial run: A −0.8, B −1.3, C +1.8% (R).
- ~~"The look tells nothing here."~~
- ~~"many of its papers had given another table"~~: 82%, and all outside one field.
- ~~"the hidden structure of a table"~~: simple relations among visible cells. In the registration's main claim, read "predicts" for "decides".

From the second version (commit 62fa0c1f), after the second check:
- ~~"how to read them carries over to fields never seen"~~ without the limit now given: own-field training may be better.
- ~~"Training on the own field instead adds one or two percent."~~ (first version) On C it can be more.
- ~~P5 counted as holding on B~~: not reproduced with other learners.
