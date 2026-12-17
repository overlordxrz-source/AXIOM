# X3, X3b and F010_RELATIONAL · request for independent review (not a verdict)

Claims: [X3](../experiment_reports/X3.md), [X3b](../experiment_reports/X3b.md), [F010_RELATIONAL](../foundations/H1/F010_RELATIONAL.md). Repo root, `PYTHONPATH=.`, one thread.

|Item|Command|Expected|
|---|---|---|
|Receipts|`sh scripts/verify_stamp.sh research/preregistrations/N.md research/stamps/N` for X3, X3b, F010h|OK|
|Code hashes|sha256 of the files named at the end of X3.md and X3b.md|match|
|Scores|`.venv/bin/python -m experiments.x3_run score results/X3/main`; `… x3b_run score results/X3b/main`|equal score.json|
|Recounts|`results/X3/audit.py`, `results/X3b/audit.py`|equal audit.stdout|
|Body replay|retrain X3 seed 3302 and X3b seed 3410 with the runner's lines; compare digest, held, Q|equal|
|Fit replay|X3b body 3410 (saved) on two targets|same held, val, curve|
|F010h|`.venv/bin/python experiments/f010h.py`|equals run.json|

Attack: (1) X3: is the kill fair, given one split per body? (2) X3b: held data leakage into selection; the variance decomposition and its uncertainty; is 2.7 times the right cost; (3) **the restart rival**: exploratory, one typical body (say 3401 or 3408) with nine embedding initialisations on two targets, same selection rule, against the library; (4) F010_RELATIONAL: every step, the encoder class (any function of k chosen prices; may the *choice* of which prices depend on the prices?), part 3, the limit, the 13/6 and 2.31 entries; (5) wording.
X2b's neural run is in progress in results/X2b; do not read or disturb it.
