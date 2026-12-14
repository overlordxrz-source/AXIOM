# REVIEW_002: E002 (learned blind route selection, H1-R2)

Reviewed by an independent agent (no shared context with the author), 2026-12-14. Packet:
`research/reviews/REVIEW_PACKET_002.md`. No existing file was modified. There was no git write and no network use.
Scratch outputs are in `scratch/review_002/`:
- `replay/`, `replay_stdout.txt`
- `sdiff.py`, `sdiff2.py`
- `indep.py` and `indep_out.txt`
- `indep2.py` and `indep2_out.txt`
- `indep3.py` and `indep3_out.txt`
- `indep4.py` and `indep4_out.txt`

The heaviest job was the replay: 86 s and 67 MB RSS. The independent script took 13 s and 60 MB. No job came near
the limits.

**Repository state.**
- The final `git status --porcelain --untracked-files=all` shows only `?? research/reviews/REVIEW_002.md`. scratch/
  is not listed.
- At the start of the review, `HANDOFF.md` showed as modified (` M`). By the end it no longer did, and HEAD was
  unchanged (d425e1a).
- This reviewer never opened or wrote HANDOFF.md, so the change came from outside this review.

**Summary.**
- The claimed numbers reproduce exactly from the raw data under my own code. These include the pooled ratios, M's
  choices instance by instance, the answer counts and the zero wrong answers.
- Claim (b) "supported within scope" stands.
- Claim (a) "not met" stands, including against a fairer oracle.
- The most important caveat is AP4: both headline magnitudes (0.17× and 1.09×) depend on the budget, and only their
  signs are robust.
- Several statements in the report and the ledger claim more than the data show; they are listed below.

Overall verdict: **established with caveats**.

---

## 1. Dependency chain

### Row 1: preregistration and amendments precede the data. PASS

```
$ git log --format='%h %ci %s' -- experiments/registry.json results/E002
53448d0 2026-12-14 17:34:01 -0500 E002 confirmatory results + report ...
2fb0809 2026-12-14 17:28:41 -0500 E002 pilot results + post-pilot amendments before confirmatory run ...
7f90b26 2026-12-14 17:24:43 -0500 E002 preregistration (H1-R2) ...
```

**Ordering.**
- Both meta files record `"commit": "2fb08098…"` and `"dirty": false`, so the measurement ran with HEAD at the
  amendment commit.
- `experiments/registry.json` lies under `experiments/`, which the dirty check covers.
- This binds the order: the amendments existed before the confirmatory data. That evidence is stronger than the
  commit timestamps, which the author controls.
- The pilot meta records commit 7f90b26 and seed namespaces `e002-pilot-*`, which are disjoint from `e002-train` and
  `e002-test`.

**What changed after the results.**
- `git diff 2fb0809 53448d0 -- experiments/registry.json` only adds the `scoring` and `verdicts` blocks. No
  prediction or criterion changed.
- Between 7f90b26 and 2fb0809, `e002_route_selection.py` changed by 5 added lines. These add the
  `all_minus_tseitin_odd` population and reporting-only verdict keys. They do not touch arms, the selector or the
  metrics.

### Row 2: data produced at 2fb0809 from a clean tree. PASS

```
meta_train.json / meta_test.json: "started": "2026-12-14T17:28:44", "commit": "2fb08098398d4ea6bd9c3aaead1f96983aef3931", "dirty": false
```

The two meta files differ only in `"split"`. `git status --porcelain` shows only `HANDOFF.md` modified, so
results/, experiments/, configs/ and axiom/ all equal HEAD.

### Row 3: summary.json reproduces from raw. PARTIAL (ops exact; ns not bit-reproducible; no verdict changes)

```
$ cp results/E002/raw_*.jsonl results/E002/meta_*.json scratch/review_002/replay/
$ .venv/bin/python experiments/e002_route_selection.py analyse --config configs/e002.json --out scratch/review_002/replay
exit=0   86.28 real   66830336 maximum resident set size
$ cmp results/E002/summary.json scratch/review_002/replay/summary.json
... differ: char 38111, line 1580
$ .venv/bin/python scratch/review_002/sdiff.py ...      # structured diff
n diffs 889 ; diffs whose path lacks 'ns': 0 ; max rel diff 0.0027017561414918946
$ .venv/bin/python scratch/review_002/sdiff2.py ...
ratio keys among diffs: M-/M, M/A0b, M/A2, M/A3s, M/S* (arith, geo, pooled) + verdicts.b_net_saving_without_tseitin_odd.ns
verdict bool/ints changed: []
no_harm keys same: True True
```

