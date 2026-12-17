# X3, X3b and F010_RELATIONAL · Independent review

**Verdicts**

* **X3: established with caveats.** The four misses and the registered kill are correct. The test was too noisy to say much about the readout itself.
* **X3b: established with caveats.** The selection result replays exactly. Most of the gain does not need a library: restarting one body nine times gave .963, .937 and .875 for three bodies, against .971 for the library.
* **F010_RELATIONAL: established with caveats, for a set of k prices fixed in advance.** As worded ("all encoders … k chosen prices") it is ambiguous, and false if the choice may depend on prices. Parts 1 and 3 then fail; counterexamples below.

Reviewer: fresh agent, did not produce the work. CPU, one training job at a time, about 20 minutes of training. Two short scoring and algebra batches briefly overlapped my own restart job, a slip against the one-job rule; every deterministic control still matched exactly. X2b was running for part of the time; its results were not read. Scratch (temporary): `/private/tmp/claude-501/s/757690537273/scratchpad/x3rev.hwKQ`.

## Packet rows

|Row|Status|Evidence|
|---|---|---|
|Receipts|PASS|12 × `Verification: OK`. Times: X3 05:16:18, X3b 06:12:47/48, F010h 05:30:40 GMT. An altered copy of each protocol fails with `message imprint mismatch`|
|Code hashes|PASS|All five sha256 values match those in the X3 and X3b registrations|
|Scores|PASS|Both byte-identical to `score.json`; both self-tests pass|
|Recounts|PASS|Both byte-identical to `audit.stdout`|
|Body replay|PASS|3302 `eac22dccc1b0`, 3410 `28442c9bb376`; digest, held, Q, N and shares equal. X3's "reproducible, but not checked" is now checked for one body|
|Fit replay|PASS|3410 on Z48/3502 (.906) and Z4×Z12/3504 (.954): held, val, fit, step, curve equal. Also X3 3302 on Z48 (.974), including the saved final predictions|
|F010h|PASS|Byte-identical to `run.json`|

## Attack points

### 1. Is the X3 kill fair? PARTIAL

As a registered rule, yes. As evidence about the readout, it is weak.

* X3b puts the stable body share of one fit's variance at 17%. At that share, even a *perfect* readout of stable body quality correlates only about √.17 = .41 with a single fit. Simulated with normal errors and 19 bodies, it would reach R1's .5 in 30% of runs and be killed in 20%.
* The share is itself imprecise. At 34%, the perfect readout is killed in 4% of runs.
* Bootstrap 95% interval for ρ(Q, Z48): −.40 to .66.

So "killed by its registered rule" stands, and "does not predict" should be "was not shown to predict".

### 2. X3b: leakage, variance, cost. PARTIAL

* **Leakage: none found.** Selection uses validation entries only; fit, validation and held sets are disjoint. Body validity uses held entries of the *source* table, which is legitimate.
* **Variance share: the number is right, the precision is not.** My code gives .1706. The 95% interval is 1% to 53% (F method) or 0% to 40% (bootstrap over bodies). V5 hits as a point estimate only. The registration's inference that "no readout of the body alone, however clever, could predict much" does not follow.
* **There is a stable body effect** (F = 2.65, p = .016). Body 3410 averages .961 alone. Choosing one body from its 500-step trials on the other seven targets picks 3410 every time and gives **.961** at one fit per new target. This is post hoc.
* **Dependence on two bodies.** Without 3410 the selected mean is .946; without 3403, .941; without both, .915 (lowest .766).
* **2.7 times is correct for target steps only** (4,531 / 1,694). Counted as examples processed, ten bodies cost 34.6M and one costs 3.5M; selection costs about 2.1M per target. Over these eight targets the library route totals about 51M, against about 20M for one body with nine restarts.

### 3. The restart rival. The library explanation FAILS as the main cause (exploratory)

