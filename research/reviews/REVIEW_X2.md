# X2 · Independent review

**Verdict: established with caveats.** The frozen outputs, the scoring and the 4-of-7 forecast result are correct. The qualitative claim holds: a trained Z_48 body lets new embeddings generalize to abelian tables at 30% of the table, far beyond what an untrained body does. The specific per-fit numbers are not reproducible from the seed alone. Retraining body 3101 gave a different body. Of four ALIGN fits rerun on it, Z48 matched closely (.734 vs .731) and the other three moved by 8 to 53 points; Z2×Z24 fell from 97.0% to 43.7% held. "6 of 9", the per-table means and the accept-rule error counts are therefore one noisy draw, not stable properties.

Reviewer: fresh agent that did not produce the work. CPU only, one single-threaded training job at a time, about 25 minutes of training CPU. The X2b job was running on the same machine; its results were not read. Scratch: `/private/tmp/claude-501/s/757690537273/scratchpad/x2rev.77pT` (`rev.py`, `j1–j3.py`, `rev.jsonl`; temporary). Everything below marked *exploratory* is one seed (3101), post hoc, and not evidence for a registered forecast.

## Packet rows

|Row|Status|Evidence|
|---|---|---|
|Receipts|PASS|4 × `Verification: OK`, both stamps 2026-12-17 04:12:25 GMT. Negative control: an altered protocol gives `message imprint mismatch`, FAILED|
|Frozen code unchanged|PASS|Diff empty, against e052f75 and also against registration commit 1055222 (protocol included)|
|Score|PASS|Byte-identical to `score.json`|
|Second count|PASS|Byte-identical to `audit.stdout`|
|Body retraining|**FAIL**|Digest `04ed1ee20ff9`, expected `5e84d8bed4d0`. The curves already differ at step 500 (.1450 vs .1302 held). Both bodies end at 100% held|
|Sample refits, retrained body|**PARTIAL**|RANDOM exact. The three ALIGN fits differ (next table)|
|Sample refits, committed body copied to scratch|PASS|ALIGN Z48, Z4×Z12 and D24 reproduce val, held and step exactly|

Under my environment training is deterministic: two 500-step prefixes gave the same digest. The likely cause of the mismatch is the thread setting. `main()` trains the bodies before `run()` calls `torch.set_num_threads(1)`, and neither the thread count nor the torch version was recorded. I could not test that cause, because multithreaded runs were outside my constraints. The mismatch is not evidence of misreporting: the committed body 3101 reproduces every reported fit I checked exactly. Bodies 3102 and 3103 were not checked.

|Seed 3101, ALIGN, 30%|Reported (committed body)|Retrained body|
|---|---|---|
|Z48|.734, step 750, rejected|.731, step 500, rejected|
|Z2×Z24 *(not a packet row; my own loop)*|.970, step 1000, accepted|**.437**, step 500, val .491, rejected|
|Z4×Z12|.810, step 750, rejected|**.925**, step 1000, val .926, **accepted**|
|D24|.126, step 1000|.209, step 250|

My own loop, which uses neither `G.fit` nor `train_select`, matched the reported row on the committed body for Z48 and comm_isotope (full 2,000 steps) and for Z2×Z24 (stopped at 1,000 steps, which is the selected checkpoint), and matched RANDOM and SCRATCH on Z48. The .437 is therefore not a harness error.

## Attack points

**1. Optimizer reset. PASS as a disclosed flaw; its feared effect was not found (exploratory, Z48, 30%).**

|Arm|Reset every 250|Persistent|
|---|---|---|
|ALIGN, committed body|.734 (step 750)|.719 (step 1500)|
|ALIGN, retrained body|.731 (step 500)|.748 (step 1250)|
|SCRATCH, 4,000 steps|.010|.016|
|SCRATCH, 12,000 steps (same run continued)|not run|selected checkpoint still .016; best held anywhere on the curve .026|
|RANDOM, 2,000 steps|.150|.151|
|RANDOM, 8,000 steps|not run|.190, flat from step 2,500|

