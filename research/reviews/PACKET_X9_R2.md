# Review packet: X9-R2, amortised inference (2026-12-19)
Read: `results/X9/READING.md` (section X9-R2 only), `experiments/x9/amortise.py`, `score_amort.py`, `retime_amort.py`, `johnson_in_universe.py`, raw `results/X9/amortise_*.jsonl`. Forecasts were committed in 451ce8a; parallel training in 6bc45d1; scorer in 92b5529; raw in 827f325.

Claims to attack:
1. The table and the per-seed differences (recompute with your own code from the raw files).
2. No leak: question and evidence order, constant rules, near-copies of test rules or of Johnson/Weitzman/rework in the training pool (including role swaps and reversed sign).
3. Fairness: is the network handicapped (size, steps, input form) or are the votes or hand-made arms favoured? Would a cheap change reverse E1, or the "stored rules beat the network" claim?
4. "More experience barely helped": real, or a training-budget artifact?
5. "On Johnson, outside its grammar, it loses to plain logarithms", and the Weitzman and rework figures.
6. Cost: is 20,441 to 26,461 problems a fair restatement of E7, and is the not-like-for-like warning enough?
7. Does the H3-See paragraph claim more than was shown?
