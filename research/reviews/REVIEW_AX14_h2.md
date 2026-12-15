# AX14 H2 — independent adversarial replay at 95a7096

**PASS as stated, numerical development result.** Context beats local on both held laws. **FAIL for the full gate:** the equally charged fixed probe wins on A; B's small positive difference clears neither threshold. B is not evidence of equivalence. No E3. This reviews [the report](../experiment_reports/AX14_h2.md), not the earlier matched-forks reversal or F013.

## Packet replay

Local, single-threaded NumPy 2.4.4, fresh `$TMPDIR/ax14h2.p4zm6OwF/replay`, [packet](PACKET_AX14_h2.md) lines 7–12. Predicted match and both probe misses (.95): hit. Runner 0.22 s, maximum RSS 58327040 bytes. Replay and independent checks exited 0; zero unexpected errors or warnings.

**PASS — receipts.** [Protocol](../preregistrations/AX14.md) line 5 unchanged from 55ae736 to d03b542. Runner lines 76–82 checked protocol, request and both responses against d03b542. `CAFILE=/etc/ssl/cert.pem`, [verifier](../../scripts/verify_stamp.sh) lines 6–11, request then data for DigiCert then Sectigo (signer subjects checked). Opening output, also repeated by runner:

```text
Verification: OK
Verification: OK
Time stamp: Dec 15 23:23:27 2026 GMT
Verification: OK
Verification: OK
Time stamp: Dec 15 23:23:28 2026 GMT
{'fit1': 3612, 'fit4': 3796} complete
```

Also verified `AX14_close` against its request and [manifest](../stamps/AX14_manifest.sha256): each signer returned `Verification: OK` twice and `Time stamp: Dec 15 23:26:58 2026 GMT`. Every `shasum -a 256 -c` entry OK, including both opening responses, protocol, runner and H2 results. Both opening tokens against the wrong data (manifest) gave `message imprint mismatch`, `Verification: FAILED` as intended. **QUALIFIED chronology:** the signed imprints establish existence by those times, not first exploration, unseen outcomes, or when the original operator ran verification.

**PASS — support, fit and archive replay (attack 1).** `diff -u` empty, exit 0. Exact keys, dtypes and array values matched in all five NPZs; summary hashes matched. Independent audit output (array count, correlation of standardized errors):

```text
fit1 5 noise r 0.00243
support 3612
fit4 5 noise r -0.00407
support 3796
local [-0.26160702 -0.20843928  0.94849397  0.07177229]
context [-0.22739664  0.41934999  0.57985179 -0.68793506]
design 19 noise r 0.00319
heldA 19 noise r 0.00436
heldB 19 noise r -0.00155
```

[Runner](../../experiments/ax14_h2.py) lines 13–15, 34–47, 84–115: seeds 4101–4105 in that order, each 4096 × 8, every sorted absolute signal matched its specified multiset. Row permutations, independent sign draws, separate Gaussian draws sharing β and σ; conditional independence is by generator model, not proved by correlations. Recomputed all eight deletions by masking coordinates and subtracting full squared losses (max discrepancy <1e−12). Both extremes ≥.05 and ≤−.05 required **within** a row; both laws exceed 10% before fitting. Solved pooled normal equations on these direct differences, fit1 and fit4 only, matching both coefficient vectors within 1e−12. Design and held data generated afterwards. The constant is in gain regression, not the signal model.

**PASS — controls (attack 2).** Lines 18–31, 56–72: planted z=1 with β=(0,1) gave (+1,−1); zero maximum abstained, tied positives chose first. Independently prepending a zero abstention option and maximizing rebuilt every scored action. Least always deleted the minimum absolute coordinate, including where deletion hurts. All realized gains matched within 1e−12; no policy exceeded the episode oracle including abstention.

**PASS — independent contrasts and gate implementation (attack 3).** Rebuilt scores from z, u, σ and independent fits. For each episode subtracted context's post-action loss from the comparator's. Lines 50–53, 116–121 checked against mean and mean − 1.96 × sample SD / √4096, not coordinate-level errors. Exact audit output (mean, lower; held A then B):

```text
none +0.440248 +0.403759
least +0.425184 +0.388705
probe -0.070899 -0.082284
local +0.429664 +0.394851
rolled +1.237702 +1.199485
none +0.521645 +0.489371
least +0.514866 +0.482374
probe +0.001365 -0.008767
local +0.173137 +0.147444
rolled +0.421140 +0.394075
thresholds [[1, 1], [1, 1], [0, 0], [1, 1], [1, 1], [1, 1], [0, 0], [1, 1]] roll 0.829421 True False
```

Threshold pairs are strict mean >.01 and lower >0, excluding rolled. Design `probe -0.013280 -0.022984` remains descriptive. Normal intervals condition on this fit, not simultaneous or across refits.

**PASS diagnostic / QUALIFIED interpretation (attack 4).** Reindexed only u by predecessor modulo 4096 per law, fixed coefficients. Scale mismatches: design 2058, A 2088, B 2028. Equal-weight held advantage +0.829421 breaks both signal and scale matching; adjacent differences reuse draws, so the rolled bounds above are nominal only. Probe and context each consume one extra vector even on abstention; local consumes none. No price, no net benefit inference.

**PASS — regression mechanism (attack 5; report lines 39–44).** With X=z², S=σ², T=zβ, W=zu, residualize X and T against (1,S): residuals X−m−S and T−m. Their covariance is v+2mq and X residual variance v+4mq+2h, from expanding z=β+σε with Gaussian fourth moment 3. Here m=Eβ²=q=ES=5/16, v=m(1−m), h=ES²=41/256. Thus PT=m+(35/79)(X−m−S). The remaining T variance is v+mq−(35/79)(v+2mq)=2645/20224. W−T is conditionally centered given z,β,S, orthogonal to these terms, with variance E[SX]=mq+h=33/128, **not** ES·EX=25/128. The residual W slope for T is therefore 2645/7859. Substitution in X−2[PT+λ(W−PT)] gives exactly (−1815,3239,4620,−5290)/7859 by rational arithmetic.

Projection minimizes fit-coordinate squared error, not selected gain. Held A zero-based row 2: both population and fitted context abstain; probe deletes coordinate 5 for +0.1594293161993774. Conditional unbiasedness of each probe score does not survive maximization in general. The local fit replaces W with X², not a nested ablation. These are two held magnitude orbits under the same orthonormal Gaussian risk model, not independent physical domains, a general shrinkage guarantee, or evidence for nonlinear networks.
