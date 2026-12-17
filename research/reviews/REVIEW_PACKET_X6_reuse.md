# Review packet · X6 reuse

Under review: [report](../experiment_reports/X6_reuse.md), [protocol](../preregistrations/X6_reuse.md) (stamp receipts in research/stamps/X6_reuse), [C search](../../experiments/x6_reuse.c), [driver](../../experiments/x6_reuse.py), [scorer](../../results/X6/reuse/score.py), raw output results/X6/reuse/main/run0.jsonl and run1.jsonl, [score](../../results/X6/reuse/main/score.json). Background: the frozen finder [x6_switch.c](../../experiments/x6_switch.c) / [x6_switch.py](../../experiments/x6_switch.py) and [its reading](../../results/X6/switch/READING.md); pilot on practice seeds in results/X6/reuse/PILOT_FORECAST.md.

Questions for the reviewer:
1. Does x6_reuse.c's search_mem with usemem = 0 reproduce the frozen finder's procedure (apart from the early stop)? Is the comparison memory vs random memory a fair paired control (same random numbers, same start mix)?
2. Is the early stop at the true account's length correct (could a run stop at a *wrong* account of equal length, or never stop although solved)? Is "solved" scored correctly?
3. Does the scorer implement Q1–Q8 exactly as the protocol words them? Recompute the score independently from the raw output.
4. Is the decision ("whole patterns only") supported? Are the limits complete? In particular: does the memory leak the answer beyond the block pattern; is the "composed" arm a reasonable test of composing pieces; could the partial-transfer failure be an artefact of the implementation?
5. Reproduce a few rows by rerunning the driver for one or two seeds into a scratch directory.
