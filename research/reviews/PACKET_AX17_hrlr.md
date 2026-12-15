# Independent review requested · AX17 HRLR

Claim: on these two development seeds only, changing the graph rendering met all three registered training gates. No claim of generalization, exact symmetry, speed, or isolated length effect. [Report](../experiment_reports/AX17_hrlr.md). Use the signed protocol at edc2bdb and baseline 4552a54. Assumes the local torch/CPU stack and OPS-1 semantics; timestamp verification does not certify the implementation.

From root, use a new scratch directory `s=$(mktemp -d "$TMPDIR/ax17-hrlr.XXXXXX")`; `d=results/AX17_hrlr`. Export `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1`. No outbound actions, edits to existing files, commits or checkout. One thread, 300 s and 6 GB limit, at most two heavy jobs machine-wide. Save stdout/stderr to scratch. No tuning or retries on outcomes.

| Dependency | Command | Expect |
|---|---|---|
| Protocol | `sh scripts/verify_stamp.sh research/preregistrations/AX17.md research/stamps/AX17` | four OKs |
| Stored predictions | `.venv/bin/python $d/audit.py $d/run.json` | all assertions pass; compare `$d/audit.stdout` |
| Replay | `.venv/bin/python -u -m experiments.ax17_hrlr "$s/replay.json"` | exact counts 1248,2312,494,2338; P1–3 true |
| Replay recount | `.venv/bin/python $d/audit.py "$s/replay.json"` | compare all counts, both schedules, initial/final digests, predictions and masks with original, excluding timing/RSS |

Attack points:
1. Trace `training`, e1 shuffles, excluded weights 4/6 and graph offset; check fresh G,H generator order and seed+10000.
2. Trace `Matched`, `run_iter`, `logits_of`, `loss_of`: only `st` changes. Rule out operation or target leakage and truncation. Verify target permutation direction on rotations.
3. Reconstruct pairs independently, including weight five. Confirm no repeats, mismatched map rejection, correct label complements and invalid-class handling.
4. Independently recompute at least one endpoint from raw predictions without the supplied audit. Distinguish complementary-but-wrong from both correct. Test constant and one-sided corruptions.
5. Recompute integer thresholds for both seeds and check matched initial parameters, update counts, optimizer and finite checks. Look for confounded interpretations.

Record PASS/FAIL/PARTIAL/NOT RUN per row and attack with evidence, unsupported premises and overall verdict; return to coordinator before propagation.
