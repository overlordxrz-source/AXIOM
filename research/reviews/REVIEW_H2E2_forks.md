# H2-E2 forks — independent adversarial replay at 65774ba

**PASS for the bounded numerical claims.** Neither registered gate passed. At H=3750 every non-null single/pair permanent deletion lost to none on every max seed. This is not the static pilot, a B5 result, a cost-adjusted comparison or grounds for E3. Prior art: packet and report present, no earlier forks verdict found.

**Corrections to report:** line 33 should say “among held laws”: product 201 also changes (2,5)→(2,4), and product 205 (0,2)→(1,2), with negligible score differences. Line 5: registration and evidence are now committed together (65774ba), not separately before results. **INCONCLUSIVE** on actual freeze chronology, earlier warning history and absence of prior tuning; hashes establish content, not order. No numerical gate correction.

## Packet dependencies

One thread, `.venv/bin/python -B -W error`, fresh scratch, exit 0 and zero warnings/errors for each packet run. Forecast replay match .90: hit.

* **PASS hashes** (`shasum -a 256`; first two also matched JSON):
```
9ff191f1376bd40b84fd2ded4cdafb06adf15ab46e67be328207b22b07f167f9  research/preregistrations/H2E2_forks.md
4e7380777e8fa01849ed4eb7d92df04be86f137c9005418179c55b671b202bf7  experiments/h2e2_forks.py
87b30fe62fee4374701326de2b6d0a523a0897c3006bff70615c744eea8db0f6  results/H2E2_forks/run.json
```
* **PASS controls** `Ran 1 test in 0.076s` / `OK`; seven true checks including corrupted stream rejection.
* **PASS post-run sensitivity**, shifted score law only for offset 0, not transfer evidence:
```
0 21 0.42444722775446064 0.3129911002975837
1 0 0.0 -0.3115083926441533
```
* **PASS replay** exact parsed equality including 30 ordered rows, actions, checks, beta and summary. Comparator: `diff ['fit_s', 'cpu_s', 'rss'] 2.949648 0.7133390000000001 1.82887 2.2.6` (original CPU, fit CPU, replay CPU, NumPy). Local RNG/float conventions assumed.

## Attacks (line references to experiments/h2e2_forks.py)

1. **PASS isolation** (23–31, 124–159, 195–207). For each row the 66 sorted absolute integer pairs equal all distinct two-subsets of 1…12, hence no repeats across cuts 32/44. Same xy by seed across laws. Fit ends before design/held episodes. With frozen coefficients I added 10 to every held score label only: `12 changed scores; choices unchanged`. Late ranks and hindsight gains are diagnostics.
2. **PASS checkpoint and stream** (34–71, 127–136). Regenerated 11250 then 3750 four-index batches from seed+1000; all RNG states, training/future hashes, seals, steps and initial generations matched. Changing step, velocity or generation separately failed against the original max 201 seal. Independently iterated scalar residuals, v ← .8v + mean(residual × feature), w ← w − .01 scale × v from zero. Prefix w/v and arm 24 continuation w/v agreed within 1e−12. Max 201 dropped (3,4), slowed (0,1), final w ≈ (.479096,.451661,−.607438,0,0,.343292). Mask freezes weights, **not** subsequent velocity accumulation (v3≈−.044999, v4≈−.073515); no reactivation on this path.
3. **PASS costs, controls and held timing** (141–167). Rebuilt scalar features and labels from xy, used `math.fsum` for predictions and MSE for every final vector across all laws: `max err 6.661338147750939e-16`. Verified duplicate 22 w/v, IDs and zero masks; 23 reset, 24 prune+slow, 25 reset+slow, 26 slow only; reset clears w/v and increments generation. Recomputed same-weight deletion differences, not continuation losses. Signed L1 204 early/late columns at early weights 1.197304/1.202254, at late weights 1.211374/1.218774. **FAIL if stability is read across all laws**, as above.
4. **PASS fit and choice** (141–150, 195–200). Rebuilt probe features and score gains; solved augmented least squares with .1I and four zero responses, no intercept. Both views have count, summed squares and single damage; local adds summed magnitudes (additive), pair substitutes joint residual. Empty action zero, first argmax; all design and held learned choices matched. Two preliminary reviewer assertions failed: scalar product 205 fixed rank gave (3,4) instead of (4,5) at ~1e−32 damage (checked non-held ranks with 1e−14 slack, held ranks exactly); local coefficient difference 1.271e−12 exceeded 1e−12 (pair 2.443e−15; final coefficient tolerance 1e−10). Final audit zero errors/warnings. Fit gains ranged from −1.52254 to 4.20445e−21 or less at the top: no meaningful positive support. Two representable laws and correlated actions cannot establish estimator impossibility.
5. **PASS gates and accounting** (171–186; registration line 8). From chosen costs per seed, computed mean ± 2.571 × sample SD / √6 independently:
```
reference policy     mean       lower       upper
max
none pair -0.03253827 -0.07081956 0.00574302
fixed pair -0.02061515 -0.05435186 0.01312157
none fixed -0.01192312 -0.01699393 -0.00685232
signed_l1
none pair 0.06008082 -0.02568915 0.14585078
fixed pair 0.00824336 -0.00238981 0.01887652
none fixed 0.05183746 -0.02388219 0.12755711
```
All max means contradict strict benefit by registered sign; only none−fixed excludes zero. Signed L1 means exceed .005 but all lower limits are negative: inconclusive. Six paired seeds, nominal intervals only. Best non-null max gains in seed order: `[-0.00317978, -0.00014267, -0.00510374, -0.00256801, -0.00130979, -0.00636812]`. Signed L1 oracle gain .078229 uses score labels, not deployable. Mean absolute interactions max .025261, signed L1 .067180.

For 12 deployments: 135000 shared prefix and 45000 continuation batches per policy path; minimum probe predictions 0 none/random, 1008 fixed/local, 3168 pair. Learned rules each score 22 four-vectors per episode. Research fit separately: 135000 prefix, 1215000 continuation updates (27 arms), 6336 probe, 7128 final and 11616 timing score predictions, 264 targets including zero nulls, two solves. Dense execution, not resource savings.
