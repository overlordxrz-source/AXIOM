# AX19 · independent review requested, not a verdict

Claim: on two known AX17 training seeds, shared-list missed P1 on both; scrambled met P2–P4 on both. Training fit only. See [protocol](../preregistrations/AX19.md), [report](../experiment_reports/AX19.md), [runner](../../experiments/ax19.py). Assume local CA trust, AX17 dataset and reviewed trainer, compatible Torch 2.15.0 CPU environment. No claim of blindness.

From repository root, offline, one thread. Do not retrain without separate authorization. Never overwrite evidence. Set `export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONPATH=.` and `d=results/AX19`.

| Dependency | Read-only replay | Expected |
|---|---|---|
| Signed inputs | `sh "$d/verify.sh"` | 8 verification OK, 14 manifest OK |
| Source | `cmp experiments/ax19.py "$d/ax19.py"` | exit 0 |
| Render and thresholds | `.venv/bin/python "$d/test.py"` | 2416 identities, 604 sequences each; both rejects at 4; tests pass |
| Saved predictions | `.venv/bin/python "$d/audit.py" "$d/run.json"` | compare `audit.stdout`; new exact 802/2389 and 592/2337; F/T/T/T |

Attack points:

1. Verify committed input bytes and receipts separately. Check manifest coverage versus unpinned dependencies at 8b3b69d and 39789eb.
2. Rebuild `s` grouping by graph key, not row offsets. Check operation labels, list lengths, padding and permutation direction with non-invariant graphs.
3. Reconstruct seed initialization and schedule hashes without training; inspect trainer for hidden changes or parameter sharing. Compare both AX17 arms.
4. Independently recount at least one seed from raw prediction bytes without the supplied scorer or audit. Attack pair partition, invalid values, and complementary but wrong outputs.
5. Check exact unrounded thresholds, both-seed conjunction and denominators. Challenge any inference beyond these specific surfaces, coordinate mapping and training rows.

Record exact replay lines, discrepancies, unsupported premises and a scoped verdict. The audit adapts AX17’s recount; it is not independent review.