**What reproduces.**
- Every ops and ops_xparse number reproduces bit for bit.
- The ns ratios that do not involve M (S\*/A0b, A3s/A0b, A2/A0b) are identical.

**What differs, and why.**
- The only differences are ns ratios that involve M or M−, by at most 0.27%. For example, pooled ns M/A2 is
  1.03859 in the summary and 1.0386 in the replay.
- **Cause:** `Selector.choose` times the tree evaluation live, using `process_time_ns` during *analysis*, and adds
  it to M's ns cost.
- Part of M's CPU cost is therefore measured in a different process, at a different time, from every other
  component.
- This is a minor methodological wrinkle. No verdict boolean or threshold outcome changes. The report's ns numbers
  are a single draw of this noise.

### Row 4: test suite. PASS

```
$ .venv/bin/python -m pytest -q -p no:cacheprovider
39 passed in 1.24s
```

I read `axiom/selection/features.py`. It touches only the `SurfaceCNF` / `SurfaceGraph` objects and charges every
loop. I did not audit the leakage test itself.

### Row 5: correctness counts. PASS

From `scratch/review_002/indep_out.txt`, produced by my own code:

```
A0b answered 1077 wrong 0 unverified 0
A3s answered 1112 wrong 0 unverified 0
S*  answered 1112 wrong 0 unverified 0
M   answered 1112 wrong 0 unverified 0
M-  answered 1112 wrong 0 unverified 0
any route, any test instance: answered-and-wrong 0 ; self_check FAIL 0
verdict statuses over all ok route runs: {'certified': 1604, 'cross-checked': 61}
non-ok non-refusal statuses: {('tseitin_odd','csp.direct','budget'): 35, ('tseitin_flip','csp.direct','budget'): 4}
M unanswered: tseitin_flip (34,i0) (40,i0) (40,i3) (40,i6): chose xor_gauss -> refused -> direct censored
truth None count: 4
```

- 1116 − 1077 = 39 = 35 + 4 censored direct runs.
- M's 4 unanswered instances are exactly the 4 tseitin_flip instances that no route answered.
- The 61 "cross-checked" verdicts are all tseitin_odd UNSAT answers from csp.direct, checked by the oracle's naive
  DPLL rather than certified. They affect only A0b's answered count.

---

## 2. Attack points

### AP1: arm composition. PASS (one minor caveat)

My code (`indep.py`) imports nothing from the repo. It recomposes A0b, A2, A3s, S\* and M from the raw route
records, and it reproduces every pooled ops point estimate to 5 decimals (section 3).

- **(a) Shared parse.**
  - The parse is charged once: the direct route's parse plus each walked route's `total − parse`.
  - `measure` asserts that the parse is identical across routes.
- **(b) Detection.**
  - `detect_extra_ops > 0` on every graph test text and `== 0` on every CSP text.
  - All blind arms pay it, including A0b. A2 does not (see AP3).
- **(c) Fallback.**
  - A refused, censored or self-check-failed route adds direct's non-parse cost.
  - A refused xor_gauss has already paid for its `encode` (literal codes), and direct pays it again.
  - This slightly overcharges the walking arms. It is conservative against M, S\* and A3s.
- **(d) ns composition.**
  - `ns` is the median of 3 total times, while `ns_stages_last.parse` comes from the last run.
  - For A0b the mix cancels exactly.
  - For walking arms, the last-run parse ns differs across the routes of one instance by a median of 3.8%, a p90 of
    20% and a maximum of 155% (timer quantisation is 1 µs on small instances).
  - In 3 route runs the median total is below the last parse, and the cost is clipped to 0.
  - This is noise of a few percent on small instances. It cannot move pooled ns ratios dominated by large
    instances, and it cannot flip the M/S\* ns CI [0.950, 0.984].
- **Caveat:** the M ns cost includes live re-timed tree evaluation (Row 3).

### AP2: leave-one-encoding-out and seeds. PASS