One persistent FT run on the retrained body gave .125. It has no matching reset run (the reported .202 used the committed body), so it says nothing about the reset for FT.

On this seed the reset does not explain the low SCRATCH and RANDOM scores. This does not show what direct learning needs: one seed, one recipe, 461 fitted entries, at most 12,000 steps.

**2. Symmetry shortcut. PARTIAL (exploratory split).** Confirmed for the random body and the commutative isotope at 30%; it does not cover D24. Held accuracy at 30%, seed 3101, by the status of the mirrored entry (y,x):

|Fit|Mirror in fit set (306)|Mirror in validation (160)|Mirror also held (1,112)|Diagonal (35)|
|---|---|---|---|---|
|RANDOM Z48|.791|.000|.000|.000|
|RANDOM Z48, persistent, 8,000 steps|1.000|.000|.000|.000|
|RANDOM comm_isotope|.775|.000|.000|.000|
|ALIGN Z48, committed body|1.000|.675|.668|.771|
|ALIGN Z2×Z24, committed body|1.000|.956|.962|1.000|
|ALIGN comm_isotope, committed body|1.000|.013|.009|.000|
|ALIGN D24, retrained body|.320|.194|.182|.171|

* The random body does nothing except copy mirrors. Its ceiling is the mirror share, 18.97%.
* ALIGN generalizes to entries whose mirror was never fitted. For all nine abelian fits at 30%, simple arithmetic bounds accuracy on such entries below by (held − share)/(1 − share), which ranges from .456 to 1.0.
* The comm_isotope 21% is the shortcut at this budget, as the report says.
* In the one D24 fit I could split (retrained body, held .209), the shortcut does **not** explain the score: 18% on unseen-mirror entries, where chance is about 2%. D24 agrees with Z2×Z24 on 54.2% of entries under the natural labels, so a partial abelian fit is possible. The registered D24 fits (.100–.138) were not split, so this is not shown for them.
* At 50% data, the report's own exploratory gate 3 (before registration, a different body trained 6,000 steps) gave comm_isotope 61.4% held. I compute a mirror share of 33.5% there, so accuracy on entries with an unfitted mirror was at least 42%. That trained body did transfer partially to a table outside the class once it had more data. The report omits this.

**3. Better control for "carries something reusable". PASS, with a narrower reading (exploratory).** ALIGN on Z48 at 30%:

|Frozen body|Body's own held accuracy|Z48 held accuracy|
|---|---|---|
|Z_48 (reported)|1.000|.734|
|Trained the same way on a random Latin square (Jacobson–Matthews; 2.1% associative, 4.3% commutative)|.003|.007|
|Trained the same way on the seed-3101 `isotope` table|.003|.004|
|Z_48 weights shuffled within each tensor|not applicable|.190 (exactly the mirror ceiling)|
|Untrained|not applicable|.150|

Training alone, and trained weight statistics alone, do not give the effect. Both control bodies only memorized. The control therefore does not separate "learned a group operation" from "learned any rule that generalizes". The second case remains open.

**4. Protocol against code. PARTIAL.** Gates recomputed with my own code: a False, b True, c True, d False, e True, f True, g False. This agrees with the score. All 96 cells are present once, and fit, validation and held sets are disjoint. I checked all 18 tables: every one is a Latin square, commutativity and associativity are as labelled, and the abelian targets have different element-order counts, so they are not isomorphic.

Deviations:
* *Costs "reported both charged and amortized"*: **not done**. The scorer emits only the selected step, and the report gives one charged example and no amortized figure.
* *Invalid-body stop rule*: the scorer flags but does not exclude. Disclosed and without effect.
* *The X2-b stop rule (RANDOM ≥ .9)*: not coded; never triggered.

