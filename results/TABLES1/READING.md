# Does the hidden structure of a table tell which way of filling it is best?
[Registration](../../research/preregistrations/TABLES1.md) · [review](../../research/reviews/REVIEW_TABLES1.md) · by Claude, 30 December 2026, branch `claude/tables`

**In one line:** yes, in part, and the knowledge carries over to fields never seen. It is worth most on small tables, where there is little to try on; on large tables simply trying is better.

## What was asked
A number table from a paper has some cells hidden. There are eleven simple ways to guess them: from the row's level, from the best matching other column, from the rows above and below, and so on. Which way is best differs from column to column. Can one see from the *build* of the visible cells which way it will be, and does what is learned in one field hold in a field never seen? Rivals: always the usual winner; the *look* (size, format, position, words around the table); and simply trying all eleven ways on visible cells.

## What came out
Loss saved, with 95% intervals. Every chooser was trained without the field it was judged on.

| | A, registered (694 tables) | B, larger (2,766) | C, last (1,143) |
|---|---|---|---|
| P1 build against the usual winner | **6.6%** [3.6, 9.6] | **3.9%** [1.7, 6.1] | **6.8%** [4.9, 8.7] |
| P2 build against the look | **6.5%** [3.5, 9.6] | **5.1%** [2.5, 7.5] | **7.3%** [5.3, 9.3] |
| P3 where the two name different ways: build right / look right | .495 / .410, gain secure | .486 / .395, **gain not secure: failed** | .494 / .376, gain secure |
| P4 own field instead of other fields | 1.1% | 0.8% | 1.7% |
| P5 learned judge against the trial run | **0.8%, failed** | 1.7% [0.1, 3.4] | 4.0% [2.1, 6.0] |
| build against the trial run | −2.0% [−5.1, 1.2] | 0.8% [−2.1, 3.9] | 2.1% [−0.1, 4.4] |

A and B disagree on P3, so by the registration they do not carry the main claim. In B five tables of biology counted as a whole field and carried a twelfth of the weight; I saw that afterwards. C fixed that rule beforehand (no field under 20 tables), was announced as the last slice, and passed P1, P2 and P3. Its tables were never scored, but many of its papers had given another table to A or B.

**When does knowing beat trying?** Build against trial run, by the number of cells in the table:

| | smallest quarter | second | third | largest quarter |
|---|---|---|---|---|
| A, seen afterwards | +3.2% | −1.2% | −1.1% | −6.6% |
| B, seen afterwards | +3.5% | +2.2% | +1.0% | −1.9% |
| **C, predicted (P6)** | **+6.0%** [2.5, 9.5] | +3.0% | −0.4% | **−2.8%** [−5.1, −0.6] |

The prediction for C was committed before its verdict was seen, at 60%, and held.

- **There is room.** If each column were filled by its own best way, the loss would fall by about a fifth. For about two columns in three, only one of the eleven ways comes within 5% of the best. This describes my menu of eleven, not "the" number N of best ways of a question.
- **The look tells nothing here.** With the same learner and the same tuning it does no better than always naming the usual winner.
- **The build tells part of it, across fields:** about a third of the possible gain on A and C, a fifth on B. Training on the own field instead adds one or two percent.
- **Over all tables, trying does about as well as knowing.** The trial run needs no theory and no other tables. Measuring the build took 1.9 ms a table, the trial run 6.8 ms, but the build chooser also needs hundreds of other tables to learn from. No saving in work is claimed.
- **A machine can learn to read its own trials.** The judge, which sees build and trial run together, is the best chooser on all three slices, though its lead over the plain trial run was not secure on A.

## What it does not show
- The eleven ways and the 25 measures were supplied by me, and I knew the ways when I wrote the measures. Nothing was discovered by a machine.
- More than half of the possible gain is not reached by any chooser.
- Hidden cells were taken away at random. Guessing a printed number is not the same as solving a problem.
- VC says this for *any* question. This is one kind of question.

## How it was done
The seen slice (1,158 tables) chose the unit and the learner; first tries there gave almost nothing (0.3%, then 1.4%) and are kept in `explored/`. The registered slice A came out smaller than planned (694 tables), because my rule removed every paper with any passage in the seen slice. Slice B was added after counting and before any verdict, slice C after the verdicts on A and B, both with the same ways, measures and learner. Clock times written inside the registration run one to two minutes ahead of the commits; the commits are right.