**Seeds.** Seeds come from `derive_seed(tag, split, family, stratum, size, i)` (SHA-256), with split strings
`e002-train` and `e002-test`, so the seeds are disjoint.

**Folds.** My folds train only on train records whose encoding differs from the test encoding (asserted in my code).
Training sizes:
- 572 records for CSP-encoding folds
- 688 records for graph-encoding folds

**Exact twins.** I matched on stratum, size, all features and every route's op count:

```
test instances with an exact train twin: 3  (tseitin_even n=4, 6, 8)
of which a twin is in the scoring fold (other encoding): 0
```

The 3 twins have the same encoding as the test instance, so leave-one-encoding-out excludes them from the scoring
model.

**Looser match (no leak).** Dropping the two polarity-sensitive features gives 284 cross-fold matches, almost all of
them Tseitin. These are not leaks: a Tseitin formula on a regular graph of a given size has the same polarity-free
feature vector whatever its charges. As the preregistration said in advance, the encoding hold-out is nearly vacuous.

### AP3: A2 is not a true lower bound for blind arms. PASS ((a) NOT MET survives)

**Why A2 is optimistic.**
- A2 skips detection.
- A2 also skips the chosen route's `recognise` stage. For xor_gauss that stage contains `recover_xors`, which builds
  the XOR system: 28% of xor_gauss ops on tseitin_odd (mean 848 of 3052).
- So A2 is optimistic, and M/A2 is inflated.

**A fairer oracle.** I computed A2′: the cheapest verified-correct route, including its own recognise cost and
detection.

```
M/A2' all ops  1.11469 [1.07575, 1.20097]      (M/A2 = 1.12343 [1.08189, 1.22146])
by family: csp 1.1153 (vs 1.1243), graph 1.1036 (vs 1.106)
```

The upper CI is 1.20, still above 1 + ε = 1.15, so the H1-R2(a) NOT MET verdict does not depend on A2's free
recognition.

### AP4: censoring. PARTIAL (answer counting is correct; the magnitudes depend on the budget, in both directions)

**Answered counts are correct.**
- An arm whose final route is censored counts as unanswered (`status == "budget"` is not answered).
- No censored run is counted as answered (Row 5).

**The magnitudes depend on the budget.** Run by `scratch/review_002/indep4.py`, which scales each censored run's cost
in A0b *and* in every arm whose final route is that same censored direct run:

```
all: sum A0b 2.3798e+08, censored share 0.8194 (39 runs); sum M 4.1394e+07, censored share 0.4832 (4 runs); ratio 0.17394
   censored cost -> 1e6: 0.3098 ; 2.5e6: 0.2235 ; 1e7: 0.1418 ; 5e7: 0.1111 ; 1e9: 0.1030 ; limit 4/39 = 0.1026
   absolute saving sum(A0b - M) = 196581857 (invariant to the censored cost)
all_minus_tseitin_odd: sum A0b 3.7389e+07, censored share 0.5349 (4 runs); sum M 4.0836e+07, censored share 0.4898 (4 runs); ratio 1.09219
   censored cost -> 1e6: 1.1612 ; 2.5e6: 1.1259 ; 1e7: 1.0601 ; 5e7: 1.0159 ; 1e9: 1.0009 ; limit 1.0
   absolute excess sum(M - A0b) = 3446969 (invariant)
censored per cell: tseitin_odd 30: 11/12, 34: 12/12, 40: 12/12; tseitin_flip 34: 1/12, 40: 3/12
```

An earlier draft of this review scaled only A0b. That was wrong and is superseded by the figures above.

**What the numbers show.**
- **The 4 flip twins are in both sums.** Their censored direct run is the final route of both A0b and M, so they
  are 48% of M's sum.
- **The magnitude is not a bound in either direction.**
  - Raising the true cost of tseitin_odd's direct runs lowers the pooled ratio.
  - Raising the flip twins' cost pulls the ratio towards 4/39.
  - So the registry premise "censored direct runs make M/A0b an upper bound (conservative for a saving)" is
    under-justified. It is right about the sign, not about the size.
- **The signs are robust.** The censored cost is the same run in both arms, so it cancels in sum(A0b − M). The
  pooled saving of 1.97e8 ops is a lower bound on the true saving (tseitin_odd's direct runs cost at least the
  budget). Without tseitin_odd, M's excess of 3.4e6 ops does not depend on the censored cost.