Design, written down before running: one saved body, nine embedding initialisations (the library's own plus eight new), the same 500-step rule, finish only the pick. I used all eight targets, not two. The first two bodies were 3401 (the median) and 3408 (the weakest valid one). Body 3409 was added after seeing 3401 and one target of 3408, also before its own run. Bodies were chosen knowing the X3b table. Control: initialisation 0 reproduced the recorded trial curve in 24 of 24 cells.

|Body|Its eight recorded single fits|Nine restarts, selected mean (lowest)|Steps per target|
|---|---|---|---|
|3401|.744|**.963** (.925)|4,594|
|3409|.732|**.937** (.862)|4,875|
|3408|.587|**.875** (.842)|5,938|
|Library of nine|average body .764|.971 (.947)|4,531|

My forecasts were .88, .92 and .75. All three were too low.

* **Attempts account for most of the gain.** The three restart runs average .925. Against the .764 baseline that is 16 of the library's 21 points.
* **Initialisation matters as much as the body.** Standard deviation of trial validation accuracy: .18 to .22 across initialisations at a fixed body, .21 across bodies at a fixed initialisation.
* **Bodies still matter.** The weak body stayed about 10 points below the library after nine attempts.

**For the word "library":** X3b does not support it as the cause of the gain. The supported reading is "several attempts plus validation, with some insurance against a poor body". A typical body nearly matches the library at equal target cost and with a tenth of the body training. All nine members also hold the same skill. Limits: three outcome-informed bodies, one set of nine initialisations, eight shared targets.

### 4. F010_RELATIONAL

I re-derived it and checked it with my own exact-rational code, which imports nothing from `experiments/`.

**What is proved. PASS.** For every 1 ≤ k < n and every index set J with |J| = k *fixed before the prices are seen*: for every function φ, continuous or not, and every decoder that sees φ(a_J) and then (s,t), the supremum of regret over prices and (s,t) is at least 1/(M+1/W). J = {1,…,k} with φ = identity attains it.

* *First k:* for t < a_k the regret is 0. Otherwise the tail is a no-information problem on [a_k,1], with value (1−a_k)/(M+1/W).
* *Other J:* with m ≤ k missing, the two worlds agree on J, and one costs at least λ_m/2 ≥ 1/M.
* *Exact check:* all 114 index sets with n ≤ 6, 0 violations. For the first k, I confirmed the equality (1−a_k)·U on random stored values.

**May the choice depend on the prices? Then U changes. FAIL for the broad reading.**

*(a) The encoder sees all prices and chooses which one to send, with its label.* Take n=2, k=1 and d=1/4. Send a₂ if a₂ ≤ d; or if d < a₂ ≤ 2d and a₁ ≥ d; or if a₂ > 3d and a₁ < d. Otherwise send a₁. When a₂ is sent, a₁ is known to within d. When a₁ is sent, a₂ is known to within 2d. The worst regret is at most **1/32**. The note's U(2,1) is 1/16, and even V(2,1) is 1/24. There is no contradiction with V, because this encoder is discontinuous.

*(b) The encoder honestly reads only k prices, one at a time.* With K ≥ 2 reads and K < n, read a₁,…,a_{K−2} and a_K. Let M_K = 2^(K+2), W_K = Σ_{i>K} λᵢ, c = 1 + 1/(M_K·W_K), v₀ = 1/(1+2c).

* If a_K ≥ v₀, read a_{K−1}. The regret is (1−a_K)/(M_K+1/W_K).
* If a_K < v₀, read a_{K+1}. The regret is at most the larger of 2a_K/M_K and U(n,K+1), where U(n,n) = 0.

So the worst regret is at most max( (1−v₀)·U(n,K), U(n,K+1) ), which is below U(n,K). At (3,2) it is **1/40, against U = 1/32**. The decoder can tell which price was read, because the branch depends only on a_K.

This also reverses part 3. For 1 ≤ k ≤ n−2, put K = k+1. The bound in (b) is at most 1/(2M_K). But 1/V(n,k) < M_K(3/2 + 1/(4(1−r))) ≤ 11M_K/6 with r = 2^(−(n−k)) ≤ 1/4. So **k+1 prices read adaptively always beat k continuous relational numbers.** Example (7,4): 7/928 = .00754, against V(7,3) = .00952 and U(7,4) = .00994. I checked the bound on six pairs over a rational grid, and the comparison by formula for k ≤ 30, n−k ≤ 30. This argument is mine and has not been independently reviewed.

The *upper* bound of 7/3 on the advantage survives for (b), since adaptivity only lowers U. The exact formula and the claim that 7/3 is approached do not.

|Other steps|Status|Evidence|
|---|---|---|
|Part 2, bound and limit|PASS|Ratio = 1 + (2M−8)/(M+1/W) < 7/3. Both k and n−k must grow: at n−k=1 the limit is 2|
|Part 3, fixed J|PASS|Condition holds exactly for k ≥ 3, n−k ≥ 3 except (6,3); no exception for k ≤ 30, 2 ≤ n−k ≤ 30|
|Table|PASS|k=3 gives 13/6; k=6 gives 37/16 = 2.3125; the other entries are correct|
|"Exact check" of part 3|PARTIAL|U3 compares a formula with its own rearrangement and cannot miss. F010h takes V from the theorem and does not test it|

The result also inherits F010_COMPLETE's conditions, including normal form (B). V is over continuous encoders and U over all encoders with fixed J. That is legitimate, because storing raw prices is continuous, but it should be said.

### 5. Wording. PARTIAL

See the last table.

## Registrations against code

Gates recomputed with my own code. X3: .174, .593, −.396, gap .077; four misses, killed. X3b: .889/.900, .971, best .973, average .764, share .171; five hits. All agree. **PASS.**

Deviations and unstated choices:

* **X3b V1** is registered as "validation at 500 steps"; the code uses the best value up to step 500. The other reading gives .889/.901 and the same picks.
* **X3b V5** removes table means and reduces the target degrees of freedom to 6. The removal is registered, the exact estimator is not. A fit's initialisation is tied to its target, so body × initialisation variation sits in the residual.
* **X3** saves last-step predictions, not those of the selected checkpoint (disclosed in the report). Saved predictions therefore cannot recompute held scores where the selected step is not the last.
* Not stated in either design section: checkpoints every 250 steps, one third of the 30% used for validation (230 entries, 461 fitted), zero weight decay on new embeddings. X3 says "as in X2", but its optimizer is continuous rather than reset; "one optimizer" does say this.
* V2 prints `1.0` instead of `true` (cosmetic).
* The F010h registration carries no code hash, and does not say that k+1 versus k is compared by formula only.

## Commit order

**PASS, within limits.** In each case the order is registration, receipt, run file, raw commit, score.

|Item|Registered (local)|Receipt (GMT; local +5 h)|Run file created|Raw commit|Score file created|
|---|---|---|---|---|---|
|X3|00:16:17|05:16:18|00:16:20|01:11:29|01:11:29|
|X3b|01:12:47|06:12:47/48|01:12:49|01:52:02|01:52:02|
|F010h|00:30:40|05:30:40|00:30:41|00:31:30|not applicable|

Neither raw commit contains `score.json`, and the raw files are unchanged since. What this cannot prove:

* That no unrecorded run on these seeds, or of F010h, came earlier. The receipts show only that the protocol existed by then.
* That raw output was committed before anyone looked: raw commit and score file share a clock second, and all file and commit times are local.
* That outputs are unaltered since the run. I found no closing receipts for X3, X3b or F010h, and there is no remote. The exact replays support a sample only.
* That F010h's code was frozen, beyond local git history.

X3b was registered in the same commit that reported X3, so it was informed by X3's post hoc trial result. This is disclosed.

## Overclaims and suggested wording

|Text|Suggested wording|
|---|---|
|X3 title: "does not predict which groups it can serve"|"was not shown to predict … ; killed by its registered rule (ρ = .17, 95% interval −.40 to .66)"|
|X3: "This particular readout does not recognise applicability"|"This test gave no evidence that it does. With one fit per body, even a perfect readout of stable body quality might reach only about .4"|
|X3b title: "Trying nine mechanisms briefly …"|"Trying nine copies of one mechanism briefly …"|
|X3b: "The main rival, not tested"|"Tested by the reviewer (exploratory): nine restarts of one body gave .963, .937 and .875 at similar target cost. Most of the gain comes from repeated attempts; a weak body still lags"|
|X3b V5: "explain < 1/3 of variance, 17%"|Add "95% interval about 0–50%; too imprecise to rule out a useful readout"|
|X3b: "Looking inside failed again"|"Q again showed no clear relation (nine bodies; very imprecise)"|
|X3b: "2.7 times"|"2.7 times the target steps, excluding the training of ten bodies instead of one"|
|F010: "over all encoders … whose message depends on only k chosen prices"|"over all functions of a_J, where J is a set of k indices **fixed before the prices are seen**"|
|F010: "k relational numbers beat k+1 raw prices"|"… beat k+1 raw prices at fixed positions. If the reader may choose the next price from those already read, this fails"|
|F010: "Only k prices may be read for U"|"Only a fixed set of k prices may be read for U"|
|F010: "All 21 pairs … U1–U3 hit"|Add "U3 is an algebraic restatement, and V is taken from the theorem"|

## Before propagating

1. Fix the encoder class in F010_RELATIONAL, its title and its index entries.
2. Do not cite X3b as evidence for a library. A registered test needs fresh bodies, several initialisations per body, and restarts as a baseline at equal total cost.
