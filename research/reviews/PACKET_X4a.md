# X4a · request for independent review (not a verdict)

Claim: [X4a](../experiment_reports/X4a.md). Repo root, `PYTHONPATH=.`, one thread.

|Item|Command|Expected|
|---|---|---|
|Receipt|`sh scripts/verify_stamp.sh research/preregistrations/X4a.md research/stamps/X4a`|OK|
|Code hashes|end of X4a.md|match|
|Score|`.venv/bin/python -m experiments.x4a_run score results/X4a/main`|equals score.json|
|Recount|`.venv/bin/python results/X4a/audit.py`|equals audit.stdout|
|Body replay|rotor 4102 and mid 4307 from seed|same digest|
|Map|`.venv/bin/python results/X4a/explore_map.py`|equals explore_map.stdout|

Attack: (1) **circle rival**: exploratory, train wheel bodies on a wrong law with the same states and sensors (for example u−v) and align them to Z48; does addition matter or only circularity; (2) were the midpoint and line controls handicapped: sensor range, training length, body scale, optimisation at the target; (3) any route by which target or modulus information reaches a source body; (4) the mirror-excluded measure; (5) the frequency reading: is "coprime succeeds, others fail" real or circular, and do restarts fix failures (body 4104, nine initialisations); (6) two targets, shared initialisation: how independent are the eight bodies; (7) wording.
