# Review · X1c (transfer when checking an answer costs as much as solving)

Reviewed by an independent agent, 2026-12-16. The agent had a fresh context and did not produce the work. Inputs: `research/reviews/PACKET_X1c.md`, `research/experiment_reports/X1c.md`, `research/preregistrations/X1c.md`, `experiments/x1c_predict.py`, `experiments/x1c_score.py`, `experiments/x1c_envelope.py`, `experiments/x1_transfer.py`, with `X1.md` and `REVIEW_X1.md` as context.

All reviewer outputs are in `SCRATCH=/private/tmp/claude-501/s/351255351757/scratchpad/x1creview`. That directory is outside the repo, so the outputs are not durable. The reviewer modified no repo file apart from creating this one, made no git writes, and used no network.

**Overall verdict: established with caveats.** Every packet row replays byte for byte. The registered outcomes stand as scored: C-a to C-e hit and C-f missed, and the miss is robust. The parity mechanism is confirmed instance by instance. The post hoc "narrow band" conclusion is specific to the 50% decoy prior and this instance mix, and several sentences claim more than the data show. The caveats are listed at the end.

## Packet rows

|Row|Verdict|Evidence (exact output)|
|---|---|---|
|1 Stamp|**PASS**|`SCRATCH/stamp.txt`: four `Verification: OK` lines; `Time stamp: Dec 17 03:29:49 2026 GMT` (digicert) and `Dec 17 03:29:50 2026 GMT` (sectigo). The stamp covers only the protocol markdown. The runner and scorer are not hashed in it, but they were committed together with it in 006649b (22:29:49 −0500 = 03:29:49Z). The raw output followed in 6061b8c (22:30:08), which fits the 4.7 s runtime measured here.|
|2 Self-test|**PASS** (but see attack 1c)|`SCRATCH/selftest.txt`: `x1c self-test passed`|
|3 Raw|**PASS**|`cmp` reports no difference; sha256 `bdde58fe…6251675` for both files; 1680 rows; replay time 4.70 s (`SCRATCH/run.time`)|
|4 Score|**PASS**|`SCRATCH/score.json` is byte-identical to `results/X1c/main/score.json`. Hits `{"C-a": true, "C-b": true, "C-c": true, "C-d": true, "C-e": true, "C-f": false}`, `stop_rule_fired false`, `try_decoy_error {"2": 0.525, "4": 0.525, "6": 0.45}`|
|5 Envelope|**PASS**|`SCRATCH/env.json` is byte-identical to `envelope_posthoc.json`. Switches at λ/L = 2.377 (DET-FRESH-8), 4.099 (DET-WALK-32), 4.143 (DET-FRESH-32) and 7.248 (DIRECT)|

**Own recomputation.** `SCRATCH/recompute.py` works from the raw rows without the repo scorer. It reproduces every route total exactly: DIRECT 983,040/0, REDUCE 1,624/59, TRY 3,360/100, DET-WALK-8 206,639/39, DET-FRESH-8 264,492/32, DET-WALK-32 499,537/18 and DET-FRESH-32 567,414/14. It also reproduces the clean-instance REDUCE median of 6 in each of E0, E1 and E2 (by k: 4, 6, 7–8, 9–10) and the DET-WALK-8 clean medians of 148 (E0, E1) and 396 (E2). `SCRATCH/envelope_prior.py` builds the envelope independently, by brute force over all pairwise crossings, and gets the same breakpoints.

## Attack points

### 1. Is the parity argument right? — **PASS (with two wording issues)**

**Derivation.** On a decoy, action i* applied to a hidden state x gives x ⊕ col_{i*} ⊕ δ(x)·e_b, where δ(x) = 1 if and only if the m mask bits of x are all 0. Every other term is a translation, so the true final state is x₀ ⊕ Σ_{odd} col_i ⊕ (N mod 2)·e_b, where N counts the defect events along the true path.

- TRY reads d_{i*} at s. Its answer therefore carries the term [i* used an odd number of times]·δ(x₀)·e_b, and it is wrong if and only if N mod 2 ≠ [i* odd]·δ(x₀).
- REDUCE carries (N_r mod 2)·e_b, where N_r counts the defect events on its own path of at most k steps. It is wrong if and only if N_r ≢ N (mod 2).