Choices the protocol does not state:
* Optimizer rebuilt every 250 steps (disclosed in the report).
* Weight decay 0 for ALIGN and RANDOM, 1 for FT and SCRATCH (disclosed in the report).
* Checkpoint selection every 250 steps with ties to the earliest; 8 looks for ALIGN and RANDOM, 16 for FT and SCRATCH.
* Only 20% and 6.7% of the table are fitted (461 and 154 entries). The rest of the 30% and 10% budget is validation.
* All six tables in a seed share the same split, body and embedding initialization. The nine abelian fits are three clusters, not nine independent trials.
* Thread count is not fixed while the bodies train.
* RANDOM was still improving when stopped: 15 of 18 fits at 30% selected the last checkpoint, with training accuracy below 1. One long run shows this costs only about 4 points.

Protocol wording error: "at most about 22–25% of entries (local-search lower bound)". A local search bounds the best match from below, so it cannot support "at most". Non-isomorphism is certain anyway.

X2-b was nearly settled in advance: the mirror share of 19–20% caps a mirror-copying body below the .30 threshold. It is a weak test.

**5. Cost statements. PARTIAL.** "1,152 + 691" is correct arithmetic, and the comparison is properly conditional. Under that same assumption the break-even is three targets (1,152 + 3 × 691 = 3,225 against 3,456), before counting ALIGN's failures. The selected step (500–1,000) is not the compute spent; every ALIGN fit ran 2,000 steps.

**6. Overclaims. PARTIAL.** Several sentences need correction; see the table below.

## Commit order against outcomes

**PASS, within limits.** Local order: gates end 23:10:27, registration 23:12:25, receipts 23:12:26, run output files created 23:12:26, first body 23:14:49, last row 23:35:44, raw commit 23:36:54 without `score.json`, report 23:40:00. Raw files are unchanged since that commit. `score.json` has the same clock second as the raw commit, so "before scoring" rests on commit content.

What this cannot prove:
* The receipts cover `X2.md` only. The protocol contains no hash of the runner or scorer, so the code freeze rests on local git history, which can be rewritten and has no remote.
* Commit and file times are the local clock.
* Nothing excludes an earlier unrecorded run on seeds 3101–3103.
* The thresholds were informed by the gates, as disclosed.

## Overclaims and suggested wording

|Report text|Suggested wording|
|---|---|
|Title: "re-targets to other abelian groups at 30% of the table"|"…often re-targets … at 30% (6 of 9 fits ≥ 95% in this run; outcomes change when a body is retrained with the same seed)"|
|"It never fitted a table outside the class"|"It never **generalized** well outside the class at 10% or 30%. It fitted the training entries there (100% on comm_isotope in five of six fits, 92–100% on D24). One exploratory D24 fit (retrained body) generalized partly, and at 50% data the exploratory gate reached 61% on the commutative isotope."|
|"trained and random bodies differ by 63–82 points"|"**mean** differences are 63–82 points; single fits range from 39 to 83"|
|"The body carries something reusable"|Keep, and add: "relative to untrained, shuffled and memorizing bodies (the last two one seed, post hoc). Whether a body that learned a different generalizing rule would also work is untested."|
|"A symmetry shortcut explains the low scores"|"…explains the random-body and commutative-isotope scores at 30%. It does not explain one D24 fit that was checked."|
|"All six accepted fits had ≥ 95%"; "3 of 9 false rejections"|Add: "in this run; with body 3101 retrained, an accepted fit had 92.5% and Z2×Z24 was rejected at 43.7%"|
|X2-f "both are near the shortcut level … empty"|Fair. More exactly: ALIGN at 10% exceeds the mirror share in all nine abelian fits, by about 1.4 to 6.2 points|
|"Delayed generalization … may have been suppressed"|Add: "one persistent run (seed 3101, Z48) did not recover it for SCRATCH, up to 12,000 steps; fine-tuning was not tested on a matched body"|

## Required before propagation

1. Record the failed body replay and the instability it exposes, next to the headline numbers.
2. Apply the wording changes above.
3. State the missing amortized cost.
4. In future runs, fix and log the thread count and library versions before any training, hash the code inside the stamped protocol, save predictions, and use more body seeds. Three is too few for this variance.

Not run: multithreaded body replay; bodies 3102 and 3103; persistent-optimizer or mirror-split runs on other seeds; a control body that generalizes a non-group rule.
