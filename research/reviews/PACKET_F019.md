# Review packet: F019 rev 2 (vote-splitting among tied optima)

**Claim.** Under a small random price perturbation, the tied optimum that survives (stays optimal) is more often the
most *peripheral* member of the optimal set (lowest mean Jaccard overlap with the other optima) than the most
*central* one. Pooled Δcp = survival(central) − survival(peripheral): D2 lattice paths δ=1/10: −.0452 (se .0088);
D1 test trees δ=1/10: −.0292 (se .0145); δ=1/2: D1 −.0246, D2 −.0326. Interpreted as the random-utility
("red bus / blue bus") mechanism; **no novelty is claimed**. Separately: F017's set-versus-member robustness gap is an
identity, not an empirical regularity (§1 of the preregistration).

## Dependency chain

| step | file | claims | replay | expected |
|---|---|---|---|---|
|1|research/preregistrations/F019.md|protocol, forecasts V1–V5, by-construction analysis (§1)|read; check stamp `research/stamps/F019*` predates results commit 45acb84|stamp 03:01:43 GMT before results|
|2|experiments/f019.py|generator, perturbation, selectors|`sha256sum experiments/f019.py`|09b5652c…064a (registered)|
|3|experiments/f017.py|D1 solver imported by f019|`sha256sum experiments/f017.py`|5ea4283c…1820|
|4|results/F019/run.json, pooled.txt|the numbers above|rerun into scratch: `.venv/bin/python experiments/f019.py` **with output redirected to scratch** (check the script's output path first; copy it and edit the copy if it writes into results/)|pooled values identical|
|5|research/experiment_reports/F019.md|scoring V1,V2,V4,V5 hit, V3 miss, Brier .112|recompute from pooled.txt|same|

## Premises not proved here
- That survival of a tied optimum under i.i.d. additive noise is governed by usage overlap (random-utility reading).
- That Jaccard over (promise,test) pairs (D1) and over edges (D2) is a reasonable overlap measure.
- That 300 instances per cell give independent samples (instances independent; perturbation draws within an instance are not).

## Attack points
1. **By construction, again?** Is "peripheral survives more" forced by the definitions (e.g. by how ties, CAP=400
   truncation or the Jaccard tie-break choose "central"/"peripheral")? Find a trivial reason the sign must be negative.
2. **Standard errors.** Are se's computed at the instance level (clustered) or over draws (too small)? Recompute.
3. **Selector ties.** When several members are equally central, which is chosen? Could the tie-break correlate with survival?
4. **D1 flatness.** 275 of 391 tied D1 instances are "flat" (all members equally overlapping?). Does Δcp come only from the remaining ~116? Is V3's miss (−.029 vs −.03) meaningful?
5. **Random selector control V1.** Does it actually test the pipeline, or is it guaranteed by construction?
6. **Independent recomputation.** On one small cell, compute exact survival probabilities by your own code (e.g. D2 k=5, enumerate paths directly) and compare to the script's estimate.
7. **The identity claim (§1).** Verify P(Opt∩Opt′≠∅) − E|Opt∩Opt′|/|Opt| is the F017 gap exactly, on F017's committed data.
