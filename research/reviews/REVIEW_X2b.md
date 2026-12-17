# X2b · Independent review

**Verdict: established with caveats.** The frozen score, the recount and all nine forecast results reproduce from the raw files, the exact-solver claim holds in an independent implementation, and every fit I replayed matched (one ALIGN fit in full; the first 500 steps of eleven more; one SCRATCH fit in full). The other fits and all body training were not replayed. Two headline readings do not survive as worded:

1. **"Not reliably enough" holds for one attempt per target, not for transfer.** With nine embedding initialisations, selected by validation after at most 500 steps, the same three frozen bodies reached ≥90% held accuracy at 40% of the table in **9 of 9** fits (mean 95.1%, lowest 91.1%), against 3 of 9 recorded. This reliability costs steps: 4,750 per target against 1,666, or 2.92M example-steps, about the same as SCRATCH at 70% (2.90M). So it changes "not reliable", and it strengthens "no total saving shown".
2. **"From scratch: 4%, 0 of 9" at 40% describes this recipe, not learning from scratch.** One recorded fit (6.1%) reaches **96.5%** if simply continued to 23,000 steps. Another (6.1%) reaches **92.0%** within the registered 10,000 steps at weight decay 3 instead of 1. This is not a reliable recipe: weight decay 3 failed on three other cells, and the longer run was tried on one cell only. Both successes share one seed and one data split.

Both findings are exploratory and post hoc. They change no registered result.

Reviewer: fresh agent, did not produce the work. CPU, one thread, one training job at a time, about 31 minutes of training CPU, slightly over the 30 asked (1,232 s + 622 s + one run cut off, estimated under a minute). One short non-training script overlapped the end of the last training job; an unrelated game was also using a core. An X4a job may have run in the repo; I did not read it. Scratch (temporary): `/private/tmp/claude-501/s/757690537273/scratchpad/x2brev.us4r` (`PLAN.md`, `mysym.py`, `gates.py`, `train.py`, `train2.py`, `robust.py`, `*.jsonl`). One empty unused directory, `tmp.DpOfRZASKz`, was left under `/var/folders`. Versions: torch 2.15.0, numpy 2.2.6.

## Packet rows

|Row|Status|Evidence|
|---|---|---|
|Receipt|PASS|4 × `Verification: OK`, both stamps 2026-12-17 04:40:00 GMT. An altered protocol gives `message imprint mismatch`, FAILED (checked on one receipt)|
|Code unchanged|PASS|Diff from 0056300 is empty for the three X2b files, and also for `x2_groups.py`, `x2_run.py` and the protocol|
|Score|PASS|Byte-identical to `score.json`|
|Recount|PASS|Byte-identical to `audit.stdout`. Raw files unchanged since cf67885; only `score.json` was added|
|Solver replay|PASS|Own solver, fresh samples, all classes: same pattern (below)|
|Fit replay|PASS|On the committed bodies: ALIGN 3201/Z48 exact (val .893, held .882, all 8 checkpoints). Initialisation 0 of all nine abelian ALIGN cells and three 3203 out-of-class cells matches the recorded first two checkpoints. SCRATCH 3201/Z4×Z12 matches all 40 recorded checkpoints. Own training and selection loop; model and table code from the repo|

Body retraining: NOT RUN.

## Attack points

### 1. Is the comparison fair and plainly described? PARTIAL

|Learner|What it is given besides the target entries|
|---|---|
|Exact solver|By hand: rows, columns and results share one token set; the operation is an abelian group with x^48 = 1; all 48 tokens differ|
|ALIGN|By architecture: one shared token set. By training: 1,152 entries of Z48, plus the other 1,152 to decide when to stop|
|SCRATCH|One shared token set. Not told commutativity, and no source data|

The report says openly that the solver is told the class and the network is not. Four things are missing or wrong:

* **The class is misnamed.** The table says "order dividing 48". The code and protocol say "killed by 48", meaning *exponent* dividing 48.
* **The headline table counts target examples only.** ALIGN's 1,152 source entries per body are not in it.
* **Three success rules are mixed.** The solver needs ≥95% held in 95 of 100 random samples. The networks need ≥90% in 8 of 9 fits from three seeds. The report states this; it is not a like-for-like ratio.
* **A third of each network budget is used for validation.** "921 entries" means 614 fitted. The solver uses all of its entries.

