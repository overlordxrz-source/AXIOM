# Independent review: H3-E1 (HRLR versus baselines on OPS-1)

**Reviewer:** an independent agent that did not produce this work. It started from `research/reviews/PACKET_H3E1.md`.
**Date:** 2026-12-15. **Repo HEAD at review:** ffc3c7f.

**Scope:**
- the report `research/experiment_reports/H3E1.md`;
- the preregistration `research/preregistrations/H3E1.md` (A1–A3, C1), and H3E1b addendum N1;
- the code `experiments/h3e1_hrlr.py`, `experiments/h3e1_mechanism.py`, `axiom/hrlr/models.py`,
  `axiom/universe/ops.py` and `scripts/h3e1_{posthoc,gapcheck,slot_summary}.py`;
- the data in `results/H3E1/`.

**Constraints kept:**
- **Inference only.** Single-threaded (`torch.set_num_threads(1)`, `OMP_NUM_THREADS=1`), one model at a time.
- **Peak memory and time.** Peak RSS of any reviewer job was 1.28 GB, and the longest took 34 s. Nothing was killed.
- **Nothing modified.** No existing file was changed, and there was no git write. `git status --porcelain` shows only
  the author's untracked `results/H3E1_ceiling/` and `results/H3E1b/`. Neither was used for any verdict here.
- **Where the outputs are.** All reviewer scripts and outputs are in `scratch/review_h3e1/`.

---

## Summary of verdicts

| item | verdict |
|---|---|
| Dependency rows 1–6 | **PASS** (all six reproduce exactly) |
| Attack 1: scoring against preregistration | **PARTIAL** |
| Attack 2: seed bimodality | **PASS** (no verdict hinges on it) |
| Attack 3: gap diagnostic reading | **FAIL as worded** (the diagnostic has no bug; the "between-domain spread" reading is incomplete) |
| Attack 4: chain repair | **PARTIAL / FAIL for the "off-manifold" wording** |
| Attack 5: multiplicity | **PARTIAL** (8 of 25 survive Holm) |
| Attack 6: lr confound | **PASS** ("TP hurts" is not an lr artefact on val; one §4.3 sentence explains noise) |
| Attack 7: report against files | **FAIL** (nine sentences contradicted or overstated; the numbers in the tables are right) |
| (A) preregistered claim | **established with caveats** |
| B1 iteration | **established with caveats** |
| B2 TP hurts / degenerate solution | first half **established with caveats**; second half **not established as stated** |
| B3 slots | **established with caveats** (narrower than stated) |
| B4 off-manifold drift | **not established as stated**; a narrower location claim is established |
| B5 op swap | **established with caveats** (true by construction; adds little) |

---

## 1. Dependency table replay

### Row 1: run completion. **PASS**

```
$ grep -l '"final"' results/H3E1/run_*.jsonl | wc -l
      25
```

Additional checks:
- **Hashes.** For every one of the 25 runs, the SHA-256 of `model_{arm}_s{seed}.pt` equals the `model_sha256` in
  its final line (`sha_ok True` × 25).
- **Commits.** All runs are at commit d8ca9ef (H s1, T s1) or a500fde (the rest), with `dirty False`.
  `git diff --stat d8ca9ef a500fde -- experiments axiom configs` is empty. From a500fde to HEAD, the only change to
  `h3e1_hrlr.py` is the `mkdir` line in `cmd_run`.
- **Preregistered stop rule (§8, 3× the probed time).** H's probe gives 20,000 × 48.7 ms ≈ 974 s, so the 3× limit
  is 2,922 s. H's wall time to 20k steps was 1,621–2,001 s. No run hit the limit.

### Row 2: `cmd_analyse` replay. **PASS**

**How it was run.** `scratch/review_h3e1/row2_analyse.py` imports the module and sets `H.ROOT` to
`scratch/review_h3e1/fakeroot`. That folder holds copies of the 25 run logs and `tune.jsonl`, and no `summary.json`.
The script then calls `cmd_analyse(cfg)` and compares the result with the committed `summary.json` recursively.

```
not tested: []
{'Q1': True, 'Q2': False, 'Q3': True, 'Q4': False, 'Q5': False, 'Q6': False, 'Q7': False, 'Q7_compute_matched': False, 'Q8': False, 'Q9': False, 'Q10': False, 'Q11': False}
IDENTICAL JSON: True
```

