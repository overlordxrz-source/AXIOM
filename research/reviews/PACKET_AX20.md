# AX20 · Request for independent review (not a verdict)

Claim: on AX17 training seeds 8221/8222, input-only parity recoding lowered fit by 28.60/17.72 points, not ≥30. P1 missed both; P3 missed 8222; P2 and P4 passed both. See [protocol](../preregistrations/AX20.md), [report](../experiment_reports/AX20.md), [runner](../../experiments/ax20.py). Assume system CA trust, compatible Torch 2.15.0 CPU, AX17 trainer/data. No claim of blindness or transfer.

From root, offline, no retraining or evidence edits. Use scratch for outputs. Set `export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONPATH=.` and `d=results/AX20`.

|Dependency|Command|Expected|
|---|---|---|
|AX20 / AX17|`sh "$d/verify.sh"`|8 verification OK, 14 manifest entries OK|
|Failed preflight|`diff -u "$d/ax20.py" "$d/attempt2/ax20.py"`|exit 1, manifest variable rename only; inspect root run.stderr, empty seeds and exit 1|
|Completed source|`cmp experiments/ax20.py "$d/attempt2/ax20.py"`|exit 0|
|Transform and boundaries|`.venv/bin/python "$d/test.py"`|604 states, 2416 identities, corrupt target rejected|
|Saved bytes|`.venv/bin/python "$d/audit.py" "$d/attempt2/run.json"`|compare audit.stdout; B 1621/1910, C 2366/2386; F/T/F/T|

Reconstruct at least one seed without the supplied audit. Challenge parity decoding on invalid rows, complementary-but-wrong predictions, pair indexing and both-seed thresholds. Recompute initialization and fresh schedule hashes; check what the trainer actually consumes. Distinguish mapped identity from actual C batches and check that no outcome preceded the preflight fix. Identify dependencies outside manifest coverage. Return replay evidence, discrepancies, unsupported premises and a scoped verdict.
