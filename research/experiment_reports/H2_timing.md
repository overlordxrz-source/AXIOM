# H2-E1 v2 · Is the reversal just stale selection?

Exploratory follow-up, not independent confirmation. The original review
already reported the matched final contrast. [Plan](../preregistrations/AX6.md),
[code](../../experiments/ax6.py), [paired data](../../results/AX6/run.jsonl).

Within each seed let D be accuracy drop from deleting a selected pair minus
mean drop from ten random pairs. At the same final weights:

    registered = [D5(last consolidated) − D5(final top)]
               + [D5(final top) − D0(final top)].

In percentage points, nominal paired 95% t intervals across ten seeds:
−6.47 [−12.24,−0.69] = −1.79 [−3.55,−0.04] plus −4.67
[−10.72,+1.37] (rounded means; intervals do not add). Seven sets
changed, six by one module and one by two. On changed seeds the first
term averaged −2.56 points. Both exploratory predictions hit.

Only 5/10 leave-one-out intervals for selection, 1/10 for the residual
and 7/10 for the registered contrast remain strictly negative. These
overlapping diagnostics are not independent replication. Seed 8 lost
both marked modules from the top pair yet its selection term was only
−0.17 points, compared with a residual of −24.28. Do not drop it.

Selection accounts arithmetically for part, not all, of the mean.
Matched timing removes a clear interval sign, not the point gap. One
cannot infer stale rankings caused training harm. B0 lacks an early
ranking; adaptation, regrowth, consolidation, learning rate and module
redundancy remain confounded. A large ablation drop can indicate fragility
rather than desirable reuse. The next architecture study should freeze
common checkpoints and compare both timestamps in every arm, random
and no intervention, regrowth-only, consolidation-only and joint arms
at matched rates. Measure actual held-domain loss after intervention
separately from immediate ablation sensitivity.

Replay `.venv/bin/python -m experiments.ax6` to stdout. Zero errors or
warnings. Original interval matched; identical-pair control passed and
a fabricated one-item discrepancy was rejected.