### Row 3: post-hoc. **PASS**

`.venv/bin/python scripts/h3e1_posthoc.py` (no `--out`) exits 0. Its stdout is identical to the author's
`scratch/h3e1_posthoc.txt`, except for the author's final `wrote …` line. `runpy` comparison of the script's `out`
dict:

```
posthoc out == posthoc.json: True
```

### Row 4: mechanism.json. **PASS** (values reproduce; the interpretation is challenged in Attack 4)

**My own loop** (`scratch/review_h3e1/own_latent.py chain`) re-implements the chain check, not by calling
`h3e1_mechanism.py`:

```
V-TP s1 T_xdom n=3000: chain 0.6387 (mechanism.json 0.6387); reencoded 0.9993 (0.9993); gap 1.574 (1.574)
H-TP s1 T_xdom n=3000: chain 0.0220 (mechanism.json 0.0220); reencoded 0.9950 (0.9950); gap 5.509 (5.509)
V s1 T_xdom n=3000: chain 0.0190 (mechanism.json 0.0190); reencoded 0.0583 (0.0583); gap 0.334 (0.334)
```

**Cross-checks:**
- **Same as the run logs.** The chain accuracy equals the run log's all-item T_xdom accuracy at 20k for the same
  model (0.6387, 0.0220 and 0.0190). So `mechanism.json` was computed on the logged weights.
- **Op-swap baseline.** In `own_opswap_baseline.py`, 55 of the 1,227 1-op T_iid items give the same answer under o and
  o′ (0.0448). That matches the report's "0.045 is a baseline".
- **Report tables.** The §4.1 and §4.2 tables match `posthoc.json`'s means.

### Row 5: gap check. **PASS**

```
$ OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python scripts/h3e1_gapcheck.py . > scratch/review_h3e1/row5_gapcheck_out.txt
$ diff scratch/review_h3e1/row5_gapcheck_out.txt results/H3E1/gapcheck.txt   -> IDENTICAL
       34.13 real ...   936509440  maximum resident set size
```

### Row 6: slot summary. **PASS**

**What was changed.** The copy is `scratch/review_h3e1/slot_summary_copy.py`. Only `ROOT` (to `parents[2]`) and the
output path (to `scratch/review_h3e1/slot_ablation_summary_replay.json`) were changed.

```
identical: True
```

numpy warns `invalid value encountered in divide`: `corr_arr_graph` and `corr_arr_bits` are **NaN for H s4**, because
H s4's arr accuracy is 0.001, so its arr drop profile is constant.

### Premise "Data leakage tests". **PASS**

`PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m pytest -q -p no:cacheprovider tests/test_ops_universe.py` gives
`5 passed in 0.27s`.

### Premise "Primary-subset masks". **PASS** (independent re-derivation, §3 below)

---

## 2. Attack points

### Attack 1: scoring code against the preregistration. **PARTIAL**

**Implemented as written:**
- **Q1–Q4.** Means over seeds of primary-subset accuracy at 20k, with T_iid and T_enc on all items.
- **Q5 and Q6.** Paired t-interval, gated by the split-level floor.
- **Q7 and Q8.** Only tested splits count, NOT TESTED if fewer than 2 remain, with Q7 also compute-matched (A2.4).
- **Q9.** Mean of H's flattened-latent retrieval over 3 domains.
- **Q10.** Needs, for both pairs, a paired CI on 3-domain mean retrieval that excludes 0 (A2.3). Verified in code:
  `q10[...] = ci_of([ret3(a,s) - ret3(b,s) ...])`, then `all(v["wins"])`.
- **Q11.** Reversal between 3k and 20k, with both CIs excluding 0 (A1.4), and NOT TESTED at the floor.
- **Floor.** `max(0.10, best heuristic + 0.05)` on T_comp, T_len3 and T_xdom; 0.10 on T_iid and T_enc (A2.1). A
  split is not tested only if *every* arm's mean is below its floor (A1.3).

**Unimplemented or deviating, beyond the A2.5 ceiling rule that C1 admits:**
1. **§7 collapse check.** "Report the latent variance across states at each checkpoint" exists only as a single
   `collapse_ratio` on the final model in `mechanism.json`. The report never uses it, even though collapse and
   scale were the crux of §4.3.
