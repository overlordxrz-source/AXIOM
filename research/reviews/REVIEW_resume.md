# Independent replay · PACKET_resume · 2026-12-15

Verdicts concern the specific registered decisions and finite theorem, not novelty, hardware reproducibility or universality. PASS means the check supports the scoped statement. PARTIAL marks an evidentiary or interpretive limit.

## 1. H2-E1 v2 — PASS; established with caveats

I ran `scripts.h2e1v2_audit` as `__main__` and separately decoded the integer correctness masks and reconstructed effects from individual drops, without using the summary for the independent calculations. Exact output excerpts:

```
chosen {'B0': 0.003, 'B0L': 0.003, 'B0mv': 0.003, 'B1': 0.003, 'B2': 0.001, 'B3': 0.001, 'B5': 0.001}
B0 IID 0.9797666666666667
{'H2-R': 'INCONCLUSIVE', 'scope': 'the fixed rule tau=0.001, P=250, top-2 consolidation at 0.1x update (finding 7)', 'attributed_to_data': False, 'H2-M': 'REVERSED (B5 - B0 CI below 0)'} {'P1': True, 'P2': True, 'P3': False, 'P4': False, 'P9': True, 'P5': False, 'P6': True, 'P7': True, 'P8': True, 'P10': False}
tune [('da8b5c8', False)]
grid 70 True minus one False
iid 29393
T_enc 0 [8407, 8733, 8914, 6814, 6657, 7972, 6650] B1
B1 (-0.07546667, -0.11129806, -0.03963528)
B0 (-0.05856667, -0.0947503, -0.02238304)
T_enc 1 [20315, 25149, 24061, 19690, 19521, 23440, 20224] B0L
B0L (-0.16416667, -0.31032357, -0.01800976)
B0 (-0.00303333, -0.164805, 0.15873834)
T_enc 2 [26947, 28915, 27325, 26904, 27168, 28147, 27118] B0L
B0L (-0.0599, -0.09957534, -0.02022466)
B0 (0.0057, -0.06996481, 0.08136481)
B0mv (-0.0343, -0.06072933, -0.00787067)
```

Missing pairs — PASS. Unique arm/seed keys equal the Cartesian grid, including all three checkpoints and final records; deleting one key in memory fails equality. Totals above are out of 30,000 in order B0, B0L, B1, B2, B3, B0mv, B5 at 2k/6k/15k. Each interval uses ten seed differences, mean ± 2.262 sample SD/√10, not 30,000 independent trials.

Selection bias — PASS for the decision, PARTIAL for inference. Selecting the highest test mean from five depresses B5's gap; nominal intervals are not selection-adjusted. All three selected upper bounds are negative but **CONTRADICTED would be wrong**: fixed B0 upper bounds exceed .02 at 6k and 15k, and the last mean is positive. No supporting budget. P1 and P2 pass, B0L beats B0 finally, B5 loses to B0mv. Thus P1,2,6,7,8,9 hit; P3,4,5,10 miss.

**Erratum (2026-12-15) — T_comp original calculation FAIL; corrected replay PASS.** I withdraw +.00416667, −.0209, −.0028 as registered gaps. My scratch replay counted all 3,000 items per seed, including `bits`: (22574−22449), (27108−27735), (29828−29912) divided by 30,000. H2E1 §1 and `cmd_analyse` via `primary_masks` require only `arr` items whose composed permutation is absent from the training vocabulary. Correct B5 minus selected means: **+.0124, −.03826667, −.00586667**. The error was mine, not in `summary.json`.

I regenerated seed-0 T_comp and applied each length-0–2 non-held word to the identity array. None of rt, sr, tR produced a seen permutation. Eligible indices were exactly 0–1499. I decoded each packed mask MSB-first, checked subset and full counts against `arr` and `all` across 210 records, and reselected the best of five. Exact output (step, eligible per seed, comparator, B5 and comparator totals, paired count differences, mean, lower and upper 95% bounds):

