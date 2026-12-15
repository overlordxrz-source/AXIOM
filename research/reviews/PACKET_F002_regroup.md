# Post-hoc F002 scope correction
Claim for the same fixed 1619 parses only. Reorder leaves' subexpressions within maximal equal
gate blocks by commutativity and associativity, no distribution or renaming.
|Step|Command|Expected|
|---|---|---|
|Replay|.venv/bin/python -m experiments.f002_regroup to scratch|results/F002/regroup.jsonl exact, 40/40|
|Witness|independent order or other method|first cost 154 vs 162 over 64|
Attack syntax legality, optimality accounting, coverage, preserved truth and scope. Assume F002
base DP and fair bits. Recompute one count independently. No broad optimality claim.