2. **A1.5 compute-matched H@10k vs T@20k.** It is computed in `summary.json` but not reported. All three
   generalisation cells: T_comp +0.047 [−0.082, +0.175], T_len3 +0.053 [−0.118, +0.224], T_xdom −0.035
   [−0.047, −0.022]. It does not change any verdict.
3. **Sub-floor comparisons are scored.** The floor rule is per split, not per comparison. So Q5 (H 0.040 vs H-TP
   0.028) and Q8's T_xdom cell (H 0.040 vs T 0.065) compare two arms that are **both below T_xdom's own floor of
   0.119**. They are legal under the text, but they carry no information about transfer. Q5's CI
   [−0.001, +0.024] almost "hit" on a difference between two shortcut-level scores.
4. **C1's reading of A2.5** ("at least one ceiling run ≥ 0.8") was fixed after the main-grid scores were seen,
   though before any ceiling data. The rule's text says "the ceiling runs". It is disclosed and it is the less
   self-serving reading, because it keeps the misses scoreable. It is still a post-data degree of freedom.
5. **Ceiling exclusion does not affect Q7 and Q8.** Checked by inspection of `summary.json`. H>V wins on no split
   (T_enc +0.13 [−0.31, +0.57]), and H>T wins on no split.

### Attack 2: seed bimodality. **PASS** (no verdict hinges on a t-interval over bimodal data)

Per-seed differences (`own_per_seed.json`):

| comparison | differences by seed | holds on |
|---|---|---|
| Q7, H − V on T_comp | −0.057, −1.0, −0.981, −0.62, −0.993 | every seed |
| Q7, H − V on T_len3 | negative | every seed |
| Q7, H − V on T_xdom | −0.236 mean | 4 of 5 seeds |
| Q8, H − T on T_comp | 0.56, 0, 0, 0, 0 | – |
| Q8, H − T on T_xdom | −0.037, −0.027, −0.028, −0.027, −0.006 | every seed |
| Q6, V − V-TP | −0.632, −0.362, −0.116, −0.412, −0.287 | every seed |

So Q7 misses on every seed, and Q6 is negative on every seed.

**Q8 cannot reach 2 of 3 under any test,** because T_xdom goes against H on every seed.

**Caveats the report should carry:**
- **Q8's T_comp miss is power-limited.** T is exactly 0 on every seed, so H − T ≥ 0 on every seed. With
  enough seeds, a 1-in-5 generalising H would beat T on T_comp. The report's "no advantage detected" is the right
  wording.
- **The t-interval is the only route to significance.** With n = 5 pairs, an exact two-sided sign or permutation
  test cannot go below p = 2/32 = 0.0625. So every "significant" statement in the report rests on the t-interval's
  normality assumption over bounded, often bimodal, data.
- **Means hide the spread.** V s1 destabilised (val 0.29), and H's val spans 0.62–0.98. The means are over
  heterogeneous seeds.

### Attack 3: the gap diagnostic (§4.3). **FAIL as worded** (the diagnostic is correct; the reading is incomplete)

**No bug.** `gapcheck` and `tp_loss` use the same form: mean squared error over all elements, divided by the
unbiased per-dimension variance averaged over dimensions. They differ only in batch size (3,000 vs about 100), which
does not change the expectation. My own TP-form loss on a fresh mixed sample of 3,000 (rng 123) is 0.000456 for H s1,
against gapcheck's 0.0004, and 0.00302 for V s1, against 0.0031.

**My decomposition** (`own_latent.py var`) splits the variance of the TP target latents into within-domain and
between-domain-centroid parts (population variances):

| model | total mean var | within | between | between share | top-1 coordinate share | top-1 PC share |
|---|---|---|---|---|---|---|
| H s1 | 7,859 | 5,329 | 2,530 | **0.32** | 0.017 | 1.000 |
| H s2 | 5,332 | 122 | 5,210 | 0.98 | 0.025 | 1.000 |
| V s1 | 3.96e8 | 2.54e7 | 3.70e8 | 0.94 | 0.113 | 0.999 |
| V s2 | 1.99e8 | 2.16e7 | 1.77e8 | 0.89 | 0.279 | 0.999 |
| H-TP s1 | 6.51 | 3.88 | 2.63 | 0.40 | 0.007 | 0.358 |
| V-TP s1 | 0.496 | 0.412 | 0.084 | 0.17 | 0.024 | 0.142 |