- **0.17× is a statement at budget 5e6, not a property of the task.** Over the scaled budgets above it would lie
  between about 0.10 and 0.31.
- **"1.09× direct" outside tseitin_odd overstates the harm's size.** Half of that A0b sum is 4 censored runs. With
  a larger budget the ratio tends to 1. Its sign (M costs more), and so Q13, is robust. Its size and CI (1.06–1.16)
  are conditional on the budget.
- The report headline and ledger rows state "0.17×" and "1.09×" as point values without naming the budget.

### AP5: feature cost charging. PARTIAL (the no-harm failure is robust; the stated cause is incomplete)

**Overhead with generic features only.**

```
overhead/A0b median: M 0.3259 (summary 0.3259), M- (generic features only) 0.1307 ; p90 M 0.5310, M- 0.1951
```

The group features are charged w² + 1 per clause. They account for most of the 33%. The generic charge (one op per
literal plus clause header plus a 2n pass) is about one more read of the input, which is defensible.

**No-harm without the group features.** Per stratum, geometric M−/A0b, ops, upper CI:
- csp_2sat 1.167
- csp_2sat_dense 1.193
- csp_3sat 1.152
- csp_mixed 1.185
- graph_hops 1.140
- graph_shortest 1.124
- graph_widest 1.121
- tseitin_even 1.217
- tseitin_flip 1.229

All nine exceed 1.10, so the no-harm failure at τ = 0.10 holds without the group features.

**New finding: feature cost is not the whole story.** I removed all feature and tree cost from M, keeping its route
choices ("decision-only M"):

```
pooled decision-only M / A0b: 0.15927 [0.09982, 0.22242]; outside tseitin_odd 1.00294 [1.00143, 1.00538]
pooled decision-only M / S*:  1.00537 [1.00317, 1.00999]
per stratum, arithmetic, decision-only M / S*: csp_2sat 1.2015 (+629,945 ops); csp_2sat_dense 0.9313; csp_3sat 0.8475;
  csp_mixed 0.8691; tseitin_* ~0.999-1.000; graph 1.0000
```

- **M's choices are worse than S\*'s in ops even when the features cost nothing.** The loss comes from csp_2sat.
  - M sends 112 of 120 csp_2sat instances to direct.
  - Yet in ops 2sat_scc is 12–28% cheaper at n ≥ 128, and 22–28% cheaper at the extrapolated sizes 1024–4096.
  - 589k of the 630k ops lost come at those extrapolated sizes (`indep3_out.txt`).
- **What the trees look like.** The per-route trees split almost only on size (`log2_m`, `log2_n`) and on
  `pol_imb`. No fold ever splits on `m_over_n`, which separates sparse from dense 2-SAT.
  - This is *consistent with* independent log-cost regressors resolving size rather than a 10–30% difference
    between routes.
  - That this causes the loss is my inference: `log2_m` and `log2_n` together carry m/n.
  - Either way, part of "learning adds nothing" in ops is decision quality, not only the cost of looking.
- **Where the report goes wrong:** this contradicts its common-cause statements:
  - "All five misses share one cause" (feature cost).
  - "Everywhere else the feature pass costs more than any decision it improves".
  - Q4's miss in ops would occur even with free features: the decision-only M/S\* CI excludes 1.
- **Q5 and Q8 are feature cost**, as the report says. Q5 is geometric; decision-only geometric M/S\* in ops
  (`indep4_out.txt`):

  | stratum | decision-only M/S\* | with feature cost |
  |---|---|---|
  | csp_2sat_dense | 0.908 [0.894, 0.922] | 1.28 |
  | csp_mixed | 0.853 [0.846, 0.858] | 1.17 |
  | csp_3sat | 0.839 [0.833, 0.845] | 1.21 |
  | tseitin_even | 0.9994 | |

  Q5 would have hit with free features.

### AP6: prediction scoring. PASS as written; CAVEAT on how the score is presented

**Scoring checked against summary.json:**

