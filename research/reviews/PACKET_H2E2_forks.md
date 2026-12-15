# Independent replay · H2-E2 forks

Claim under review: in this small linear experiment neither registered gate passed; max had no beneficial single/pair deletion at H. Not B5, not cost-adjusted, no E3. Read research/preregistrations/H2E2_forks.md and research/experiment_reports/H2E2_forks.md. From repo root use `.venv/bin/python -B -W error` as PY below, one CPU, <90 s. No network, commits, checkout or existing-file edits. Use only a fresh `$TMPDIR` subdirectory for scratch and a new research/reviews/REVIEW_H2E2_forks.md for verdicts.

|Dependency|Run|Expected|
|---|---|---|
|Freeze and source|`shasum -a 256 research/preregistrations/H2E2_forks.md experiments/h2e2_forks.py results/H2E2_forks/run.json`|9ff191f1…, 4e738077…, 87b30fe6…; first two in JSON|
|Controls|PY experiments/test_h2e2_forks.py|1 OK|
|Post-run plant|PY experiments/h2e2_forks_control.py|offset 0 best action 21 gain .424447, constant deletion +.312991; offset 1 best 0 gain 0, constant deletion −.311508. Deliberate score-law shift only in plant.|
|Evidence|PY experiments/h2e2_forks.py to fresh scratch JSON|compare rows, checks, beta, summary and actions against results/H2E2_forks/run.json excluding runtime metadata. 30 rows; max none−fixed −.011923; signed_l1 none−pair +.060081.|

Assumes local NumPy RNG, fixed signed-swap orbit definition, six seeds and nominal t convention. No external evidence of freeze chronology. Attack each:
1. Reconstruct canonical keys from xy, disjointness at splits 32/44 and lack of held-score access in choices. Shared inputs across laws are deliberate.
2. Independently regenerate checkpoint and one future trace from seed+1000; verify momentum, time, mask and unchanged batch stream, not just duplicate vectorized rows. Check that altered state rejected against original seal.
3. Recompute loss using scalar features and final_w for all max actions 0:22. Controls 22 duplicate, 23 reset, 24 prune+slow, 25 reset+slow, 26 slow only. Verify lineage and early/late damage at same weights.
4. Refit both ridges, check feature budgets, additive null and lack of positive training headroom. Challenge whether training support or tiny sample size warrants stronger conclusions.
5. Recompute paired bounds independently from costs and choices; check all failed gates, cost accounting, and distinguish label oracle from deployable choices.

Return PASS/FAIL/INCONCLUSIVE by claim with actual lines, assumptions, discrepancies and one independent calculation. No propagation before review.