**The three alternative readings the packet asked about:**
- **"One huge dimension"?** Not one *coordinate*: the top coordinate holds 2–28%. But ≥ 99.9% of the variance lies
  along **one principal direction** in every TP model, against 14–36% in the no-TP models.
- **"Between-domain spread"?** This holds for 3 of 4 TP models. In **H s1, 68% of the variance is within-domain**,
  from the bits domain alone (bits within-variance 1.48e4, mean ‖z‖ 2,670, against arr 33 and graph 26).
- **"Scale blow-up within every domain"?** No. A blow-up hits **one or two domains per seed**, and the others stay
  at normal scale. Encoder-latent norms on T_iid (`own_norms.py`):

  | model | inflated domains (mean ‖z‖) | normal |
  |---|---|---|
  | H s1 | bits 2.6e3 | arr, graph ≈ 30 |
  | H s2 | arr 3.0e3, bits 4.5e3 | graph |
  | H s3 | arr 4.0e3, bits 4.5e3 | graph |
  | H s4 | arr 4.9e3 | bits, graph |
  | H s5 | moderate (arr 177, bits 404) | graph |
  | V, all 5 seeds | bits 6e4–5e5 | – |
  | V s1, s3, s5 | graph 6.6e3–8.5e4 | – |
  | V s2, s4 | – | graph ≈ 52–69 |
  | V, every seed | – | arr 53–72 |

**The best-supported reading.** TP's mixed-batch normaliser is inflated by a **rank-1 scale blow-up of one or two
domains' latents**. This raises within-domain variance (of the blown-up domain) and between-domain spread together.
The transition's per-domain error is:
- tiny relative to a blown-up domain's own variance (H s1 bits 0.00055; V s2 bits 0.0001);
- ≥ 2× the variance in the normal-scale domains (H s1 arr 4.47, graph 2.39; H s2 graph 2.03; V s2 graph 2.19).

So "the transition does not predict within a domain" holds only for the domains that are **not** blown up. For
instance, V s1 graph-train gives 0.163 in `gapcheck.txt`, but V s1's graph is a blown-up domain (var 1.76e7). The
report omitted V's within-graph numbers ("–"), and they do not fit its sentence.

**Consequences:**
- **N1's hypothesis M5.** It is worded as "inflating the between-domain spread". It is right in 3 of 4 checked
  models, and incomplete for H s1. N1's predictions (growth in `var_den`) are agnostic to this and still test it.
- **H3-E2 candidate 2.** A "within-domain-centred" TP would **not** remove the H s1 form, because the blown-up
  domain's own within-variance is the inflated quantity. Only candidate 1 (a scale-fixed latent) closes both forms.

### Attack 4: the chain repair (§4.2). **PARTIAL; FAIL for "drifts off the encoder's manifold" as the cause**

1. **Column (d) is in-distribution 1-op accuracy.** When op 2 acts on the encoder's latent of the true intermediate,
   that is literally a 1-op graph item, which is in the training distribution. Measured on the same models:

   | model | (d) | T_iid 1-op graph accuracy |
   |---|---|---|
   | V-TP s1 | 0.9993 | 0.9962 |
   | H-TP s1 | 0.9950 | 0.9936 |
   | V s1 | 0.0583 | 0.0407 |

   "Op 2 works when it gets the encoder's latent: about 99%" adds no information beyond T_iid.
2. **All items against the primary subset does not matter here.** V-TP s1's chain gives 0.648 on primary items and
   0.613 on non-primary ones. H-TP s1 gives 0.020 and 0.029.
