# HRLR H3-E2 sizing · proceed to design review only

[Registration](../preregistrations/H3E2_size.md) · [logs](../../results/H3E2_size/run.jsonl) · [independent agent review](../reviews/REVIEW_resume.md)

Seed 212, clean 525b130, identical initialization and shared minibatches,
prediction loss off. Validation exact counts out of 3,000 (free vs fixed):
1k 1545 vs 1730; 2k 2880 vs 2401; 4k 2979 vs 2974. Only 4k is scored.
P1 and P2 hit (both ≥90%); P3 hit (−0.167 percentage points ≥−3).
Final cross-entropy .00460 vs .00826. The intermediate lag matters for
budget selection. No equivalence or speed claim.

The scale check passed and rejected fivefold scaling. Pilot exit 0, empty
stderr, 364 s, sampled peak 559792 KiB. No test examples drawn. Validation
was sampled with replacement: **1,642 validation rows repeat training inputs**.
No unseen-input inference; aggregates cannot recover accuracy on novel rows.
Review regenerated inputs and inspected logs, not weights. No outcome retry.

Next design review: cross scale with prediction-target detachment at fixed
positive prediction weight, retaining both prediction-off controls. Freeze
matched seeds and budgets. Before training, audit token overlap and distinct
counts per domain, register separate reporting for repeated and novel inputs,
and flag empty novel strata as unavailable. Keep original validation for
comparability. Do not use test splits for sizing.
