# X2 · request for independent review (not a verdict)

Claims: [X2 report](../experiment_reports/X2.md). Protocol: [X2](../preregistrations/X2.md).

|Item|Command (repo root, PYTHONPATH=.)|Expected|
|---|---|---|
|Receipts|`sh scripts/verify_stamp.sh research/preregistrations/X2.md research/stamps/X2`|OK (4)|
|Frozen code unchanged|`git diff e052f75 HEAD -- experiments/x2_run.py experiments/x2_score.py experiments/x2_groups.py`|empty|
|Score|`.venv/bin/python -m experiments.x2_score results/X2/main`|equals score.json|
|Second count|`.venv/bin/python results/X2/audit.py`|equals audit.stdout|
|Body retraining|`experiments.x2_run.body(3101, FRESH_SCRATCH_FOLDER)`; never pass results/X2/main, because an existing checkpoint would be loaded instead of trained|digest in part0.jsonl|
|Sample refits|`experiments.x2_run.run((seed, table, frac, arm), FOLDER_WITH_YOUR_BODY)`: ALIGN Z48 .3, ALIGN Z4xZ12 .3, RANDOM Z48 .3, ALIGN D24 .3 for seed 3101|same held, val, step|

Attack: (1) the optimizer-reset flaw: measure its effect on one SCRATCH or FT fit and on one ALIGN fit, as your own exploratory run; (2) the symmetry-shortcut explanation: measure accuracy on held entries whose mirror was NOT observed; (3) is "trained body carries something reusable" supported against a better control (e.g. a body trained on a non-group table); (4) protocol against code, deviations; (5) cost statements; (6) overclaims.
X2b is running in results/X2b; do not read, judge or disturb it.
