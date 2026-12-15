# D004 independent review request

Finite metric only under registration 57e3c4d. See research/preregistrations/D004.md, code 6fe3586.
Assume generated tables and metric excluding dispatch, bookkeeping and runtime.
|Step|Command|Expected|
|---|---|---|
|Toy|.venv/bin/python -m pytest -p no:cacheprovider -q tests/test_rewrite7.py|2 pass|
|Pilot|OPENBLAS_NUM_THREADS=1 .venv/bin/python -m experiments.d004 into scratch|48 lines match results/D004/run.jsonl|
|Scoring|.venv/bin/python -m scripts.d004_summary|P1–6 counts 32 8 8 32 16 8. Wins minimum and triple only.|

Attack enumeration and sample/validation, costs and D002 lower bound, hand baseline fairness,
corrupted min witness and exactness, representativeness and alternative cache + projection.
Independent key recomputation requested. Also consider this post-hoc idea: while building the 980-read
cache compare outputs to leaves and emit projections for free under this metric. At 256 rounds
this should tie or beat the miner for all 32 clean tables. Is this reasoning valid?
