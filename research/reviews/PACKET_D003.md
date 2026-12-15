# D003 independent replay

Claim limited to these implementations and the scalar table entry metric, excluding common parsing.
See registration 8588196, research/preregistrations/D003.md and code 3427465. Assume Python semantics,
NumPy logical indexing and supplied alphabet. Timings exploratory on loaded machine.
|Step|Replay|Expected|
|---|---|---|
|Controls|.venv/bin/python -m pytest -p no:cacheprovider -q tests/test_reuse7.py|2 passed|
|Pilot|OPENBLAS_NUM_THREADS=1 .venv/bin/python -m experiments.d003 to fresh scratch|12 rows equal excluding times|
|Scoring|.venv/bin/python -m scripts.d003_summary|3178 vs ≥45360 setup, 15 each per query, T to L crossover 14; P5 12/12 on original|

Attack setup reads and scalar vs actual CPU, code and payload equality, multiplication and direct law
validity, absorbing output masking and mutants, stronger direct routes or setup reuse and scope.
Recompute independently at least one key count or output. P1–P5 scored as hits pending replay.