N is roughly Poisson with mean μ ≈ (L/k)·2^−m, and P(N odd) = (1 − e^{−2μ})/2. The smallest μ in the grid is about 3 (k = 20, m = 6), which gives ≥ .499. The predicted rate is therefore 1/2 in every cell, for both TRY and REDUCE.

**Instance-level check.** `SCRATCH/parity.py` rebuilds all 120 decoy instances and evaluates this condition with the reviewer's own dynamics. It **predicts the observed correctness of TRY and REDUCE on 240 of 240 instance-routes**. The mean N per cell ranges from 3.0 (k = 20, m = 6) to 125.8 (k = 8, m = 2).

**Fresh simulation.** 400 instances per (k, m), seed "rev":

- TRY error is .453–.565 and REDUCE error is .475–.557.
- The outlier, k = 20 with m = 6, regressed to .510 ± .009 at n = 3,000. At k = 8 with m = 6 the n = 3,000 value is .481.

The observed .525/.525/.45 per m (n = 40, z = +0.32, +0.32, −0.63 against 1/2) and the per-cell counts of 2–7 out of 10 fit a true rate of 1/2. C-b's band of [.35, .65] holds.

Wording issues:
- (a) The report's "wrong exactly when the number of defect events along the true path is odd" is not the condition for TRY. The condition is that the parities of the true path and the transferred path differ. The protocol states this correctly.
- (b) "Predicted before running" is true of the confirmatory run only. The pilot was committed with the protocol, and it already showed TRY wrong on 2/5 and 3/5 decoys (`SCRATCH/pilot.txt`).

**1c. The self-test's decoy control expects the wrong rate.** `selftest()` asserts `wrong >= 15` out of 20 at m = 1, k = 8, L = 500. It observes 16/20. The reviewer's simulation at exactly these settings gives a rate of .481 (n = 1,000). Under that rate, P(X ≥ 15) = .014 and P(X ≥ 16) = .004 (`SCRATCH/extra.txt`, `SCRATCH/m1.txt`). The frozen self-test was therefore written expecting most answers to be wrong, which contradicts the protocol's own 1/2 analysis. It passes only on a lucky draw or on a chosen seed set; the reviewer cannot tell which. As a control it is invalid. It does not affect the registered run, so it is not blocking.

### 2. Leakage and query accounting — **PASS (one small overcharge)**

`hidden_run` matches the dynamics of `Box.apply` line for line: XOR with `cols[i]`, then the extra flip when `i == decoy[0]` and `x & mask == 0`. Three checks confirm this empirically:

- DIRECT, which goes through `apply`, is correct on 240 of 240 instances.
- The reviewer's independent `step()` reproduces every decoy outcome.
- The stop rule did not fire.

A grep of `x1c_predict.py` finds `cols`, `decoy`, `s_hidden` and `enc` only in `hidden_run`, in the truth computations in `main` and in the self-test. No route reads hidden state.

Accounting:
- A fresh `Box` is built per route, so `q` starts at 0. Box and word are regenerated identically from the same seed string, so all routes see the same instance.
- Truth is not charged. Every route action goes through `apply`/`run`.

**Overcharge.** `trans_ok(box, [box.s]+ys, d)` re-tests s right after d was read at s. That test passes by construction and costs k queries in every DET run, 3,360 per route in total. Removing it moves the band only slightly, from 2.377–7.248 L to 2.347–7.307 L (`SCRATCH/extra.txt`). The bias runs against detection.

### 3. Is C-c's "FRESH better" real? — **PARTIAL (a registered hit, with no statistical support)**

On m = 4 and 6 decoys, paired by instance:

|t|WALK accepts|FRESH accepts|discordant pairs|exact McNemar p|
|---|---|---|---|---|
|8|69/80|61/80|15 WALK-only, 7 FRESH-only|0.134|
|32|37/80|32/80|18 WALK-only, 13 FRESH-only|0.473|

The registered hit is scored correctly, but the evidence is consistent with no difference at all.

**Per query the comparison is mixed.** Mean detection overhead per instance (all instances, DIRECT fallback excluded) is 195 for WALK-8 against 249 for FRESH-8, and 682 for WALK-32 against 862 for FRESH-32.