### 2. Is SCRATCH weak? The baseline is weak: FAIL as a measure of learning from scratch

The recorded curves already warned of this. All nine 40% fits ran to the cap, and 5 of 9 chose a checkpoint at step 9,250 or later. Both 55% failures were still rising at the cap.

Plan and forecasts were written before each batch; later batches were chosen after seeing earlier ones. All at 40%.

|Test|Cell|Held accuracy|My forecast of success|
|---|---|---|---|
|Same recipe, continued to 30,000 steps|3201/Z4×Z12, chosen for its rising tail|.061 at 10,000; **.965 at 23,000**|.35, hit|
|Weight decay 3, 10,000 steps|3201/Z48|**.920** (recorded .061)|.15, hit|
|Weight decay 3, 15,000 steps|3202/Z48, 3203/Z4×Z12, 3202/Z2×Z24|.033, .012, .034|.65 for two of three, miss|
|Two new initialisations, 10,000 steps|3201/Z48|.044, .013|.03, none succeeded|
|Told the table is commutative (mirrored entries added), 10,000 steps|3201/Z48, 3202/Z2×Z24, 3203/Z4×Z12|.251, .586, .268 overall, but only **.021, .435, .010** on held entries whose mirror was not fitted. The second was still rising|.60 for two of three, miss|

In the commutative test the added mirrors are themselves held or validation entries, so checkpoint choice there used inflated validation scores. The bold figures are the fair ones.

What this implies:

* 921 entries **can** be enough to learn from scratch. The registered failure is partly a step limit and a regularisation choice.
* I found no *reliable* scratch recipe at 40%: 2 successes in 10 runs, against 9 of 9 for restarted ALIGN at fewer target steps (4,750 on average against 10,000 or more). A transfer advantage in reliability and target steps is therefore still supported, but SCRATCH did not get nine attempts per cell.
* The scratch threshold of 70% is also recipe-bound. One more success at 55% would move it to 1,267 entries. I stopped a run that tested this, so it is NOT RUN.
* "X2's optimizer flaw was not the explanation" is fair. "Transfer does buy examples" needs "for this recipe and step limit".

### 2b. ALIGN with restarts. "Not reached" FAILS beyond single fits (exploratory)

Nine initialisations (the recorded one plus eight), ≤500 steps each, highest validation kept, only that one finished (≤2,000 steps). No held data is used to choose. Forecast of ≥8 of 9: .55, hit.

|Body|Z48|Z2×Z24|Z4×Z12|
|---|---|---|---|
|3201|.882 → .957|.871 → .911|.712 → .967|
|3202|.965 → .965|.960 → .960|.905 → .942|
|3203|.729 → .969|.685 → .970|.751 → .920|

* Mean .829 → .951. Average cost 4,750 steps per target. On held entries whose mirror was never fitted, the lowest is .884, so this is not mirror copying.
* Fewer attempts are not enough. Resampling my trials without finishing the pick gives on average 2.7, 5.2 and 7.0 of 9 cells at ≥.90 for 1, 3 and 9 attempts.
* More steps are not the remedy: 3201/Z48 fell from .882 at 2,000 steps to .620 at 4,000.
* **Out-of-class targets stay rejected** for body 3203 with the same nine attempts: validation .290 (D24), .371 (commutative isotope), .808 (near48). Forecast .9 that all three are rejected, hit. The near48 margin is thin. Other bodies: NOT RUN.

### 3. B7 scored as a miss. PASS

The frozen scorer returns a miss because ALIGN has no threshold. Read plainly, the statement is true: ALIGN needs more than 921 entries under that criterion, and 120 is below half of that. Recording the miss and explaining it is the conservative choice.

### 4. "Break-even undefined". PASS as registered; PARTIAL as a reading of the data

Conditional on counting ALIGN as reliable at 40%, against the recorded SCRATCH results:

