# Review packet: X10 (structure × surface representation)

**You share no context with the author. Assume the reading is wrong until you have replayed it.**

Read: [protocol](../preregistrations/X10.md) (stamped before any counted run), [reading](../../results/X10/READING.md),
[engine](../../experiments/x10/x10.py), [formats](../../experiments/x10/formats.py), [blind set](../../experiments/x10/blind/),
[scorer](../../experiments/x10/score_x10.py), [breakdown](../../experiments/x10/breakdown.py), [fit check](../../experiments/x10/fit_check.py).
Raw results: `results/X10/run_0..11.npz`. Python: `/opt/homebrew/bin/python3`, `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`, run from the repository root.

## Claims to attack
1. New surfaces: no gain over the best conventional arm at 16 answers, in both seed sets; the stop rule fired.
2. That zero is informative: there was room (told x +7 to +9), and the network had learned its training surfaces.
3. Familiar/familiar: a gain of about 2 points, in both seed sets.
4. New rules on known surfaces: met the registered bar in seeds 0–5, missed it in 6–11; carried by two kinds of surface.
5. More kinds of surface did not help on new surfaces, at fixed compute or fixed exposure.
6. Complementary gain only on known surfaces; established only with familiar rules.
7. Forecasts 5 of 12, Brier .195.

## What to do
- **Rescore from the raw files with your own code**, without importing `score_x10.py`, for the four corner cells, both seed sets, and claims 5 and 6. Compare with the reading's numbers.
- **Look for faults in both directions.** A negative can be a bug too: is the network handicapped on new surfaces (scaling, clipping at ±5, the 48 context items, how `blocks` weights φ beside raw)? Is the gain on familiar surfaces inflated (test items, formats or rules leaking, the conventional arms handicapped, the block scale helping any extra block)?
- Is the control fair: choosing the best arm by cell mean, and pairing the network with raw rather than with the best arm? Does pairing explain the losses on ringdown and ledger_digits?
- Are the "unfamiliar" rules and formats really unfamiliar? Was anything changed after registration (hashes, git history, stamps)?
- Is each post hoc item labelled so? Does any sentence claim more than the files show?
- If cheap (under about 25 minutes, one core), retrain one seed or a shorter version to test your strongest objection.

## Rules
Change no existing file. No state-changing git. No network. Scratch only in a directory from `mktemp -d`. Write one file, `research/reviews/REVIEW_X10.md`, once, when finished.
Give each claim a verdict (confirmed / confirmed with correction / not supported), list faults by severity with file and line, and separate what you ran from what you only read.