3. **Is it drift, or only "the second step fails on the transition's own outputs"?**
   - **For the dose-response reading.** In my interpolation probe, W = Wenc + α(W1 − Wenc), and chain accuracy falls
     monotonically as α goes from 0 to 1:
     - V-TP s1: 0.999, 0.999, 0.974, 0.825, 0.639;
     - H-TP s1: 0.995, 0.952, 0.387, 0.075, 0.022.

     So for graph, op 2's competence is local to the encoder's latents.
   - **Against "off the encoder's manifold" as the explanation** (`own_manifold.py`). I measured the nearest-neighbour
     distance from W1 to a bank of encoder latents of *all* states of the domain (graph 4,096 points, arr 480):

     | model | domain | W1 median NN distance | fresh encoder sample | latent norm | chain accuracy |
     |---|---|---|---|---|---|
     | V-TP s1 | graph | 6.07 | 0.006 | 6.8 | 0.64 |
     | V-TP s1 | **arr** | **3.87** | 0.006 | 7.6 | **1.000** |
     | H-TP s1 | graph | 95.8 | – | 81.6 | 0.02 |
     | H-TP s1 | **arr** | **72.4** | – | 75 | **0.62** |

     On arr, the step-1 output is as far off the encoder's image as on graph: an NN distance comparable to the latent
     norm. Yet composition works there. The arr-normalised gap W1 vs Wenc is 1.08 for V-TP and 2.99 for H-TP. So
     being off the encoder's manifold **does not discriminate** success from failure.
   - **What the files support.** The transition handles its own outputs only in domains where training fed it its
     own outputs (arr and bits 2-op words). Graph never did. This is the report's own "Why the transition never
     learned this" bullet, and it is the supportable claim. The §4.2 heading "fails because the transition's output
     drifts off the encoder's manifold" and §5's "closure: T_g maps the **encoder's image** into itself" are
     contradicted on arr.
4. **The "V-TP stays closer, which matches its higher chain accuracy" correlation** rests on 2 arms × 2 seeds.
   Within V-TP, the arr gap (1.08) is *smaller* than the graph gap (1.57), but the encoder's own surface-form
   variability is large for some encodings. A fresh e2 sample of the same arr state sits 1.28 variance-units from
   the target (control in `own_manifold_out.txt`). So "gap" magnitudes near 1 are partly encoder noise.

### Attack 5: multiplicity. **PARTIAL**

My own paired t-tests (df = 4, closed-form t-CDF) on the 25 exploratory comparisons in `posthoc.json`
(`own_primary_out.txt`):
- **Survive Holm at 5% (8):**
  - V-TP>T on T_comp, T_len3 and T_xdom;
  - H-TP>T on T_comp and T_len3;
  - H-TP<T on T_xdom;
  - V-TP>H-TP on T_xdom;
  - H-TP>H on T_len3.
- **Bonferroni (p ≤ 0.002):** the same, minus H-TP>H on T_len3 (p = 0.0026).
- **Do not survive:**
  - every V-TP−V cell (T_iid p = 0.006, T_xdom 0.013, T_enc 0.014);
  - H-TP>H on T_comp (0.015) and T_enc (0.029);
  - V-TP>H-TP on T_len3 (0.046);
  - V-TP<T on T_enc (0.044).

**Effect on the §2 claims:**
- **§2.1 (B1)** survives: all four headline cells.
- **§2.2 ("TP hurts in both latent types")** keeps only H on T_len3 inside the exploratory family. The V side
  rests on the preregistered Q6 comparison (V−V-TP on T_xdom, −0.362, p = 0.013), which is a single preregistered
  test and legitimately outside the family, and on preregistered Q10 (retrieval).
- **§2.3** survives for T_xdom only. "Borderline" T_len3 does not survive.

### Attack 6: compute and lr confounds. **PASS** (one sentence fails)

`results/H3E1/tune.jsonl` (tuning seed 100, 6k steps, val only). Val cross-entropy, TP arm against its no-TP twin:

| lr | H | H-TP | V | V-TP |
|---|---|---|---|---|
| 3e-4 | 0.422 | 0.052 | 0.681 | 0.293 |
| 1e-3 | 0.426 | 0.006 | 0.156 | 0.018 |
| 3e-3 | 0.860 | 0.272 | 0.156 | 0.039 |

**At every matched lr, the TP arm is far worse on val.** So "TP hurts in-distribution learning" is not an lr
artefact (one seed, 6k steps, val only). There is no matched-lr evidence for the generalisation splits.

**Domain failures appear at every lr in tuning:**
- H fails arr at both 3e-4 and 1e-3 (0.000);
- V fails bits at every lr (0.059).

**One §4.3 sentence explains noise.** It cites the mechanism as explaining "its choosing the smallest lr for H".
But H's choice was a near-tie: 0.4223 at 3e-4 against 0.4258 at 1e-3, a 0.8% difference on one seed. V's choice was
also a near-tie (0.1556 vs 0.1563). The sentence explains noise.

**Compute.** The CPU-second ordering in §2.4 matches wall time. The runs were at most 2 concurrent with 4 threads,
so `process_time` includes thread overhead. The ordering is robust.

