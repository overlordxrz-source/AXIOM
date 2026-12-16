# AX22 and AX23 · Request for independent review (not a verdict)

Claims under test are exactly the bold sentences, tables and "limits" in [AX22](../experiment_reports/AX22.md) and [AX23](../experiment_reports/AX23.md). Protocols: [AX22](../preregistrations/AX22.md), [AX23](../preregistrations/AX23.md). Assume system CA trust and Torch 2.15.0 CPU.

Run from the repo root, offline, with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=.`. Write only to a scratch directory. Never write to `results/`.

|Dependency|Command|Expected|
|---|---|---|
|Receipts|`sh results/AX22/verify.sh; sh results/AX23/verify.sh`|all OK|
|Closing|`shasum -a 256 -c research/stamps/AX22_manifest.sha256` (and AX23); `sh scripts/verify_stamp.sh research/stamps/AX22_manifest.sha256 research/stamps/AX22_close` (and AX23)|all OK|
|Recounts|`.venv/bin/python results/AX22/audit.py results/AX22/run.json`; same for AX23|equals audit.stdout|
|Full replays|`.venv/bin/python -m experiments.ax22 SCRATCH/ax22.json` (about 60 s); `.venv/bin/python -m experiments.ax23 SCRATCH/ax23.json` (about 95 s, also writes endpoints beside the output)|identical except timing and memory|

Attack: (1) does each runner implement every sentence of its protocol, including generator order, batch balance, warm-up, tie rule, cells, ridge objective; (2) any held-out leak in AX23; (3) is the MAC match real; (4) the exchangeability argument in AX23 limit 2; (5) the claim that F016's whole-output read cost does not separate AX22's arms; (6) whether any sentence claims more than its evidence. Rebuild at least one scoring path and the twin split without the supplied code. Order of commits against outcomes.
