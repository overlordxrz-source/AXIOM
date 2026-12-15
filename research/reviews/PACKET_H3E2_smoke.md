# Engineering-only review
Registration 9d53cf9, code 1918262. No performance claims.
|Row|Replay|Expected|
|---|---|---|
|Controls and 12 cells|OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python -m experiments.h3e2_smoke in fresh scratch stdout|12 rows, 45 eligible, 4 steps, largest fixed RMS error <2e−7|
|Gradient check|parse results/H3E2_smoke/run.jsonl independently|zero TP-only encoder norms detached; positive attached and all active transition norms positive|
Attack training-only splits, matched initialization, scale vs denominator bound, detach gradient path, and
whether any generalization follows. Recompute one key result. Report weak premises. No big model training.