On the envelope, FRESH-8 appears (2.38–4.10 L) and WALK-8 never does. However, WALK-32 enters before FRESH-32, which points the other way. The report's "FRESH-8 enters before WALK-8" is literally true only in the sense that WALK-8 never enters. On clean instances FRESH states are exactly uniform and independent of s, because a random subset of an invertible column set is uniform. The premise "nearly independent" is therefore sound.

### 4. Envelope correctness and sensitivity to the prior — **PARTIAL (computed correctly; the band is fragile)**

The committed algorithm walks the lower envelope of the lines q + λ·e correctly, and its breakpoints match the reviewer's brute force. The reviewer computed per-instance expected cost by reweighting the clean group (160 instances per route) and the decoy group (120 per route) (`SCRATCH/envelope_prior.txt`):

|Decoy prior / subset|REDUCE best up to|DET routes|DIRECT from|
|---|---|---|---|
|10%|4.74 L|FRESH-8, then WALK-32 (13.3 L), then FRESH-32 (15.4 L)|**58.7 L**|
|50% (reproduces report)|2.38 L|FRESH-8, then WALK-32, then FRESH-32|7.25 L|
|90%|2.11 L|FRESH-8 only|2.38 L|
|50%, k = 8 only|1.80 L|FRESH-8, then FRESH-32|29.5 L|
|50%, k = 16 only|3.97 L|WALK-32|4.02 L (band almost empty)|
|50%, m = 2 decoys only|2.11 L|WALK-8, then WALK-32|never (WALK-32 makes 0 errors and costs less than DIRECT)|

A paired bootstrap over instances at the 50% prior (2,000 resamples, `SCRATCH/boot.txt`) gives these 95% intervals:
- Lower edge: [1.83, 3.14] L, median 2.31.
- Upper edge: [5.47, 12.33] L, median 7.50.

**The C-f miss is robust.** In 0 of 2,000 resamples is a DET route best at λ = L.

The upper edge is roughly (L − q_DET)/(π·e_DET|decoy), so it scales like 1/π. "Not much less and not much more", "a few direct solves" and "narrow band" therefore hold only at π ≈ 0.5 or higher. At a 10% decoy prior, detection pays from about 5 L to about 59 L.

Process note: the reviewer's first, floating-point bootstrap did not finish within 2 minutes and was stopped. Its likely cause is a non-advancing λ at a floating-point tie. Rerun with exact fractions, it finished in seconds. The reviewer did **not** test whether the committed `x1c_envelope.py`, which uses the same float update, can hang. It terminated on the registered data.

### 5. Report wording — **FAIL (wording needs changes; no registered outcome changes)**

|Report sentence|Problem|Suggested wording|
|---|---|---|
|"In X1 (search), the nonlinear presentation cost 5–9× more than the affine one … here … both cost 6 queries"|It misquotes X1, whose ratios are 3.63, 3.63, 4.85 and 9.1 at k = 8–20. It also compares SYS with detectors charged (X1) against REDUCE with no detector (X1c). Charged like for like, DET-WALK-8 here costs 396 vs 148 (2.7×) on E2 vs E1.|"Without detection, the group mechanism costs the same under both presentations here (median 6 queries), whereas in X1 the try-then-verify route cost 15.6× more under E2 at k = 16. With detection charged, the gap here is 2.7× (DET-WALK-8, 396 vs 148)."|
|"Accessibility depends on the task, not only on structure and presentation"|Defensible as an observation in this toy. Note that REDUCE's exactness on E2 is guaranteed by construction (the dynamics are commuting involutions in hidden coordinates), not discovered.|"In this toy the relative value of the two supplied mechanisms depended on the task …"|
|"transferred answer is wrong exactly when the number of defect events along the true path is odd"|Wrong condition (attack 1a).|"… wrong exactly when the number of defect events on the true path and on the transferred path differ in parity"|
|"Before running, the analysis predicted …"|The pilot had already shown 5/10 (attack 1b).|"Before the confirmatory run (the pilot had shown 5/10) …"|
|"A near-miss analogy gives a coin flip, not a systematic error"|Acceptable across random words. Each instance is deterministic.|"… is wrong on about half of random instances, with no systematic bias"|
|"An almost-right analogy can therefore be worse than a confidently wrong one: it is right just often enough to pass casual checks."|Never tested. No "casual check" was measured. The decoys pass TRANS because the defect is rare on question states (ε = 2^−m), not because answers are right half the time. What the data do show: TRANS rejected every E2 instance, while it accepted 40–86% of m = 4–6 decoys.|"A near-miss analogy is harder to reject than a plainly wrong one: the translation test rejected every E2 instance but accepted 40–86% of m = 4–6 decoys, whose answers were then wrong about half the time." Or cut the sentence.|
|"Detection … cost 150–1,700 queries per instance"|Not reproducible. Statistics the reviewer tried: mean detection overhead 160–1,023 (decoy/clean, by route); per-cell clean medians 88–2,165; decoy-only overhead ranges 30–2,697. On decoys the real cost is dominated by the DIRECT fallback: mean decoy queries are 1,491–3,706.|"… cost a mean 195–862 queries of testing per instance, and on decoys a mean 1,491–3,706 queries including the fallback to simulation"|
|"Detection pays only in a band … only when a wrong answer costs a few direct solves, not much less and not much more"|This holds at a 50% decoy prior only (attack 4).|"At a 50% decoy prior, detect-first routes were cheapest for 2.4 L < λ < 7.2 L (bootstrap 95%: lower edge 1.8–3.1 L, upper edge 5.5–12.3 L). The upper edge scales roughly like 1/prior: at 10% decoys it is about 59 L."|
|"Question quality (C001), first signal … caught more decoys"|Not significant (attack 3).|"… a difference in the predicted direction that is not statistically supported (paired McNemar p = .47 at t = 32, .13 at t = 8); per query the comparison is mixed"|
|C-c row "hit, narrowly"|Fine, but add the p-value.|"hit, narrowly (p = .47, paired)"|