### Attack 7: report against files. **FAIL** (the tables are right; nine sentences are not)

**What checks out.** Every number in the §1 tables, the §1 Q table, the §2 tables, the §3 per-seed table, §4.1,
§4.2's main table, §4.3's table cells and §2.4 matches `summary.json`, `posthoc.json`, `gapcheck.txt` or
`tune.jsonl` within rounding. The priors sum to 6.25. "No split under the floor, no divergence" is true.

**Contradicted or overstated:**
1. **§1: "H is the weakest of the iterated arms on every generalisation split."** False on two splits:
   - T_enc: V 0.462 < H 0.592;
   - T_xdom: H-TP 0.028 < H 0.040.
2. **§2.2: "H and V never reach 0.90 on T_iid."** False per seed: H s1 0.936 and s2 0.973. It is true only of the
   means.
3. **§3: "no-TP arms ≥ 0.99" on every domain on T_iid.** T's graph mean is 0.972 (s3 0.881), and V-TP's arr mean is
   0.9896. It is true only of H-TP.
4. **§4.2, last paragraph.** "`latent_gap` … is normalised by a variance pooled over domains, which is inflated
   10³–10⁸×" is false for `chain_T_xdom`. Those items are all graph, so its normaliser is graph-only. My
   recomputation gives 1.574, equal to `mechanism.json`'s 1.574 and to gapcheck's graph-normalised T_xdom column.
   It is true only for `chain_T_comp` (arr and bits pooled). So H's T_xdom `latent_gap` values (1.8–5.3) *are*
   comparable across arms.
5. **§4.2: "Within-domain, the gap is large in every arm."** V s1 graph-train gives 0.163 in `gapcheck.txt`. The
   §4.3 table shows "–" for V's within-graph variance and error, which hides the counterexample (Attack 3).
6. **§4.3: "TP reaches about 10⁻⁴".** The logged `train_tp_ema` at 20k spans 9.6e-6 to 9.6e-3 (H s5).
   **"Inflated 10³–10⁸×"** never states its baseline. Against the no-TP twin, V is about 4e8–2e9×.
7. **§4.3: "… because a squeezed domain is hard to decode".** The files point the other way. In V, the
   **inflated** domain is the one that fails:
   - bits is inflated in 5 of 5 seeds, with T_iid bits accuracy 0.05–0.15;
   - graph is inflated in s1, s3 and s5 (accuracy 0.04, 0.84, 0.84), and normal in s2 and s4 (1.00, 1.00).

   In H, arr is inflated in s3 and s4 (accuracy 0.03, 0.001), but H s2's inflated arr still reaches 0.95. A
   plausible mechanism, not tested: the decoder's LayerNorm maps a rank-1-dominated, huge-norm domain onto nearly one
   direction.
8. **§4.4: "correlate weakly and inconsistently … −0.53 to +0.43".** This quotes arr~graph only, and omits H s4's
   NaN. The arr~bits correlations are 0.98 (H s2), 0.99 (H s3), 0.75 (H s5), 0.74 (H-TP s5) and 0.57 (H-TP s1). So
   "no slot carries a role shared across domains" is too strong: arr and bits often share their load-bearing slots.
   Zeroing a slot is also an off-distribution intervention: the mean drop is up to 0.85, and up to 10 of 10 slots
   are "load-bearing" in H s5. So drop profiles are a weak probe of "roles".
9. **§2.3 and §4.2, minor scope slips.**
   - "Slot transfer … 0.02–0.04 on every seed" is H-TP only; H reaches 0.069.
   - "The vector's is 0.37–0.78" is V-TP only; V is 0.016–0.42.
   - "On arrangements … (V-TP: 0.995 on T_comp)" quotes `chain_T_comp`, which pools arr and bits.

---

## 3. Independent recomputation (my own method)

**Primary masks and per-seed accuracy** (`scratch/review_h3e1/own_primary.py`):
- **Method:**
  - **Permutation semantics.** I typed the op table from the `ops.py` docstring, not from `OPS` or `perm_of`, and
    used my own action function.
  - **Trained words.** Taken *empirically from the train split*, not from the config: arr 18, bits 18, graph 5,
    with max length 2, 2 and 1. No held pair appears in train.
  - **Novelty.** Equality of the faithful action on (0,1,2,3,4).
  - **Packed bits.** Decoded by my own big-endian loop.
  - **Check of the generator's answers.** All arr answers were checked against my semantics: 0 disagreements.
