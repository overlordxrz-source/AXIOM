# Independent replay request

On OPS-1 seeds 11–16, fixed lr .001, failure means validation exact below .90 at step 8000. Full-weight prediction impairs learning. Lower weight and detachment clear the count threshold. Cause unresolved.

| Step | Source and replay | Expected |
|---|---|---|
| Grid and N1 | .venv/bin/python scripts/h3e1b_score.py | failures 0 5 0 0 3 6 6 0, four N1 hits |
| B scoring | compare results/H3E1b/summary.json against raw JSONL using independent code and research/preregistrations/H3E1b.md | B1 B2 B5 hit only, early cosine +.09095 |

Assume logs reflect training. No retraining. Attack missing or duplicate rows, provenance across git commits, actual detach path, threshold and growth arithmetic, and whether causal attribution or generalisation follows. Check C3 exploratory means .85967 and .73712.
