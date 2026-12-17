# X2b · request for independent review (not a verdict)

Claim: [X2b](../experiment_reports/X2b.md). Repo root, `PYTHONPATH=.`, one thread. Queue: start only after the X3/X3b/F010_RELATIONAL review has handed back.

|Item|Command|Expected|
|---|---|---|
|Receipt|`sh scripts/verify_stamp.sh research/preregistrations/X2b.md research/stamps/X2b`|OK|
|Code unchanged since registration|`git diff` of `experiments/x2b_{sym,run,score}.py` from the registration commit|empty|
|Score|`.venv/bin/python -m experiments.x2b_score results/X2b/main`|equals score.json|
|Recount|`.venv/bin/python results/X2b/audit.py`|equals audit.stdout|
|Solver replay|fresh samples, own implementation, 120 and 230 entries, all classes|same pattern|
|Fit replay|one ALIGN and one SCRATCH fit at 40%|same held, or explain|

Attack: (1) is the solver told too much for a fair comparison with ALIGN, and is the report plain about it; (2) SCRATCH strength: tuning, budget, restarts; (3) B7 scored as a miss; (4) "break-even undefined" against any cheaper reading of the data; (5) leakage between body stopping, validity and held entries; (6) body strength (early stop at 1,750–4,000 steps) against X3's 3,000; (7) wording. Author's slip, already fixed: the first draft said every accepted fit held ≥88%; the lowest is 87.1%.