- **Result:**
  - The primary sizes are 1,500, 757 and 2,236, equal to `summary.json` (`n match summary.json: True`).
  - The packed bits reproduce every logged `all` accuracy.
  - The maximum difference between my per-seed primary accuracies and `posthoc.json` (3 dp) is **0**. The arm means
    equal the §1 table.
  - T_xdom identity words: 764 of 3,000.
- **The premise "primary_masks is correct" is verified.**

**Latent variance decomposition, per-domain norms, chain, interpolation and manifold distance:** Attacks 3 and 4
above (`own_latent.py`, `own_norms.py`, `own_manifold.py`).

---

## 4. Premises that are wrong or under-justified

1. **"Closure under the encoder's image" (§5, O5).** It is contradicted on arr: composition works while the step
   outputs lie far from every encoder latent (Attack 4). The candidate observation O5 should be restated as closure
   of the transition over the region it was *trained on*, which includes its own outputs. It should not be recorded
   in the encoder-image form.
2. **"Between-domain spread" as the TP exploit (§4.3, N1 M5).** It is incomplete (Attack 3). The proposed H3-E2
   remedy 2 (within-domain centring) would not close the H s1 form.
3. **"Iteration" as the isolated ingredient (B1).** T differs from the iterated arms in more than iteration:
   - it has no latent bottleneck;
   - it does not separate state tokens from op tokens (in the iterated arms the encoder never sees ops: verified,
     `encoder input contains op tokens? False`);
   - it uses a different readout.

   "Iteration" should read "the iterated, op-indexed latent-transition architecture".
4. **"Slots versus vector" (B3).** H and V differ in latent shape *and* transition type (transformer block vs
   residual MLP) *and* readout (query readout vs LayerNorm+MLP). B3 compares the bundles, not the slot component
   alone.
5. **lr selection.** Tuning was on one seed, and the H and V choices were near-ties. The disclosed pre-A2 TP masking
   is a minor additional issue.
6. **T_xdom ceiling.** Q5, Q6 and Q11 remain provisional. I did not read `results/H3E1_ceiling/` into any verdict.

---

## 5. Overall verdicts

### (A) Preregistered claim: **established with caveats**

**What reproduces.** Scoring reproduces exactly (row 2): Q1 and Q3 HIT, the rest MISS. H3-R is not supported at this
scale. Q7 and Q8 miss robustly, on every seed where it matters, and independent of the T_xdom ceiling.

**Caveats:**
- **Q5, Q6 and Q11 stay provisional** (A2.5 not implemented; C1's "at least one run" reading was fixed after the
  main-grid data).
- **Q5 and Q8's T_xdom cell compare sub-floor arms.**
- **Q8's T_comp miss is power-limited.** T ≡ 0, and H − T ≥ 0 on every seed.
- **Significance rests on t-intervals.** With n = 5 they are the only route to significance.
- **The §7 collapse check** was not implemented per checkpoint.
- **The A1.5 H@10k-vs-T@20k comparison** was computed but not reported.

### B1 (iteration drives compositional and length generalisation; T scores 0 on T_comp): **established with caveats**

**What holds.** All four headline cells survive Holm. T is exactly 0.000 on 1,500 primary T_comp items on all 5
seeds (my own decoding).

**Caveats:**
- **The ingredient is the whole architecture.** What is isolated is the iterated op-indexed transition architecture
  (bottleneck, state/op separation, readout), not "iteration" alone.
- **It does not extend to T_xdom.** H-TP is significantly *below* T there.

### B2 (TP hurts both latent types; satisfied by a degenerate solution): split verdict

- **"TP hurts": established with caveats.**
  - **Not an lr artefact.** It holds at every matched lr on val.
  - **On the generalisation splits it is largely an in-distribution failure.** H s3 and s4 cannot fit arr at all
    (T_iid arr 0.03 and 0.001), so their T_comp = 0 is underfitting, not a generalisation failure.
  - **Multiplicity.** Within the exploratory family only H on T_len3 survives Holm. The V side rests on
    preregistered Q6 and Q10.
