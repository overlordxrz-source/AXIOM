# AX12 · HRLR training only — removing bit gradients did not restore graph fit

Numeric, seed 221, [independently replayed](../reviews/REVIEW_AX12_hrlr.md). Removing bit gradients at fixed denominator lost 85 correct graphs and gained 72. This trajectory contrast includes optimizer and clipping effects. [Frozen protocol](../preregistrations/AX12.md) · [raw masks and hashes](../../results/AX12_hrlr/run.json) · [run log](../../results/AX12_hrlr/run.log) · [replay packet](../reviews/PACKET_AX12_hrlr.md).

| Loss / nonpadding labels per step | Whole graphs / 2,416 | Whole bits / 48 | Update CPU s |
|---|---:|---:|---:|
| Joint / 240 | 102 (4.22%) | 47 (97.92%) | 14.46 |
| Graph only / 240 | 89 (3.68%) | 0 (0%) | 15.95 |
| Graph only / 160 | 129 (5.34%) | 4 (8.33%) | 15.91 |

- P1 (.65), graph only / 240 below 70%: **hit**, 3.68%.
- P2 (.55), graph only / 240 ahead of joint by at least 10 percentage points: **miss**, −0.54 points. No registered evidence of a net adverse bit update effect on this run.
- P3 (.75), absolute graph-only gap below 10 points: **hit**, 1.66 points.

Both graph-only arms fell below 70%. Limited graph exposure remains plausible, not proved sufficient. Accuracy does not identify representational interference or its absence. Localizing effects would require shared versus separate pathway controls and paired gradient tests. No transfer or generalization claim.

Prior art: [H3E2_fit](H3E2_fit.md) changed sampling. Here all arms replay its balanced batches, including 16 bit and 16 graph rows per update (19,200 draws each domain). Only the supervised CE changes. Same initialization, free-scale HRLR, TP loss off, 1,200 AdamW updates, weight decay .01, learning rate .001 × min(1, step/150), norm clip 1. Training rows only; the inherited generator enumerates skipped states to maintain surface RNG, without scoring held-out examples. No tuning or retries.

DigiCert verification against AX12.md returned `Verification: OK` before training (archive `98626a3`); the script hashes the response bytes into `digicert_tsr_sha256`. Joint counts, packed item mask and final parameter digest matched the historical balanced run. Full batch digest matched and ordered graph draws agreed across arms. On every step the joint CE agreed with the sum of separate terms divided by 240 (maximum absolute error 5.96e−7); graph losses matched graph terms over the chosen denominator. Bit logit gradients were zero only in graph-only arms; graph gradients were nonzero throughout. Oracle and corrupted predictions scored [48, 2416] and [0, 0]. A uniform-logit toy checked loss scaling and gradient masking; separate mask recount and forecast recomputation agreed.

One CPU job, one thread, PyTorch 2.15.0. Training plus scoring 50.12 s (240 s cap), peak RSS 362,201,088 bytes. Exit 0; zero warning/error lines. Command from repo root (evidence path now occupied; use packet for scratch replay):

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -B -m experiments.ax12_hrlr results/AX12_hrlr/run.json > results/AX12_hrlr/run.log 2>&1
```