```
2000 1500 B1 7726 7540 [-74, -181, -188, 120, 175, 57, 85, 38, 142, 12] 0.0124 -0.04862224270557234 0.07342224270557234
6000 1500 B0L 12193 12767 [-363, -2, 17, -161, -13, -538, -93, 313, 499, -233] -0.038266666666666664 -0.18260785295070844 0.1060745196173751
15000 1500 B3 14828 14916 [0, -1, 7, -15, 36, -117, 0, -3, 4, 1] -0.005866666666666667 -0.025015297932634475 0.013281964599301144
```

All 21 arm means and three selected gaps and intervals matched the summary within 1e−12; all three unmasked gaps failed that comparison. Inline check exited 0, no warnings/errors, 0.46 s, peak RSS 92,372,992 bytes. The original scratch replay remains unmodified and its T_comp lines are superseded here. T_comp is secondary (§4); T_enc and T_iid use all items. H2-R INCONCLUSIVE, H2-M REVERSED, prediction hits and the separate HRLR and F005 verdicts are unchanged.

Source changes — PASS on tracked paths. All 21 tuning records are validation-only at 6k. The audit checked 15 run revisions against da8b5c8 and dirty flags. Broader comparisons including 525b130 found only `axiom/hrlr/scale.py` and five `axiom/transformations` files changed under the checked paths; none are H2 dependencies. Git metadata does not certify runtime or untracked code.

Ablation sign — PASS. `experiments/h2e1_modvec.py` computes base minus ablated accuracy. I checked utility rankings, B5's recorded consolidated set, and integer item-drop consistency; independently used ten times targeted count minus the sum of ten random counts, divided by 30,000. Audit output:

```
B0 (0.08270666666666668, 0.020692496649375364, 0.144720836683958) positive
B5 (0.01805333333333333, 0.0010499759412625244, 0.03505669072540414) positive
H2-M_B5_minus_B0 (-0.06465333333333334, -0.12243931615578146, -0.006867350510885224) negative
```

Mechanism interpretation — PARTIAL. Both targeted effects are positive (P6/P7 descriptive); only their difference reverses. R2 compares B5's step-11250 choices to B0's final ranking. Substituting B5's logged final `drop_top` gives `(-0.04672, -0.10716526, 0.01372526)` including zero. This exploratory timing/selection sensitivity does not replace the registered result. Random identities and ablated predictions are not independently recoverable from aggregate drops. R2's omitted negative-B5/neutral-contrast case does not occur.

Test attribution — PASS for scoring. Training uses train (plus metaval for B0mv), B5 utility uses fixed metaval, LR uses validation CE. Tests are measured during confirmatory training, not fed to updates. Regenerated token overlap:

```
h2e1v2 T_enc 3000 repeated 0 test rows 15000
```

No SUPPORTED budget means R2 attribution is inapplicable, not evidence ruling out data effects. B0mv restores limited views; arms also differ in selected LR. No causal interpretation or guarantee against human inspection of intermediate logs.

## 2. HRLR H3-E2 sizing — PASS; established with caveats

Exact replay output from `results/H3E2_size` (step, implied free and fixed correct, fixed−free, P1–3 predicates):

```
1000 1545 1730 185 False False True
2000 2880 2401 -479 True False False
4000 2979 2974 -5 True True True
rss 122 559792 ['364.64', '558240']
pilot diff []
h3e1b val 3000 repeated 1642 test rows 0
```

Gates — PASS. Only 4000 counts: both exceed 2700, −5 ≥ −90 (−1/600). At 2000 P2 and P3 would fail. Final CE free .004601982654631138, fixed .008261159086227416. Counts reconstructed from scores, not independent prediction replay.

Matching — PASS on source/log consistency. Logged clean 525b130; compared pilot, watcher, config, shared runner and axiom to HEAD. Seed 212, deep copy plus initial parameter digest equality, one index tensor and batch per alternating pair, separate optimizers, same .001 schedule, 500 warmup, batch 128, clipping 1, four threads, TP off. `scale.py` projects after encode and each step only for fixed. Initialization checks both outputs and rejects fivefold encoded scale before first emit. Not a proof for arbitrarily tiny nonzero vectors (normalization epsilon) or all steps. Single shared batch hash is not a second independent trace.

