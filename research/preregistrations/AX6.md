# AX6 · separate tests, 2026-12-15

Prior art: F005 excludes a constant ratio, not arbitrary rankings. H2-E1
review already saw the final-ranking contrast. H3E2 sizing reused inputs.
The following designs address different questions and have no pooled score.

**F006.** Predict (.95) crossing of the F005 witness with a fair bit
costing 4 at normalized price 8, q=1/100 vs 99/100. Check via full exact
DP, including a cheaper and dearer price, and a deliberate wrong cutoff.
Stop if roots disagree with the theory. No claim of priority.

**H2 timing audit** (exploratory, inherited outcomes known). Pair all ten
seeds. Decompose R2 contrast into changing B5's marked set to its final
ranking and residual final-vs-final contrast. Predict (.65) at least six
changed pairs and (.6) mean penalty on changed pairs. Check set equality
implies equal drop; reject altered identical-set drop. Report individual
differences, paired intervals and sensitivity to deleting a seed. No timing
causality: we cannot recover B0's earlier choices or counterfactual training.

**H3-E2 structural factorial, diagnostic only.** Replace random row splitting
with exhaustive disjoint permutation orbits: hold out graph edge counts 4,6
and bit weights 2,3 for validation, all other counts train. No arrays
(one orbit), no test draw. One e1 view and one operation per row, all
four operations for every state, generation seed 214. Audit source, target,
answer and tokens; inject validation into train and require rejection.
These are held-out structures, not new operators, independent row samples
or unseen domains. No claim that the earlier pilots never saw such states.

H only, d32, K10, two encoder layers, ff64. Batch 32 uniform over pooled
training rows, seeds 221–223, AdamW .001, inherited weight decay, linear
warmup 150, clip 1, 1200 updates. Scale free/fixed × prediction off/full/
source-detached (weight 0/1/1). Always compute both branches including
backprop through zero gates, same initialization, batches, optimizer schedule,
same dense arithmetic graph. Report CPU time, not a latency match. Target
always stop-gradient. Require first-batch encoder gradient control.

Primary: equal-domain mean exact at 1200, report each seed/domain, train
fit and intermediate 600 descriptively. Effects: full−off, detached−full,
fixed−free and difference of detachment effects (fixed minus free).
P1 (.7) free-off mean training macro ≥.70; P2 (.6) free-full loses
≥.03 validation vs free-off; P3 (.6) free-detached gains ≥.03 over
free-full; P4 (.5) fixed-full gains ≥.03 over free-full; P5 (.5)
interaction ≤−.03. If P1 misses or both domains of all cells average
below .05 validation, P2–5 descriptive only. No statistical confirmation
with three seeds. No stopping on accuracy or tuning on validation.
One process, ≤4 threads, 6 GiB sampled RSS, 3600 s hard cap, project
from first 30 matched steps and abort above cap. Stop on nonfinite,
control failure or missing cells; no automatic retries. Design review
before training. Preserve all outputs.
