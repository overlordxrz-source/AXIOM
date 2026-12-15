# H2-E2 → E3 · work order, not a registration

The [timing audit](experiment_reports/H2_timing.md) and [pilot](experiment_reports/H2E2_pilot.md)
separate three payoffs: predicting damage from deletion, improving future
performance by intervening, and recovering the cost of learning a judge.
Do not reward fragility by treating the first as the second.

**E2 architecture bridge.** Before paying for a full grid, implement a
replayable checkpoint fork with exact optimizer state, minibatch stream,
module identities and RNG state. Check two untouched continuations agree;
reject a swapped checkpoint or mismatched stream. Keep B5 unchanged as
historical comparator. Within each matched-rate arm log the top pair at
both 11,250 and 15,000, and compare immediate and delayed ablation of
both choices, at the same weights within each timestamp. Record module
lineage: the same slot after regrowth is not the same learned module.
Separate hyperparameter tuning from the matched-rate causal comparison.

**Target for a learned estimator.** At a fork compare loss after H further
updates under action a against the untouched fork, on independent structural
groups. Actions include no change, random, fixed-rule and learned choices;
factor regrowth and consolidation separately. Train on paired *future*
loss differences, not final ablation ranks. Include the null action in
the learned choice set. Fit a local-score baseline and a pair-aware model
with the same feature budget. For pairs measure
G(i,j)−G(i)−G(j)+G(none) on matched forks; predict additivity as the
null. Interaction alone is not a transfer win.

**Data firewall.** Preassign whole mechanisms to meta-fit, design validation
and never-inspected evaluation; the pilot's two evaluated families are now
development data. Keep base-model fit, intervention probes and scoring
orbits disjoint within each episode. Audit canonical structure, not just
serialized rows. Pair seeds within family. Do not pretend many seeds
give many independent mechanisms. Register effect thresholds, horizon,
budget and a held-family minimum before seeing new outcomes.

**E3 gate.** Only if E2 beats both fixed and no-change on fresh families
after matched deployment and explicit training/probing charges, try one
additional level: learn which estimator update rule to use. Freeze levels
below it, compare with equally budgeted fixed update and random search,
reserve new outer families, and include all failed candidate evaluations.
Stop if the outer improvement fails the registered minimum, or if costs
cannot be recovered within the registered reuse horizon. No unbounded
self-modification. F009 motivates charging reuse, not a prediction that
these networks follow its oracle law.
