# AX24 · Request for independent review (not a verdict)

Claims: the bold sentence, tables, "What it says" and "Limits" in [AX24](../experiment_reports/AX24.md). Protocol: [AX24](../preregistrations/AX24.md).

From repo root, offline, `PYTHONPATH=. PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1`. Write only to scratch and the one review file.

|Dependency|Command|Expected|
|---|---|---|
|Opening receipts, pinned sources|`sh results/AX24/verify.sh`|OK (4)|
|Closing|`shasum -a 256 -c research/stamps/AX24_manifest.sha256`; `sh scripts/verify_stamp.sh research/stamps/AX24_manifest.sha256 research/stamps/AX24_close`|OK|
|Preflight|`.venv/bin/python results/AX24/test.py`|equals test2.stdout except timing|
|Scores|`.venv/bin/python experiments/ax24_score.py results/AX24`|equals score.json|
|Recount|`.venv/bin/python results/AX24/audit.py`|equals audit.stdout|
|Sample retraining|call `experiments.ax24.train(arch, cell, seed, 4000)` for C and E, seed 2401, both models (about 1–2 min each)|same `final` digest, T95, held as the archive|

Attack: (1) are depends / first order / leap / reads right, by your own computation, and is leap the published definition; (2) do cells of one seed truly share inputs, batches, wiring and initialization; (3) is there another property that separates {I,A,C} from {D,E,G,F} equally well (algebraic degree, output balance, correlation among mixed bits, entropy of the physical distribution, noise sensitivity, mean Fourier degree, margin to a linear or low-degree approximation), and does the report exclude it; (4) the T95 threshold and whether another threshold or bitwise whole-answer endpoint changes P2 or P3; (5) the read-cost conclusion, including the average-read claim; (6) pilot contamination and commit order; (7) wording beyond the evidence.
