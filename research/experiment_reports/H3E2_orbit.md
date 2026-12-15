# H3-E2 · Structural factorial: baseline failed to fit

[Protocol](../preregistrations/AX6.md) · [design attacks](../reviews/DESIGN_orbit.md)
· [raw evidence](../../results/H3E2_orbit/run.jsonl) · [independent replay](../reviews/REVIEW_orbit.md)

**P1 failed.** Free-scale prediction-off training macro exact was 34.39%,
below 70%. The floor condition did not fire. Under the frozen rule all
remaining comparisons are descriptive, not architecture tests that passed
or failed. No accuracy-driven retry. No change to H3-R.

At `98eb592`, three initializations × six cells × 1,200 updates,
two checkpoints each. Equal-domain validation means at 1,200 (% exact):

| Scale | Prediction | Bits | Graphs | Macro | Update CPU seconds, all seeds |
|---|---|---:|---:|---:|---:|
| Free | Off | 3.33 | 37.82 | 20.58 | 218.562 |
| Free | Full | 0 | 0 | 0 | 218.777 |
| Free | Detached | 2.08 | 0.36 | 1.22 | 218.097 |
| Fixed | Off | 0.42 | 46.47 | 23.44 | 218.038 |
| Fixed | Full | 0 | 0 | 0 | 218.284 |
| Fixed | Detached | 1.67 | 13.73 | 7.70 | 218.158 |

Full minus off lost 20.58 and 23.44 points, respectively. Detaching
the source added 1.22 and 7.70 points over full. Fixed minus free was
+2.87 off, zero full, +6.48 detached. The +6.48 interaction was opposite
the forecast in all seeds; with both full cells at zero it is just the
detached scale difference. Only P2's numerical threshold was reached.
No detached variant recovered its off baseline. See review for paired
seed values. Global clipping can alter supervised gradients indirectly.

**What is independent?** Held-out bit weights 2/3 and graph edge counts
4/6 cannot be reached by relabeling training states. Every input, answer
and prediction target stayed on its side. 2,464 train and 1,760 validation
rows; repeated operations on a state are not independent samples. No test
draw. The small model, surfaces, task mix and budget changed from sizing;
the score drop cannot be attributed to removing overlap alone.

**Controls and resources.** Missing cell, changed batch, overlapping row,
substituted target, altered answer and invalid endpoint controls rejected.
The design review's sandbox denied `ps`; before launch the main session
tested `monitor` with `ps` permitted, a CPU-loop dummy and .3 s limit.
Observed `78794 0.0 320`, `deadline`, `exit -9`, `deadline PASS`.
This is a retrospective transcript note, not independent launch evidence.
Training ended normally, zero stderr, sampled peak 333136 KiB, update CPU
spread <0.34% of the minimum. Replay `.venv/bin/python -m scripts.orbit_score`.

**Next gate.** Bits were 48/2464 training rows but half the endpoint.
Do not assume imbalance caused failure. On training data only, compare
pooled and domain-balanced batches with prediction off and measure fit
separately by domain. Require both to fit before proposing a new factorial;
reserve fresh structural groups for confirmation. Keep this split as
development evidence. No held-out tuning or declaration of transfer.