| prediction | data | scored |
|---|---|---|
| Q4 | M/S\* CIs: ops [1.065, 1.178], xparse [1.070, 1.226], ns [0.950, 0.984]; none includes 1 | MISS, correct |
| Q5 | geometric M/S\* ops CIs: csp_2sat_dense [1.263, 1.298], tseitin_even [1.391, 1.414], csp_mixed [1.162, 1.177], csp_3sat [1.199, 1.211]; all above 1 | MISS, correct |
| Q8 | M−/M [0.925, 0.968] excludes 1 | MISS, correct |
| Q1, Q2, Q3, Q9, Q10, Q11, Q12, Q13 | match the data | as stated |

**Timestamps.** The amendments precede the data, bound by the commit hash recorded in the meta (Row 1).

**Caveats on the score.**
- **Q12 and Q13 restate what the pilot already showed** (registry pilot_facts: pilot M/S\* 1.08 [1.04, 1.23] ops,
  ns 0.986 [0.951, 0.997], and M/A0b > 1 on all nine non-odd strata). Their hits carry little information. The
  score on the predictions registered before the pilot is **6/11** (Q1, Q2, Q6, Q9, Q10, Q11). Report both 8/13 and
  6/11.
- **Q6's hit depends on τ being tightened after the pilot.** The pilot had shown about 31% median overhead, so at
  τ = 0.10 a violation on every stratum was near-certain. At the rule value τ = 0.80 there are zero violations
  (`no_harm_violations_at_rule_tau = {}`). Q6 would then MISS and Q7 would HIT, so the count is unchanged. The report
  correctly calls Q6 "uninformative".

### AP7: wording. FAIL on several specific statements (none changes a verdict)

1. **The headline "0.17× the cost of always-direct" and "1.09× direct without tseitin_odd"** (report paragraph 1;
   ledger row 1). Both should name the budget.
   - 82% of A0b's sum, and 48% of M's, are runs censored at 5,000,001 ops.
   - Only the signs are robust to the budget (AP4).
2. **"A hand-ordered walk does as well" / "the hand-ordered walk achieves the same"** (ledger row 1; registry verdict;
   report verdict table).
   - True in pooled ops: M/A3s 0.997 [0.961, 1.019].
   - In CPU, M beats A3s: 0.950 [0.908, 0.968].
   - On graph_hops, A3s costs 7.04× direct.
   - Suggested wording: "the hand-ordered walk matches it in pooled ops".
3. **"Cause: full-pass features cost a median 33%…"** (ledger row 2) and **"All five misses share one cause"**
   (report).
   - Incomplete. With free features, M's choices still cost 1.005× S\* in ops [1.003, 1.010] because of csp_2sat
     (AP5).
   - The 33% median also includes the group features (w²-charged). Generic features alone cost a median 13%.
4. **"NEGATIVE RESULT (within scope)"** (ledger row 2).
   - Not on the ledger's own verdict scale (SUPPORTED WITHIN SCOPE · REVISE · INCONCLUSIVE · CONTRADICTED ·
     FALSIFIED WITHIN SCOPE).
   - The registry's own wording, "learning pays: NOT SUPPORTED", is the accurate form. On the scale, the "learning
     pays" sub-claim is closest to INCONCLUSIVE (opposite robust signs across accountings).
5. **"No-harm fails on 9 of 10 strata"** (report and registry). This is accurate at τ = 0.10. It should state beside
   it that:
   - τ was tightened after the pilot;
   - the rule value 0.80 gives 0 violations.
6. **Prediction score "8/13"**: add "6/11 on the predictions registered before the pilot" (AP6).

**Wording that is accurate:**
- The report avoids "discovery" and "learning pays".
- It says "dispatch, not discovery" and "H1-R3, H2, H3 untouched".
- Its per-stratum table matches summary.json in every cell I checked: M/A0b, M/S\* in ops and CPU, A3s/A0b, and the
  CIs quoted in the text.
- The tree inspection holds:
  - `pol_imb` is 0 on every tseitin_odd and tseitin_even training instance, and 0.12–0.48 on csp_3sat.
  - Every xor_gauss tree splits on `pol_imb` 5 times.
  - The group features appear in only one fold's trees (scheduling) and never change a choice.

---

## 3. Independent recomputations

