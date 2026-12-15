# AX17 H2 — independent adversarial replay

**Established with provenance caveats.** All three registered two-law predictions missed. Only P2 on A passed individually. The small forced ranking improvements and all six negative held threshold changes reproduce. This is numerical development evidence for these draws, not a general effect of calibration.

Reviewed at `6f7f442` against [packet](PACKET_AX17_h2.md), [signed protocol](../preregistrations/AX17.md) and [report](../experiment_reports/AX17_h2.md). Prior art: AX14 supplies the projection, not the newly selected policies. Prediction before replay: 95% exact agreement except timing; stop endorsement on receipt, data, action or control mismatch. Confirmed. One thread, `-B -W error`, fresh scratch `ax17h2.o4hGcV/run`; no evidence edits.

## Packet rows

1. **PASS — signature.** Exact meaningful stdout from opening verification (also emitted by replay):
```
Verification: OK
Verification: OK
Time stamp: Dec 15 23:32:16 2026 GMT
Verification: OK
Verification: OK
Time stamp: Dec 15 23:32:16 2026 GMT
```
Closing manifest also verified against both requests/data (four OK; both Dec 15 23:36:20 2026 GMT); `shasum -a 256 -c --quiet research/stamps/AX17_manifest.sha256` clean.
2. **PASS — inputs.** Both `git diff --exit-code` checks silent: AX14 generator vs `4552a54`, protocol, stamp directory and verifier vs `edc2bdb`. Embedded receipt and source hashes passed.
3. **PASS — replay.** After signature lines:
```
controls passed
support {'fit1': 3895, 'fit2': 3559}
policies {'est_zero': (0.0, 0), 'est_cal': (0.0, 0.1), 'rank_zero': (0.45, 0), 'rank_cal': (0.45, 0.2), 'util_zero': (0.7, 0), 'util_cal': (0.7, 0.2), 'fixed': (1, 0)}
{'P1': False, 'P2': False, 'P3': False} 0.10003799999999999 0.24219645900302567
```
4. **PASS — comparison.** JSON identical excluding `cpu_s`, `wall_s` (archive 0.08451900000000001, 0.20075695900595747); identical runner bytes and NPZ keys, dtypes, shapes and values (fit1/fit2/A/B: 5/5/30/30 arrays). Audit and toy stdout:
```
A 72 paired comparisons checked
rank changed forced choices 176 forced delta 0.00434407643036426
util changed forced choices 226 forced delta 0.0027950489711604026
B 72 paired comparisons checked
rank changed forced choices 359 forced delta 0.005525048122193797
util changed forced choices 433 forced delta 0.00509084446692107
Toy controls passed
```
Zero warnings/errors in packet replay, audit and green test; OpenSSL configuration notices only. Archived red test has one expected missing-module error.

## Independent attacks

**1 — PASS, data and support.** Rebuilt PCG64 seeds 5701–5704 in protocol order with individual row permutations of the specified eight magnitudes, integer sign draws, one binary scale per row, then separate standard-normal arrays for z and u. All inputs exact, no intercept slot. An initial reviewer assertion using `normal(loc,scale)` instead failed bit equality (max z discrepancy 4.44e−16); the specified explicit multiply/add matches exactly. Same-row joint counts above meet the 410-row minimum; runner stops before fitting if either fails.

**2 — PASS, score and payoff.** Independently used `[ (1−a)(−1815+4620σ²) + (3239+4620a)z² − (5290+10428a)zu ]/7859`. This goes from AX14 contextual to fixed, not vice versa. Checked every slot by subtracting full squared loss after masking that coordinate from original loss. Prepended a threshold-valued option before all scores and a zero payoff before all gains; first argmax then abstains on equality. All held scores, actions, gains, counts, conditional gains where defined, MSE and forced means agree (exact actions; absolute numeric tolerance 1e−12).

**3 — PASS, selection and controls.** Recomputed every fit1 grid row and all three fit2 grids. Unique optima in est/rank/util order: α = 0/.45/.70 for minimum coordinate MSE, maximum forced gain and maximum zero-threshold gain; t = .10/.20/.20 improved fit2 over zero by .000656/.003857/.004278. Reviewer diagnostic initially printed the maximum grid key instead of value; corrected before reporting, selection unaffected. First-tie selection in ascending α order; flat payoff gives rank/util α=0 and t=0. Toy equal-distance tie selects lower t. At .20 equality all abstained, next float above selected planted slot in every row, shifted scores missed every original target. Runner also rejected NaN and zero-at-zero, recovered planted ones and scored shifted choices zero. A/B generation follows frozen policies; no held feedback path. One shared u vector per episode even on abstention, not per candidate; none and privileged oracle need no probe. No priced cost.

**4 — PASS, decomposition.** Verified episode-wise P1 = (rank_zero − est_zero) + (rank_cal − rank_zero). Split the first term further into forced rank minus forced est and the difference in their zero-vs-forced adjustments. The adjustment reflects which gains are skipped, not merely action counts.

|Law|Forced Δ|Abstention adjustment Δ|Zero Δ|Rank threshold Δ|P1|Rank acts zero → cal|
|---|---:|---:|---:|---:|---:|---:|
|A|+.004344076|+.041993472|+.046337548|−.041999058|+.004338491|3516 → 2376|
|B|+.005525048|−.008294166|−.002769118|−.005008693|−.007777810|3350 → 2405|

Threshold alone removed 1140/945 actions without reordering slots. Est threshold Δ A/B −.008631/−.000600; util −.032637/−.004104. All reported descriptive lower endpoints also match. No inference of statistically reliable forced improvement.

**5 — PASS, independent gates.** Without runner helpers, used full-loss rewards, episode differences, `fmean` and SE from centered sum of squares divided by n(n−1) under the square root. All 72 directed pairs per law including both endpoints matched. None always zero; oracle max of zero and all gains bounds every episode (A 4096 acts, mean 1.042766; B 4029, .943159).

|Prediction|A mean [mean − 1.96 SE]|B mean [mean − 1.96 SE]|Both|
|---|---:|---:|---|
|P1 rank_cal − est_zero|+.004338 [−.006024]|−.007778 [−.017259]|miss|
|P2 util_zero − est_zero|+.051784 [+.039847]|−.003060 [−.013438]|miss|
|P3 rank_cal − fixed|−.048838 [−.056719]|−.004960 [−.010587]|miss|

Strict mean > .01 AND lower > 0 required separately on both laws. These are descriptive normal intervals conditional on the trained choices, not simultaneous or accounting for refitting.

**Scope — PASS for sample claims; PARTIAL for historical exclusivity.** The signed bytes, retained logs and one-pass implementation support the recorded run, not proof of no unrecorded retries, no prior viewing or historical thread utilization. Assume NumPy pseudorandom sampling and conditional independence given signal and scale; AX14 coefficients are inherited, not an optimality assertion for these laws. No physical transfer, neural, E3 or universal decision-training conclusion.
