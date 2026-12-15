# H2-E2 matched forks · MEASURED, exploratory, [independently replayed](../reviews/REVIEW_H2E2_forks.md)

**Both registered gates failed.** On max, none of the single or pair deletions beat leaving the model alone on any seed, even with hindsight. On signed L1, pruning sometimes helped but random deletion also improved the mean. Do not promote, tune or proceed to E3. This linear proxy does not test B5 or explain its historical timing gap.

[Freeze](../preregistrations/H2E2_forks.md) · [runner](../../experiments/h2e2_forks.py) · [raw checkpoints and results](../../results/H2E2_forks/run.json) · [review instructions](../reviews/PACKET_H2E2_forks.md). Correction: protocol and evidence committed together in 65774ba. Freeze chronology and reported absence of tuning cannot be independently verified. One fit on two laws, one design law (untouched MSE 5.59e−23), two held laws; six paired seeds each, not twelve independent laws.

|Score MSE after 3750 updates|Max|Signed L1|
|---|---:|---:|
|Untouched|.004959|.254632|
|Random pair|.086776|.205476|
|Fixed pair|.016882|.202795|
|Local learned|.004959|.201761|
|Pair-aware learned|.037498|.194551|
|Fixed reset and relearn|.004958|.254630|
|Consolidate only|.005085|.254421|
|Fixed prune + consolidate|.017011|.206666|
|Fixed reset + consolidate|.005084|.254070|

Paired gains (reference minus policy), nominal 95% intervals over seeds:

|Contrast|Max|Signed L1|
|---|---|---|
|None − pair-aware|−.03254 [−.07082,.00574]|+.06008 [−.02569,.14585]|
|Fixed − pair-aware|−.02062 [−.05435,.01312]|+.00824 [−.00239,.01888]|
|None − fixed|−.01192 [−.01699,−.00685]|+.05184 [−.02388,.12756]|

Max contradicts all three strict directions by registered mean sign; only fixed vs none excludes zero. Signed L1 inconclusive on all three. Forecasts of primary failure (.85) and fixed failure (.8) both hit. No population inference or simultaneous coverage.

## What failed

* Both meta-fit laws are exactly representable. Best observed improvement over none across all fit arms was only 4.21e−21 or less. The estimator had effectively no positive examples of useful pruning. That is a training-support problem, not a proof that judging cannot work. On max the local rule abstained six times; the pair model abstained three times and otherwise removed the constant with a square. Fixed always dropped both squares. With no observed headroom, abstention was the best available deletion policy.
* Signed L1 hindsight best mean gain .07823 (score-label oracle, not deployable); fixed and pair-aware each improved five of six seeds. Fixed’s immediate deletion changed loss by −.01600 on average vs −.05184 after adaptation. Resetting those same slots instead mostly erased that benefit. On max the corresponding changes were +.04535 and +.01192. The mean absolute nonadditivity of future gains was .02526 and .06718 respectively; it does not imply that the fitted interaction feature transfers.
* Correction: product seeds 201 and 205 also changed pairs. Among held laws, top-damage pairs were stable except signed L1 seed 204: (1,2)→(2,3), zero-based. Immediate damage at 11250 was 1.19730 vs 1.20225 and delayed deletion at 15000 was 1.21137 vs 1.21877 for those two choices. The late choice at early weights is retrospective only. This is not the loss from continuing with a deleted pair. `timing` rows are timestamps, columns early, late and fixed. No topology changes on the reference path. Generation −1 absent, 0 original, 1 reset; regrowth here relearns the same feature, not a newly sampled representation.

## Accounting and controls

All arms use dense six-slot computation. Across 12 deployments per policy: 135000 shared prefix and 45000 continuation minibatches (four rows each); no probes needed for none/random, 1008 probe predictions for fixed or local (full + six), 3168 for pair-aware (also 15 pairs). Both learned rules score 22 four-feature vectors per deployment. Local features can be computed without joint probes; the shared research harness actually computes both views. Charge the full additional 12-episode meta-fit: 135000 prefix and 1215000 fork updates including diagnostics, 6336 probe predictions at two clocks, 7128 final score predictions plus two 22-action score sweeps per episode for timing, 264 targets including zero nulls, two ridge solves. Measured .713 CPU s including auxiliary arms, or .713/12 per deployment before deployment cost. Design and evaluation forks are additional research overhead. No savings or net-win claim.

Single thread Python 3.12.11 NumPy 2.2.6, 2.950 CPU s before serialization; exit 0, empty stderr (0 warnings/errors). Initial synthetic test exposed three matmul warnings despite finite inputs and zero discrepancy vs einsum; switched to explicit contractions before outcomes, warnings fatal. Seven checks true, including altered momentum and one corrupted batch rejected, known immediate damage/recovery and mask/lineage. Duplicate untouched weights and momentum identical on all 30 episodes; signed-swap orbit keys unique within each, not across laws. Additional post-run same-size sensitivity control in review packet. Next development constraint: require actual beneficial and harmful training targets before testing a new estimator; do not reuse these held laws as fresh evidence.
