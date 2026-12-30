---
name: prediction-ledger
description: Keep a record of stated odds and of what really happened, so that confidence can be checked and corrected. Use before any run, proof attempt, experiment, backtest or decision where you state a probability ("70% this works"), when the result of an earlier prediction comes in, at the start of a session that has unscored predictions, and when the owner asks "how likely is this", "how often are you right" or "are you overconfident". One shared ledger serves all projects and all agents on this Mac.
---

# Prediction ledger: find out whether the odds you state are any good

"Predict before you compute" only pays off if somebody checks the predictions later. This ledger keeps every stated
probability in one file, for all projects and agents, and shows how often the things said at 70% really happen.

## Commands

```
P=~/.agents/skills/prediction-ledger/scripts/predict.py
python3 $P add "the degree-12 case finishes within an hour" 0.7 --kill "memory passes 10 GB" --by opus-5.6
python3 $P score 14 yes --note "41 minutes, 6.2 GB"
python3 $P open        # what still needs a score
python3 $P report      # stated odds against what happened
```

The ledger is `~/.agents/ledger/predictions.jsonl`. It is append-only: a second score is added, never written over the
first, and the later one counts. Do not edit the file by hand.

## Write a prediction that can be scored

- **One event with a deadline, answerable yes or no from a file or a number.** "The approach works" cannot be scored.
  "All 12 cases reduce to zero by the end of this session" can.
- **Before the result can be known.** Once you have seen part of the output, it is no longer a prediction.
- **The odds you would bet at.** 50% is an honest answer when you do not know. If every number you give is 70%, you
  are not estimating.
- **`--kill` is the result that would make you stop or change route.** Decide it now, while it costs nothing.
- **`--by` names the model or person**, so they can be compared.
- The ledger is shared between projects. Point to confidential material by file name instead of quoting it.

## Score it

- Score every prediction, misses first. One skipped miss makes the whole table lie.
- Score what the claim said, not what you meant. If the wording was too vague to decide, score it `no` and say so in
  the note; the next claim will be written better.
- `void` is only for a run that never happened. The report counts the voids, so they cannot hide misses.

## Use it

- Below about 20 scored predictions the table is anecdote, and the report says so.
- If the things you said at 80% happen 60% of the time, say 60% the next time it feels like 80%.
- Compare the Brier score with the two reference values the report prints. Beating "always say 50%" is easy when most
  things succeed; beating "always say the average" is the real test.
- Read the misses that had the highest odds. Each one is a wrong belief worth a note, and a repeated one belongs in
  `lesson-ladder`.
- Good calibration says that your odds can be trusted as odds. It does not make any single claim true: that still
  takes `certify-computation` and `independent-review`.