- **"Degenerate solution, batch variance blows up while the transition does not predict within a domain": not
  established as stated.**
  - The blow-up is real and rank-1.
  - It is between-domain in 3 of 4 checked models, and within-domain in H s1.
  - Non-prediction holds only in the non-inflated domains.
  - The "squeezed domain" explanation of underfitting points the wrong way: the inflated domain is the one that
    fails in V.
  - Causal status remains untested (as the report says).

### B3 (slots give no gain and lose on cross-domain transfer): **established with caveats**

**What holds.** V-TP > H-TP on T_xdom (+0.61) survives Holm.

**Caveats:**
- **"No gain" is "no gain detected"** (5 seeds).
- **The T_len3 "borderline" does not survive** multiplicity correction.
- **The comparison bundles** the latent shape with the transition and readout architectures.
- **The §4.4 supporting claim is overstated.** Its arr~bits slot profiles often correlate at 0.7–0.99, it has a NaN
  seed, and slot zeroing is a weak probe.

### B4 (T_xdom failure located as off-manifold drift of the transition's output): **not established as stated**

**What is established:**
- Step 1 decodes correctly (≥ 0.99 for the no-TP arms).
- Op 2 fails on the transition's own graph outputs.
- Op 2's accuracy degrades monotonically along the path from the encoder latent to the transition output (my
  interpolation).
- So the failure is located at **"the transition has never been trained on its own graph outputs"**.

**What is not established.** "Off the encoder's manifold" is not the discriminating cause. The step outputs are
equally far from the encoder's image on arr, where chaining works. Column (d) is in-distribution 1-op accuracy, not
evidence.

### B5 (the op representation causally selects the transformation): **established with caveats**

**The numbers reproduce,** and the 0.045 baseline reproduces (55 of 1,227).

**But it is nearly true by construction:**
- In every iterated arm, the op token's only path into the computation is `model.op` in `step`. The encoder input
  never contains op tokens.
- 1,130 of the 1,227 swapped (domain, state, o′) triples occur verbatim in training. So "follows the swapped op"
  ≈ in-distribution 1-op accuracy: H-TP 0.997 and V-TP 0.996, against T_iid 0.999 and 0.993. For H and V
  too, the swap score (0.886, 0.659) tracks T_iid (0.815, 0.592).

**What it does not show.** That the transition is "a genuine op-indexed map, not a lookup". A (state-latent, op)
lookup table would pass this test as well. The evidence for a generic map is B1's T_comp and T_len3 generalisation,
not the op swap.

---

## 6. Ready-to-paste corrections for the report author

```
H3E1.md corrections requested by REVIEW_H3E1.md (do not silently edit; mark as corrected):
- §1: "H is the weakest iterated arm on every generalisation split" -> false on T_enc (V 0.462) and T_xdom (H-TP 0.028).
- §2.2: "H and V never reach 0.90 on T_iid" -> means only; H s1 0.936, s2 0.973.
- §3: "no-TP arms >= 0.99" per domain -> T graph 0.972; V-TP arr 0.9896.
- §4.2: latent_gap for chain_T_xdom is graph-only normalised (not pooled); only chain_T_comp is pooled.
- §4.2/§5: replace "drifts off the encoder's manifold" / "closure = T_g maps the encoder's image into itself" with
  "op 2 fails on the transition's own graph outputs, which training never fed back"; on arr the step outputs are
  equally far from the encoder image (NN distance ~ latent norm) yet composition works.
- §4.2: state that column (d) equals in-distribution 1-op graph accuracy.
- §4.3: the TP blow-up is rank-1 and hits 1-2 domains per seed; between-domain share 0.32 (H s1), 0.89-0.98 (H s2,
  V s1, V s2). Report V's within-graph numbers (V s1: var 1.76e7, error 0.163). "squeezed domain is hard to decode"
  -> in V the INFLATED domain fails (bits in 5/5 seeds; graph in s1/s3/s5). Drop "explains choosing the smallest lr"
  (0.4223 vs 0.4258 is a tie). TP loss range 1e-5..1e-2; state the 10^x baseline.
- §4.4: also report arr~bits correlations (0.57-0.99 in 5 of 10 models) and the H s4 NaN; soften "no shared role".
- §2: add Holm: 8/25 survive; of the TP-hurts cells only H-TP>H on T_len3.
- H3-E2 plan: within-domain-centred TP would not close the H s1 (within-domain) blow-up; prefer the scale-fixed latent.
```
