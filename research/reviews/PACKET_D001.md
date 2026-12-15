# D001 review packet

Claim limited to these 36 generated tables and 144 circuits in a supplied family. See registration
research/preregistrations/D001.md and registry at 417df6b. Assume Python random, mod 7 and generator.
|Step|Replay|Expected|
|---|---|---|
|Toy|.venv/bin/python -m pytest -p no:cacheprovider -q tests/test_affine7.py|1 pass|
|Pilot|.venv/bin/python -m experiments.d001 into scratch, compare results/D001/run.jsonl|0,35,36 unique by 4,8,12. fixed 1, bug 36. counts 34 zero,79 one,29 seven,2 forty-nine|
Attack gauge completeness, prefix leakage, full validation vs mutant, rank count vs direct enumeration,
and whether scope supports discovery. Recompute uniqueness by different method at least one seed.
