# Does the hidden structure of a table tell which way of filling it is best?
[Registration](../../research/preregistrations/TABLES1.md) · [review](../../research/reviews/REVIEW_TABLES1.md) · by Claude, 30 December 2026, branch `claude/tables`

**In one line:** @@LINE@@

## What was asked
A number table from a paper has some cells hidden. There are eleven simple ways to guess them: from the row's level, from the best matching other column, from the rows above and below, and so on. Which way is best differs from column to column. Can one see from the *build* of the visible cells which way it will be, and does what is learned in one field hold in a field never seen? Rivals: always the usual winner; the *look* (size, format, position, words around the table); and simply trying all eleven ways on visible cells.

## What came out
@@TABLE@@

- **There is room.** If each column were filled by its own best way, the loss would fall by about a fifth. For about two columns in three, only one of the eleven ways comes within 5% of the best. This describes my menu of eleven, not "the" number N of best ways of a question.
- **The look tells nothing here.** With the same learner and the same tuning it does no better than always naming the usual winner.
- **The build tells part of it, across fields.** Every chooser was trained without the field it was judged on.
- **Trying is as good as knowing.** The trial run needs no theory and no other tables, and does about as well. Measuring the build took 1.9 ms a table, the trial run 6.8 ms, but the build chooser also needs hundreds of other tables to learn from. No saving in work is claimed.
@@REST@@

## What it does not show
- The eleven ways and the 25 measures were supplied by me, and I knew the ways when I wrote the measures. Nothing was discovered by a machine.
- Most of the possible gain is not reached.
- Hidden cells were taken away at random. Guessing a printed number is not the same as solving a problem.
- VC says this for *any* question. This is one kind of question.

## How it was done
The seen slice (1,158 tables) chose the unit and the learner; first tries there gave almost nothing (0.3%, then 1.4%) and are kept in `explored/`. The registered slice A came out smaller than planned (694 tables), because my rule removed every paper with any passage in the seen slice. Slice B was added after counting and before any verdict, with the same programs and criteria. Clock times written inside the registration run one to two minutes ahead of the commits; the commits are right.