Script: `scratch/review_002/indep.py`. It imports nothing from `axiom/` or `experiments/` and contains:
- my own answered rule, walk, A0b, A2 and A2′ functions;
- best-static enumeration per fold;
- my own numpy CART (max_depth 4, min_leaf 8, log target, ties to the lowest feature and then the lowest threshold);
- tree-op charging;
- a stratified bootstrap (2000 reps, numpy seed 12345, different from the repo's RNG).

| quantity | own point (own CI) | summary.json |
|---|---|---|
| all, ops, M/A0b | **0.17394** (0.1156, 0.2360) | 0.17394 [0.114, 0.23272] |
| all, ops, M/A2 | 1.12343 (1.0812, 1.2176) | 1.12343 [1.08189, 1.22146] |
| all, ops, M/S\* | 1.098 (1.0649, 1.1695) | 1.098 [1.06529, 1.17759] |
| all, ops, M/A3s | 0.99677 | 0.99677 |
| all, ops, M−/M | 0.95321 | 0.95321 |
| all, ops, S\*/A0b · A3s/A0b · A2/A0b | 0.15842 · 0.1745 · 0.15483 | identical |
| all_minus_tseitin_odd, M/A0b | **1.09219** (1.0624, 1.1547) | 1.09219 [1.06134, 1.16256] |
| all_minus_tseitin_odd, S\*/A0b | **0.99752** (0.99444, 0.99945) | 0.99752 [0.9944, 0.99947] |
| all_minus_tseitin_odd, A2/A0b | **0.9777** (0.96186, 0.98498) | 0.9777 [0.96043, 0.98516] |
| all, ops, M/A2′ (fair oracle; new) | 1.11469 (1.0758, 1.2010) | n/a |
| per-stratum geometric M/A0b and M/S\* (ops, all 10 strata) | identical point estimates; CI endpoints within 0.004 | |

**Other checks:**
- **S\* per fold:** csp = [2sat_scc, xor_gauss] and graph = [] in all 6 folds, matching `summary.folds`.
- **Choices:** my per-stratum choice tables for M and M− are identical to `summary["choices"]`.
- **Packet claim 5, checked per instance:** M and M− choose the same route on **0 differing of 1116** test
  instances.
- **Answers:** A0b answers 1077 and every blind arm 1112. There are 0 wrong and 0 unverified for any arm, and no
  answered-and-wrong route run anywhere in the test split.

My CI endpoints differ from the repo's only by Monte Carlo noise (≤ 0.008). No threshold verdict is near enough to
flip:
- (a) upper CI 1.218 vs 1.15
- (b) upper CI 0.236 vs 1
- outside tseitin_odd lower CI 1.062 vs 1

---

## 4. Premises

**1. Oracle verifiers on csp_3sat, tseitin_flip and graph_widest: not re-reviewed (not in my scope).**
- All 1665 answered route runs are certified or cross-checked; none is wrong.
- The 61 tseitin_odd direct UNSAT answers are only "cross-checked" by a naive DPLL. This affects A0b's answered
  count, not M's.

**2. Op-unit comparability across algorithms: under-justified for the "learning vs static" question.**
- The ops and CPU accountings disagree in sign on M/S\* and on csp_2sat_dense (SCC is cheaper in ops but slower in
  CPU).
- So which route is "right" on 2-SAT depends on the unit. The charter's "no robust direction" handling of this is
  appropriate.

**3. The bootstrap is stratified by cell.**
- It cannot represent uncertainty from the budget.
- In tseitin_odd cells 34 and 40, every direct run is censored at the same 5,000,001 (12/12), so A0b has zero
  bootstrap variance there. Cell 30 is 11/12 censored.
- The CI on the headline ratio is therefore conditional on the budget, and narrower than an honest uncertainty about
  "the saving".

**4. The preregistration's censoring premise ("censored direct runs make M/A0b an upper bound, conservative for a
saving") is under-justified** (AP4).
- It holds for the sign: the absolute saving is a lower bound.
- It fails for the ratio. The 4 censored flip-twin runs are in both sums, so a larger true cost pushes the pooled
  ratio *towards* 4/39 ≈ 0.10, and pushes the ratio without tseitin_odd towards 1.
- The ratio is neither an upper nor a lower bound in general.

**5. The tree model is a design premise** (independent per-route regressors on log cost, depth 4). AP5 shows it does
not resolve within-family route differences of 12–28% on 2-SAT. This limit is frozen by design, and E002b should
take it into account. It should not be read as "features are too expensive".

---

## 5. Overall verdict: **established with caveats**

**Established as stated.** These are reproduced exactly by independent code:
- H1-R2(b) SUPPORTED WITHIN SCOPE: pooled M/A0b < 1 in all three accountings; 0 wrong; 1112 ≥ 1077 answered.
- It is carried entirely by tseitin_odd: 1.092 [1.061, 1.163] without it.
- H1-R2(a) NOT MET at ε = 0.15. This also holds against a fair oracle (1.115 [1.076, 1.201]).
- Learned vs static has no robust direction.
- M and M− make identical choices on every instance.
- The score is 8/13 as written.

**Caveats to record with it:**
1. **Both pooled magnitudes depend on the budget; only their signs are robust.**
   - 82% of A0b's sum and 48% of M's are runs censored at 5e6 ops.
   - The pooled 0.17× would lie between about 0.10 and 0.31 over plausible budgets.
   - The 1.09× without tseitin_odd tends to 1 as the budget grows. Half of its A0b sum is 4 censored flip twins.
   - The absolute saving (all) and the absolute excess (without tseitin_odd) do not depend on the censored cost.
   - The registry's "upper bound" premise is right only about the sign.
   - The CIs are conditional on the budget.
2. **The stated cause of the learned-vs-static result is incomplete.**
   - With features free, M's decisions still cost 1.005× S\* in ops [1.003, 1.010].
   - The loss is csp_2sat: M sends it to direct, although SCC is 12–28% cheaper at n ≥ 128 (22–28% at the
     extrapolated sizes).
   - This is consistent with trees that split on size and never on m/n.
   - Revise "All five misses share one cause" and the ledger's "Cause: …".
3. **Present the score as 8/13 as written and 6/11 on the predictions made before the pilot.** Q12 and Q13 restate
   pilot facts.
4. **The no-harm "fails 9/10" holds at τ = 0.10, which was set after the pilot.** At the rule value 0.80 there are
   zero violations. The failure does survive dropping the group features (M−).
5. **"The hand-ordered walk does as well" holds in pooled ops only.** In CPU, M beats A3s (0.950 [0.908, 0.968]),
   and A3s is 7× direct on graph_hops.
6. **The ledger verdict "NEGATIVE RESULT" is off-scale.** Use the registry's "learning pays: NOT SUPPORTED" or
   INCONCLUSIVE.
7. **M's CPU (ns) numbers are not bit-reproducible** (≤ 0.27%), because tree evaluation is re-timed at analysis.
   They are otherwise reproducible.
8. **A2 skips detection and route recognition, including XOR-system recovery.** M/A2 is therefore slightly inflated.
   The verdict is unaffected.

### Ready-to-paste corrections for the author

Append these as new rows. Per the ledger rules, do not edit the existing rows.

```
H1_ledger.md (new row, append-only), H1-R2 / E002, source research/reviews/REVIEW_002.md:
  reviewed by an independent agent: (b) SUPPORTED WITHIN SCOPE and (a) NOT MET reproduce exactly.
  Caveats: 0.17x (and 1.09x without tseitin_odd) are values at budget 5e6 ops; 82% of the A0b sum and 48% of the
  M sum are budget-censored runs, so the signs are robust and the magnitudes depend on the budget (0.17x lies in
  about 0.10-0.31 over plausible budgets; 1.09x tends to 1). The hand-ordered walk matches M in pooled ops only
  (M beats it in CPU, 0.950).
H1_ledger.md (new row), H1 (general) / E002: replace off-scale "NEGATIVE RESULT" by "learning pays: NOT SUPPORTED
  (INCONCLUSIVE: opposite robust signs)". Cause revised: feature cost (median 33%, 13% for generic features alone)
  plus decision quality. With free features M still costs 1.005x S* in ops [1.003, 1.010]. The excess comes from
  csp_2sat, where M chooses direct although SCC is 12-28% cheaper at n >= 128; consistent with trees that split on
  size and never on m/n.
E002.md / registry scoring: add "6/11 on predictions registered before the pilot (Q12, Q13 restate pilot facts)";
  beside "no-harm fails 9/10" add "tau tightened post-pilot; 0 violations at the rule value 0.80".
```
