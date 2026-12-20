# X11 addendum 1 (2026-12-19): the frozen scorer misses one line of the protocol

**Written while the counted runs were in progress. No X11 score had been computed or read.** Training accuracies in `run.log` had been seen; they are not the scored measure.

**Fault.** [X11.md](X11.md), stamped 23:32:47 GMT, says: "Uninformative: if the positive control `met` gains less than 2 points on average, whatever the line above says."
The author added this line minutes before stamping and did not add it to [score.py](../../experiments/x11/score.py). With a failed positive control the frozen scorer would still print "FLAT" or "RISING".
Found by an outside audit (ChatGPT, run by the owner); reproduced here with its script.

**Correction.** The stamped protocol decides. `X11.md`, `score.py` and all runs stay as they are. [score_written_rule.py](../../experiments/x11/score_written_rule.py) prints the frozen output unchanged, then the verdict, Q1, Q2 and the Brier score by the written protocol.
- A mean of exactly 2 counts as informative. An uninformative run makes both Q1 and Q2 false.
- It also refuses to score unless the frozen hashes match and all 150 runs exist with the registered folds, training sets, step counts, feature names and shapes.
- [Tests](../../tests/test_x11_written_rule.py) cover the audit's cases. Two deliberate faults, a missing run and a changed training set, were refused.

Nothing else in the protocol, forecasts or thresholds changes.
