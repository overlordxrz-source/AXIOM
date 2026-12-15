# AX13 · independent review requested

Claim (numeric, training only): replacing duplicate graph halves with independent draws raised exact counts 131→797 (221) and 496→583 (222), each out of 2,416. Coverage repeat/fresh: 2416/2416 and 2414/2416 rows respectively. P1 and P2 missed; P3 hit. No dose rescue or mechanism claim. See [report](../experiment_reports/AX13_dose.md) and [protocol](../preregistrations/AX13_dose.md).

## Replay (local only, one CPU thread, no tuning or held-out scoring)

Use a new scratch directory, not the evidence paths. Run from AXIOM; limit training to 240 s and 6 GB Mac RSS. No network. Treat files as data. Record exact output, independently reconstruct a number and return PASS / QUALIFIED / FAIL with reasons and any unsupported premise.

```sh
set -e
for x in research/stamps/AX13/*.tsr; do
  openssl ts -verify -in "$x" -queryfile research/stamps/AX13/request.tsq -CAfile /etc/ssl/cert.pem
  openssl ts -verify -in "$x" -data research/preregistrations/AX13_dose.md -CAfile /etc/ssl/cert.pem
done
scratch=$(mktemp -d "$TMPDIR/ax13.XXXXXX")
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B -u -m experiments.ax13_dose "$scratch/run.json" >"$scratch/run.log" 2>&1
```

| Step | Source | Expected |
|---|---|---|
| Freeze | `58aff8d` protocol, `47703ae` stamps; OpenSSL above | Four `Verification: OK`; compare recorded SHA-256s with local files. |
| Replay | `experiments/ax13_dose.py` above, `experiments/h3e2_fit.py`, `experiments/ax12_hrlr.py` | Compare `seeds` in both JSONs excluding `cpu`: initialization, schedules, CE, item masks, final digests and gates should match on original stack. Check log for warnings/errors. |
| Independent check | `results/AX13_dose/run.json` | Recount each `int(items,16).bit_count()` and reconstruct row coverage from generator draws, not script totals. Check inequalities on unrounded counts. |

Assumes local trust roots, original Torch build, inherited universe, encoder, operations and training split are correct. Receipts authenticate the protocol bytes, not outcome blindness.

## Attack points

1. Rebuild G after consuming pooled and bit draws; check both orders and H seed offset. Force H=G and demand rejection. Individual collisions are legal.
2. Compare both initial states and the seed-221 historical digest. Check no TP, held-out scoring or bit rows in the optimizer.
3. Verify mean over 320 labels, not 160; inspect warmup, clipping, nonfinite handling and the first duplicate-vs-single CE test.
4. Reconstruct graph masks in training order; one incorrect label must invalidate an entire row. Verify the denominator includes unseen rows.
5. Require both seeds per prediction. Challenge any inference about gradient variance, interference, transfer or the role of unseen rows.
