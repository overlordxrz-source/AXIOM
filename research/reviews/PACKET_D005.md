# D005 independent review
Finite registered gate 4bcc1aa, research/preregistrations/D005.md. Code 0cb2c60.
|Row|Replay|Expected|
|---|---|---|
|Toy|.venv/bin/python -m pytest -p no:cacheprovider -q tests/test_reuse_terms.py|2 pass|
|Run|OPENBLAS_NUM_THREADS=1 .venv/bin/python -m experiments.d005 into fresh scratch|96 rows matching results/D005/run.jsonl except times|
|Score|.venv/bin/python -m scripts.d005_summary|32 32 0 27 96 16. P3 fails, park scaling.|

Attack input leakage and representativeness, validity of rewriting nested expressions,
CSE and cache fairness, table count vs CPU/retained size, and negative/positive controls.
Recompute one key number independently. Assume D004 table generator, Python semantics and
logical metric. No idle timings or actual RAM claim. No inference to other generators.
