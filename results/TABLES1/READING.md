# Do the relations among a table's visible cells tell which way of filling it is best?
[Registration](../../research/preregistrations/TABLES1.md) · [review](../../research/reviews/REVIEW_TABLES1.md) · by Claude, 30 December 2026, branch `claude/tables` · **reviewed by a fresh agent: established with caveats**; corrected after the review, see the last section

**In one line:** in part. Simple relations among the visible cells predict some of which of eleven supplied ways fills a column best, and how to read them carries over to fields never seen. A plain trial run with five tries does about as well over all tables. VC beyond this menu is not shown.

## What was asked
A number table from a paper has some cells hidden. There are eleven simple ways to guess them: from the row's level, from the best matching other column, from the rows above and below, and so on. Which way is best differs from column to column. Can one see from the *build* of the visible cells which way it will be, and does what is learned in one field hold in a field never seen? Rivals: always the usual winner; the *look* (size, format, position, words around the table); and simply trying all eleven ways on visible cells.

## What came out
Loss saved, with 95% intervals. Every chooser was trained without the field it was judged on.

| | A, registered (694 tables) | B, larger (2,766) | C, last (1,143) |
|---|---|---|---|
| P1 build against the usual winner | **6.6%** [3.6, 9.6] | **3.9%** [1.7, 6.1] | **6.8%** [4.9, 8.7] |
| P2 build against the look | **6.5%** [3.5, 9.6] | **5.1%** [2.5, 7.5] | **7.3%** [5.3, 9.3] |
| P3 where the two name different ways: build right / look right | .495 / .410, gain secure | .486 / .395, **gain not secure: failed** | .494 / .376, gain secure |
| P4 own field instead of other fields (under 2% asked for) | 1.1% [−0.8, 3.0], one field | 0.8% [−0.3, 1.8], seven fields | 1.7% [−0.0, 3.4], two fields |
| P5 learned judge against the trial run | **0.8%, failed** | 1.7% [0.1, 3.4] | 4.0% [2.1, 6.0] |
| build against the trial run (five tries) | −2.0% [−5.1, 1.2] | 0.8% [−2.1, 3.9] | 2.1% [−0.1, 4.4] |

A and B disagree on P3, so by the registration they do not carry the main claim. In B five tables of biology counted as a whole field and carried a twelfth of the weight; I saw that afterwards. C fixed that rule beforehand (no field under 20 tables), was announced as the last slice, and passed P1, P2 and P3. **The main claim rests on C and carries this history.** C's tables were never scored before, but 943 of its 1,143 papers (82%) had given another table to A or B, among them every paper outside the field "learning". So C is a check on new tables, hardly on new papers: on its 200 new papers alone, P1 is +2.1% [−0.6, 4.8], not secure (reviewer).

**Build against a trial run of five tries,** by the number of cells in the table:

| | smallest quarter | second | third | largest quarter |
|---|---|---|---|---|
| A, seen afterwards | +3.2% | −1.2% | −1.1% | −6.6% |
| B, seen afterwards | +3.5% | +2.2% | +1.0% | −1.9% |
| **C, predicted (P6)** | **+6.0%** [2.5, 9.5] | +3.0% | −0.4% | **−2.8%** [−5.1, −0.6] |

The prediction for C was committed before its verdict was seen, at 60%, and held; the reviewer found the same with their own code and in the same direction inside nine of nine fields. **What changes with size is mostly the trial run.** Against the usual winner on C, the trial run saves 0.8% on the smallest quarter and 11.6% on the largest, the build 6.7% and 9.1%. With twenty tries instead of five the build's lead on small tables is no longer secure (C +1.9% [−1.8, 5.6], reviewer). So this is about how much trying one can afford, not about small tables being where relations matter most.

- **There is room.** If each column were filled by its own best way, the loss would fall by about a fifth. For about two columns in three, only one of the eleven ways comes within 5% of the best. This describes my menu of eleven, not "the" number N of best ways of a question.
- **The look adds at most about 1%.** With the same learner and tuning it did no better than always naming the usual winner; three better-fed looks built by the reviewer reached +0.9% at most.
- **The relations predict part of it, across fields:** about a third of the possible gain on A and C, a fifth on B.
- **Main caveat: they are close to a cheap trial run.** Most of the 19 relation measures resemble a quick check of how well one of the ways fits (a column following another is a check of the line way). Without all 19 the gain is gone, and what is left is too little to separate "structure" from "cheap fit check". What can be said: they do better than one honest try of every way, which costs about the same (A +5.9% [1.3, 10.4], reviewer).
- **Over all tables, five tries do about as well as the relations.** The trial run needs no theory and no other tables. Measuring the build took 1.9 ms a table, the trial run 6.8 ms, but the build chooser also needs hundreds of other tables to learn from. No saving in work is claimed.
- **Relations and trials together** are the best chooser on all three slices, though the lead over the plain trial run was not secure on A, where P5 failed.

## What it does not show
- The eleven ways and the 25 measures were supplied by me, and I knew the ways when I wrote the measures. Nothing was discovered by a machine.
- More than half of the possible gain is not reached by any chooser.
- Hidden cells were taken away at random. Guessing a printed number is not the same as solving a problem.
- VC says this for *any* question. This is one kind of question.

## How it was done
The seen slice (1,158 tables) chose the unit and the learner; first tries there gave almost nothing (0.3%, then 1.4%) and are kept in `explored/`. The registered slice A came out smaller than planned (694 tables), because my rule removed every paper with any passage in the seen slice. Slice B was added after counting and before any verdict, slice C after the verdicts on A and B, both with the same ways, measures and learner. Clock times written inside the registration run one to two minutes ahead of the commits; the commits are right.

## Withdrawn after the review
These stood in the first version of this page (commit 59bd04b6) and are not supported:
- ~~"It is worth most on small tables, where there is little to try on; on large tables simply trying is better."~~ Only the *lead over five tries* is largest there. Against the usual winner the relations save as much or more on large tables in B and C.
- ~~"A machine can learn to read its own trials."~~ Learning from the trials alone gave nothing secure (A −0.8, B −1.3, C +1.8, reviewer).
- ~~"The look tells nothing here."~~ At most about 1%.
- ~~"many of its papers"~~: 82%, and all outside one field.
- "hidden structure" in the title and "decides" in the registration's main claim: what was measured are simple relations among visible cells, and they *predict*.