Test leakage — PASS for no test draws; FAIL for any stronger disjoint-validation claim. `build_splits` draws with replacement; 1,642 validation rows exactly match training token sequences, including operations. This is consistent with the registered same-distribution pilot. No unseen-input inference.

Stop rules — PASS on observed evidence; PARTIAL for continuous enforcement. `scratch/h3e2_size_watch.log`:

```
start Tue Dec 15 13:00:17 2026 ['45885 .venv/bin/python experiments/h2e1_modvec.py run configs/h2e1v2.json B5 10']
exit 0 Tue Dec 15 13:06:25 2026
```

`run.jsonl`: `{"timing_steps": 50, "projected_s": 356.6691472926759}`. Final wall 364.02211354201427 s <1500; sampled maximum 559792 KiB <6 GiB; empty stderr. Watcher refuses existing directory/logs and kills on sampled excess; source checks finite loss, gradients and updated parameters. Three-second sampling may miss spikes; process-name matching is limited. No evidence of retries, not proof of no deleted attempts. Proceed to design review only.

## 3. F005 — PASS; established as stated within F004

Limits and index — PASS. F004's difference from d-first is `r[q b+(1−q)h−c]`. Zero-success nonempty prefixes lose strictly by positive cost and feasible completion. For positive r divide by rq. Each normalized line decreases weakly with q; the finite minimum tends to L at 1. Near 0 every positive-h line eventually exceeds U simultaneously (finite family), and an optimal complete tree supplies h=0. Hence the plateau is U. Equal endpoints force a constant; any distinct proposed cutoff is separated at some q by an intermediate positive price. At interior q attaining L forces b=L and h=0. This determines the cutoff, not a unique policy; equality permits a tie.

Uniqueness, arithmetic and omitted prefixes — PASS. Independent full branching on eight worlds with integer probability weights summing to 32, pausing at every unresolved history and using its cheapest completion. No merging of duplicate trees. Witness then OR control:

```
trees 66 forced [Fraction(109, 16), Fraction(113, 16), Fraction(81, 8)] opt 1
L 20/3 U candidates [Fraction(28, 3), Fraction(218, 15)]
trees 16 forced [Fraction(47, 16), Fraction(55, 16), Fraction(77, 8)] opt 1
L 4/3 U candidates [Fraction(4, 3), Fraction(20, 13), Fraction(94, 29)]
```

After x true, y-first costs 31/4 versus 19/2. After y false, x-first likewise wins; z-first overall costs 9+1+1/8. Every reached branch has positive mass, so any h=0 prefix must complete to the unique reduced optimum. Its only unresolved continuation follows x true then y false. Pausing before y cannot succeed; afterwards only pause or z remain. The ratios are (7/4)/(3/16) and (109/16)/(15/32). Trying y then x only on y success attains (5/4)/(3/16), strictly cheaper per success. Series/parallel connectivity has precisely this truth function.

OR exchange — PASS. Before success the only continuing history consists of failures. Independence gives reach weights w_i and disjoint first-success masses w_i p_i, so a/r is a weighted average of c_i/p_i. Reversing adjacent i,j changes expected pair cost by p_i c_j−p_j c_i (reverse minus forward), leaving the suffix probability unchanged. Sorted order is optimal; its first test realizes L and extends optimally. Tied ratios give equal costs. No transfer assumed to correlated bits or infinite policy classes.

## Scope and execution

Authenticity, training implementation at runtime, and recorded predictions remain premises. Training, hardware replay, novelty and universality NOT RUN. No outbound actions or evidence edits. Local replay commands:

```
.venv/bin/python -B scratch/review_resume/check.py scratch.review_resume.replay
.venv/bin/python -B scratch/review_resume/check.py scratch.review_resume.splits
```

Both exited 0, zero warnings/errors; respective peak Python RSS 23,232,512 and 105,725,952 bytes, 9.012 and 1.89 seconds. One job at a time; self-monitored 1 GiB/59 s, not an OS-wide child memory guarantee. No observed overrun. Setup failures: two unsupported shell limits before execution, denied `ps` caused immediate child kill, first direct audit wrapper exited 142 after printing results due to an armed timer. Successful replay disarmed it before teardown. Only the successful runs support the figures above.