The Limits section is candid. It is right that the additive defect is what makes errors coin flips, and it concedes the prior, n = 10 and the suboptimal detector order. It should add the self-test issue (1c) and the redundant re-test of s (attack 2).

## Premises

* **Truth by `hidden_run` equals the real dynamics.** Holds (attack 2).
* **The parity argument.** Holds, and it is confirmed instance by instance (attack 1). It depends on the defect being additive and on N not being near 0. The smallest mean in the grid is about 3.
* **FRESH states are nearly independent.** Holds. On clean instances they are exactly uniform.
* **The 50% decoy prior.** It is a choice, and it is load-bearing for the band (attack 4). It must not be dropped in summaries.
* **Ten instances per cell.** Adequate for C-b (all cells consistent with 1/2) and for the C-f miss, which is robust. Inadequate for C-c and for the exact band edges.
* **C-a's REDUCE part and C-e.** Both are near-certain by construction: actions are genuine commuting involutions under any relabeling, and the detection overhead is ≪ L. They are harness checks, not evidence about transfer.

## Process notes

- Heavy jobs ran one at a time: the full replay (4.7 s), `parity.py` (25 s) and `parity_k20m6.py`, `m1.py` and the bootstrap (seconds each).
- One job was stopped: the float bootstrap, after about 2 minutes (attack 4). Nothing approached 20 minutes.
- Reviewer scripts are in `SCRATCH`: `recompute.py`, `parity.py`, `parity_k20m6.py`, `m1.py`, `cc.py`, `envelope_prior.py`, `boot.py` and `extra.py`.

## Overall: established with caveats

1. The registered outcomes replay exactly and are scored correctly. C-a to C-e hit; C-f missed, and the miss is robust (0/2,000 bootstrap resamples flip it).
2. Unchecked transfer on ε-decoys errs at a rate of about 1/2. The reviewer's parity derivation predicts it on 240/240 instance-routes, and fresh simulation gives 0.45–0.57 per cell (0.48–0.51 at n = 3,000). The "predicted before running" claim should say "before the confirmatory run", because the pilot showed 5/10.
3. The self-test's decoy assertion (≥ 15/20 wrong) contradicts the 1/2 analysis and passes with probability about 0.014. It is an invalid control.
4. C-c is a registered hit without statistical support (paired p = .47). The C001 "first signal" should be described as such.
5. The post hoc band of 2.4–7.2 L is specific to the 50% prior and this mix: 4.7–59 L at 10% decoys, 2.1–2.4 L at 90%, almost empty at k = 16, and no upper edge at m = 2. The bootstrap upper edge is 5.5–12.3 L.
6. Wording changes as in the attack-5 table, notably the X1 "5–9×" misquote, the "pass casual checks" sentence and the unsourced "150–1,700 queries". None of them flips a registered outcome.
