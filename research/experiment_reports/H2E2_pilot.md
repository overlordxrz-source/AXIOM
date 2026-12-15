# H2-E2 pilot · 2026-12-15 · [independent agent review](../reviews/REVIEW_AX6.md)

**Transfer T failed; deletion mechanism M passed.** The learned judge
identified useful modules, but fixed ablation also did. Learning a mixture
did not establish improvement over fixed ablation on unseen mechanisms.
This is a one-shot linear subset pilot, not B5 or a retest of H2-E1v2.

[Frozen protocol](../preregistrations/H2E2_pilot.md) and
[code](../../experiments/h2e2_pilot.py) committed together at `bbaaabb`
before the single execution. [Raw and summary JSON](../../results/H2E2_pilot/run.json)
contains 24 separate meta-fits, 384 training episodes total and 192 test
episodes. No post-outcome tuning. Intervals are nominal paired 95% t
intervals across 24 seed blocks, not across families.

| Query MSE (lower better) | Mux | Majority |
|---|---:|---:|
| No pruning | .86131 | .70369 |
| Random three | .96557 | .93804 |
| Fixed probe ablation | .68604 | .78517 |
| Magnitude | .77429 | .86098 |
| Learned | .67962 | .78700 |
| Oracle three | .52924 | .60547 |

T (fixed minus learned): mux +.00642 [−.00531, .01815], inconclusive;
majority −.00183 [−.01034, .00669], opposite sample direction, not
established harm. Full beats learned on majority descriptively. The
oracle sees query labels and enumerates 56 triples, not a deployable rule.

M (delete learned rather than random three): mux +.27206 [.19211, .35201],
majority +.14044 [.09515, .18574]. Corresponding fixed effects +.26351
[.17985, .34717] and +.14041 [.09496, .18585]. Both rankings use the same
checkpoint. In 16/24 blocks the learned weight was exactly fixed; six
chose a=1, two a=2. M cannot attribute usefulness to meta-learning.
Forecasts: M pass (.85) hit; T pass (.35) did not occur.

Costs: 158.085 ms CPU for all meta-fits, including generation. Each
training episode fits 128 sample-slope terms and computes 96 probe and
288 query module outputs. Scoring sums 768 probe contributions (full +
eight deletions), then 540 query contributions across five rankings.
Across 192 deployments fixed ranking took 21.839 ms CPU and learned
22.125 ms, excluding common fit and evaluation. Both pay 96 probe outputs,
768 contributions and one eight-way sort per episode; nonzero a also
mixes eight scores. Including all training gives 180.210 ms learned vs
21.839 ms fixed at this reuse level. Timings are noisy, not a speed test.
Random and full need no probes; magnitude uses slopes only. Retained
prediction costs three contributions vs eight full.

Limits: the split separates target laws, not input spaces or module
dictionaries. All use the same cube; signed majority and mux share
linear components with training. Local labeled fit and probe data are
available on each new task. Unrepresented interactions, small supports,
discrete scores with index tie-breaking and few changed policies limit
inference. This tests neither zero-shot transfer nor learned topology.

Python 3.14.7, exit 0, zero warnings/errors; 0.564 s before serialization,
17.14 MiB peak RSS sampled before serialization. Planted recovery passed,
wrong triple incurred 4096 scaled SSE instead of zero, weight/tie and
ranking checks passed, all splits unique within episode, oracle bounds
and direct correlation checks passed. Replay `python3 -B experiments/h2e2_pilot.py`
to stdout only. Compare records, gates and summaries excluding timing,
memory and environment. For review, independently reconstruct the
episode partitions and paired differences; `sse256` divides by 9216
for test MSE. Training costs are summed across 16 queries of 36 rows each.