|Accounting|Break-even targets|
|---|---|
|Examples, SCRATCH at 70%|1.7 (3.3 if the body's stopping half is charged)|
|Examples, SCRATCH at 55% (7 of 9, below criterion)|3.3 (6.7)|
|Example-steps, single ALIGN fits, SCRATCH at 70%|1.7|
|Example-steps, ALIGN **with nine restarts**, SCRATCH at 70%|**never**: 2.92M per target against 2.90M|
|Examples, if SCRATCH works at 40%|**never**|

With restarts ALIGN would satisfy the letter of B6 in examples, but reliability is bought with steps. SCRATCH has not been given matching restarts at 55% or 70%. So total cost remains open, and the report is right not to claim a saving.

### 5. Leakage. PASS

Fitted, validation and held target entries are disjoint for all three seeds. Checkpoint choice and acceptance use validation only. The body's held half is used both to stop it and to call it valid; the report says so. Those are source entries, so no target accuracy is inflated. The 1,152 stopping entries are a real cost, left out of "body examples" and disclosed.

### 6. Body strength. PARTIAL

* The 40% successes are one body, not three scattered fits: 3202 succeeded 3 of 3; 3201 and 3203, 0 of 3.
* Body steps (1,750, 2,750, 4,000) and ALIGN means (.722, .822, .943) have the same order. With three bodies that happens by chance one time in six.
* At 30% X2b's single fits average .560, against 89% in X2 and 76% in X3b, both with 3,000-step bodies. Seeds and procedures differ, so this is a lead, not a test.
* Restarts removed the failures without changing the bodies. Retraining longer bodies: NOT RUN.

### 7. Wording. PARTIAL

See the table of overclaims below.

## The exact solver, reimplemented

My solver imports nothing from `experiments/` and uses another method. It computes all homomorphisms from the presented group to Z/48 by diagonalising the relations over Z/48. An entry is forced exactly when every homomorphism agrees.

|Check|Result|
|---|---|
|Full tables, both solver types|complete, 0 wrong|
|Abelian groups, GROUP, 60–230 entries, 1,800 trials|0 wrong predictions, 0 refutations|
|Complete (≥95%) at 120 entries|99, 100, 99 of 100|
|At 100 entries (not tested by X2b)|91, 96, 88 of 100|
|At 160 and 230 entries|100 of 100 each|
|D24, both isotopes, near48 at 230|refuted 100 of 100 each|
|near1 at 230 and at 691|refuted 40 and 79 of 100 (recorded 33 and 74)|
|ISOTOPE at 460, 30 trials per table|completes the three groups and both isotopes; refutes D24|
|Same registered samples, 800 cases, both programs|0 disagreements in refutation or in any predicted entry|

**PASS** for soundness and for 120 entries. Soundness holds only *inside* the class: at 40 entries the solver is sometimes not refuted on D24 and then predicts wrongly (1,295 wrong entries in the recorded run). That also shows the error counter works.

**"The exact solver is brittle" is a property of using it once on all entries.** In an exploratory test I ran my solver on random sub-samples and kept the unrefuted one that best predicted the other observed entries. It gave 99.8% held accuracy on near1 in 40 of 40 trials, at 230 and at 691 entries. On near48 at 921 entries it averaged 88.5% (8 trials, 600 sub-samples each); the uncorrupted table would score about 91.7%. I chose the sub-sample sizes (120 and 56) knowing how many entries were altered, and near48 at 921 is not an X2b solver cell. So this shows a repair exists, not that it works untuned. ALIGN on near48 recorded 32–51%; with nine attempts body 3203 rises from 32% to 81%.

## Registration against code

Gates recomputed with my own code: B1, B2, B3, B5, B8, B9 hit; B4 miss; B6 and B7 undefined, scored as misses. Agrees with `score.json`. All 81 fits are present once; all three bodies are ≥99% held (1.000, .998, 1.000). All 24 neural-side tables are Latin squares, with commutativity as labelled.

|Registered sentence|Code|
|---|---|
|"one optimizer per run"|True for target fits. **Deviation** for bodies: the 1,000 extra steps call `G.fit`, which starts a new optimizer|
|Body: 50%, stop at ≥95%, then 1,000 steps, all charged|Yes. Unstated cap of 6,000 steps; checks every 250|
|ALIGN, SCRATCH budgets, tables, 81 fits|As written. Unstated: weight decay 0 for ALIGN; ties go to the earliest checkpoint|
|One third validation, stop at ≥.95, accept at ≥.9|As written|
|Symbolic: 100 "fresh" samples per cell|Samples are **nested**: one permutation per trial, shared by all sizes and all tables. Cells are not independent|
|near1, near48|As written (4 and 192 entries changed)|
|Cost and break-even|As written; not evaluated because one threshold is missing|
|Forecasts B1–B9|As written; B7's undefined case is not mentioned in the protocol|

Other unstated choices: the split and initial values depend on the seed only, so the nine abelian fits are three clusters, and data budgets within a seed are nested. No predictions or library versions were saved.

## Commit order

**PASS, within limits.** Code and protocol files last changed by 23:39:34; registration 23:39:59; receipts and first output file 23:40:00; solver output finished 01:14:31; neural output 02:12:06; raw commit 02:12:23, without `score.json`; report 02:13:01; correction 02:13:15.

What the times cannot prove:

* The receipts cover `X2b.md` only, which contains no code hashes. That the runner and scorer were frozen rests on local git, which has no remote and can be rewritten.
* "Nothing of size 48 was run" is the author's statement.
* `score.json` has the same second as the raw commit, so "before scoring" rests on the commit's content.
* Commit and file times are the local clock.

## Overclaims and suggested wording

|Report text|Suggested wording|
|---|---|
|Title: "Transfer needs fewer examples than learning from scratch, but not reliably enough to price"|"With one attempt per target and this scratch recipe, transfer does better at 40% of the table but is not reliable; an exact solver told the class needs 5%"|
|"told 'abelian group of order dividing 48'"|"told 'abelian group whose exponent divides 48'"|
|"Examples needed"|"**Target** examples needed (each body also used 1,152 source entries, and 1,152 more to stop)"|
|"not reached at any tested budget up to 40%"|Add: "with one initialisation. With nine, chosen by validation, a post hoc review run got 9 of 9 at 40%"|
|"From scratch: 1,612 (70%)"; "mean 4%, 0 of 9"|Add: "at ≤10,000 steps and weight decay 1. One fit reached 96.5% at 23,000 steps and another 92.0% at weight decay 3; three others failed at weight decay 3"|
|"Transfer does buy examples"|"Transfer buys accuracy at a fixed number of examples *and steps*. Whether it lowers the number of examples needed is open"|
|"The exact solver is brittle"|"Used once on all entries, the exact solver is brittle. In a post hoc review test a sub-sampling wrapper recovered 99.8% on near1"|
|"The learned body did not handle near48 well either (32–51%)"|Add: "with one initialisation; one body reached 81% with nine"|
|"no target outside the class was accepted (0 of 9)"|Add: "but 5 of 9 targets *inside* the class were rejected too, so refusal here is weak evidence of recognising the class"|

## Planned reviewer runs not carried out

Written down with forecasts, then not run: SCRATCH 3202/Z2×Z24 at 55% to 20,000 steps (.65; stopped part-way, no result seen); body 3203 trained 2,000 steps longer (.55; CPU limit); SCRATCH 3202/Z48 and 3203/Z4×Z12 at 40% to 30,000 steps at weight decay 1 (.40, .25; replaced by the weight decay 3 runs after that setting succeeded once); SCRATCH 3201/Z48 at 30% with weight decay 3 (.25; CPU limit). The out-of-class restarts and the three 15,000-step runs were added after earlier results were known.

## Required before propagation

1. Record both findings at the top (restarts for ALIGN, recipe dependence for SCRATCH) and apply the wording above.
2. Do not cite "4%" or "70%" as what direct learning needs, and do not cite "83%, 3 of 9" as the limit of transfer.
3. Any later cost comparison should give both arms the same number of attempts, tune scratch weight decay and step limit on separate seeds, charge all steps, and use more than three bodies.
4. Put code hashes inside the stamped protocol, as X3 does.

Limits of this review: three bodies and one set of nine initialisations; the scratch successes come from one data split; no transfer restarts below 40%; no scratch restarts at 55% or 70%.
