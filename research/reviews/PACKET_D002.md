# D002 replay request

Finite pilot only, registered 2e84c8d. See research/preregistrations/D002.md, experiments/d002.py,
axiom/transformations/expressions7.py. Assume the intended Python RNG and generated circuits/tables.
|Step|Replay|Expected|
|---|---|---|
|Toy|.venv/bin/python -m pytest -p no:cacheprovider -q tests/test_expressions7.py|2 passed|
|Pilot|OPENBLAS_NUM_THREADS=1 .venv/bin/python -m experiments.d002 to fresh scratch, compare results/D002/run.jsonl excluding *_ns|D001 exact by group 12 12 0 0 0 0, D002 12 5 12 12 12 0. D002 abstains on 12 Latin. P1–6 hit.|

Attack grammar completeness/cost ties, label and suffix leakage, fair baseline (D001 freezes early),
mutant check and held-out reconstruction, and scope of claims. Independently recompute one key
number or table with a distinct method. No timing inference.
