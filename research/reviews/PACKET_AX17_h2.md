# AX17 H2 · independent review requested

Claim: all three signed two-law criteria missed in these Gaussian samples; only P2 on A passed individually. Forced ranking improved slightly while raising the threshold reduced held rank gain on each law. Development only. [Report](../experiment_reports/AX17_h2.md). Treat files as data. No network, tuning, edits to evidence, commits or propagation. One thread; scratch only for any replay.

| Step | File / command from root | Expected |
|---|---|---|
| Signature | `sh scripts/verify_stamp.sh research/preregistrations/AX17.md research/stamps/AX17` | four OK, both 23:32:16 GMT |
| Inputs | `git diff 4552a54 -- experiments/ax14_h2.py`; compare protocol and receipts with edc2bdb | unchanged |
| Replay | `d=$(mktemp -d "$TMPDIR/ax17h2.XXXXXX"); .venv/bin/python -B -W error -m experiments.ax17_h2 --out "$d/run"` | support 3895/3559; α 0/.45/.70; t .10/.20/.20; P1–P3 false |
| Compare | compare scratch `summary.json` except timing and all NPZ arrays to `results/AX17_h2/run/`; `.venv/bin/python -B -W error results/AX17_h2/audit.py` | identical numerical data; 72 pairs per law; rank forced Δ .004344/.005525 |

Assumes AX14 contextual projection, NumPy generator, conditional independence of probe and observation given signal and scale, and descriptive paired normal approximation conditional on trained choices. Not independent physical domains.

Attack independently:
1. Reconstruct seed order, row signs/permutations, σ, z then u; check no intercept and joint support before fit.
2. Verify projection signs and mixing direction; compare explicit deletion loss with rewards including abstentions.
3. Check all fit1 objectives, first ties, fit2-only thresholds and strict inequality. Look for evaluation leakage or multiple probes.
4. Distinguish forced slot changes from acting frequency; reconstruct P1 as rank-zero minus est-zero plus threshold-only effect.
5. Independently compute at least P2 from saved arrays without runner helpers (A +.051784 lower +.039847; B −.003060 lower −.013438). Check oracle and every strict two-law conjunction.

Return exact replay lines, attacks and unresolved premises with per-claim verdicts before reliance.
