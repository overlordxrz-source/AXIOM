# Review · X1 (symbolic structural transfer, black box)

Reviewed by an independent agent (fresh context, did not produce the work), 2026-12-16. Inputs: `research/reviews/PACKET_X1.md`, `research/experiment_reports/X1.md`, `research/preregistrations/X1.md`, `experiments/x1_transfer.py`, `experiments/x1_score.py`, `experiments/x1_try_explore.py`. All reviewer outputs are in the scratch directory `SCRATCH=/private/tmp/claude-501/s/351255351757/scratchpad/x1review` (not in the repo, so not durable). No repo file was modified apart from this one; no git writes; no network.

**Overall verdict: established with caveats.** Every packet row replays exactly. All registered outcomes stand as scored: X1-a, c, d, e and f hit and X1-b missed. Several of the report's headline numbers and phrasings are stronger than the evidence, though. The caveats are listed at the end.

## Packet rows

|Row|Verdict|Evidence (exact output)|
|---|---|---|
|1 Protocol stamp|**PASS**|`SCRATCH/stamp.txt`: four lines `Verification: OK`; `Time stamp: Dec 17 01:57:14 2026 GMT` (digicert), `Dec 17 01:57:15 2026 GMT` (sectigo). The timestamping was checked offline with openssl. Timing: `results/X1/main/run.jsonl` was created at 20:57:15 −0500 (= 01:57:15Z), which is after the stamp. It was last written at 20:59:23 (a 2 min 8 s run), and `opening.txt` records the opening commit ca6c6a8. The scorer commit cdef777 (20:57:33) and the raw-output commit 13d741e (20:59:40) are in the claimed order.|
|2 Self-test|**PASS** (but see attack 5)|`SCRATCH/selftest.txt`: `x1 self-test passed`. The decoy "control" (line 309–310) only asserts `b.decoy is not None`. It does not show that a group law breaks, so it is vacuous as a control.|
|3 Raw run|**PASS**|`SCRATCH/step3_compare.txt`: `rows 900 900 identical_except_cpu True diffs 0`.|
|4 Score|**PASS**|`SCRATCH/step4_compare.txt`: `score(committed raw)==committed score.json True ; score(replay)==score.json True`. Hits: `{"X1-a": true, "X1-b": false, "X1-c": true, "X1-d": true, "X1-e": true, "X1-f": true}`. The ratio at k=16 E1 is 0.0003797. Accessibility ratios: 3.631, 3.627, 4.853, 9.119. Stop rule not fired.|
|5 Exploratory TRY|**PASS**|`SCRATCH/step5_compare.txt`: `step5: byte-identical` (sha256 9ea0eca9…).|

**Own recomputation (not the repo scorer).** `SCRATCH/mymed.py` reproduces all medians, for example k=16 E1 SYS 160.0 and BFS 421336.0, and E2 SYS 776.5. It also gives false accepts of 7/40, 24/40 and 31/40; 61/62 accepted decoys whose answers check out; SYS 0 wrong and 8 censored; TRY 0 wrong and 4 censored. TRY has the lower median in 24 of 24 cells. Per instance, TRY costs more than SYS in 4 cases, all decoy fallbacks to BFS, by less than 0.1%. Separately, `SCRATCH/baselines.py` rebuilds every k=12 and k=16 clean instance and computes the BFS cost in closed form from the hidden data: k·Σ_{j<d} C(k,j) + d, where d is the Cayley distance. This **matches the repo's BFS query count on all 60 instances** (`analytic==repo True`).

## Attack points

### 1. Is BFS a strawman? — **PARTIAL (the X1-a hit stands; the "2600×" headline does not survive fair baselines)**

**A structure-free bidirectional search is not available in this model.** Searching backward from t needs each action's inverse. The oracle only applies actions forward to states the solver already holds, so a solver that assumes nothing cannot take a backward step. Bidirectional search therefore needs at least the assumption that every action is an involution, which is half of INVC.

The repo's BFS is also weaker than plain BFS. It checks `t in par` only between levels, so it finishes the whole level in which t appears. Because of this, its cost is a deterministic step function of the distance d. At k=16 the steps are 238,295, 421,336 and 627,257 for d = 7, 8 and 9: one step of d moves the cost by 1.5–1.8×. The quoted ratio of 0.00038 therefore carries roughly a ±1.7× band from the median d alone.

Reviewer baselines on the same instances (`SCRATCH/baselines_summary.txt`, median queries, 10 instances, none censored):

|cell|SYS|repo BFS|BFS stopping when t is generated (no assumption)|memoryless random walk (no assumption)|bidirectional BFS assuming involutions only|
|---|---|---|---|---|---|
|k=12 E0|122|19,830|14,316|3,030|1,357.5|
|k=12 E1|122|19,038|16,986|2,807|1,417|
|k=12 E2|442.5|30,127|22,331|3,084|2,232.5|
|k=16 E0|161|627,257|594,936|72,244.5|36,473|
|k=16 E1|160|421,336|354,104|49,775 (max 316,874)|15,801|
|k=16 E2|776.5|421,336|299,975.5|93,589.5|14,303.5|

At k=16 E1 the SYS/baseline ratio is 0.00045 against early-stopping BFS and 0.0032 against the random walk. Both are assumption-free, and the random walk is about 8.5× cheaper than the repo's BFS. Against bidirectional search assuming involutions the ratio is **0.0101, just above the registered ≤ .01 threshold**. SYS still wins every cell by at least 18× (E2 at k=16 against bidirectional search), so the qualitative claim holds. The specific numbers "0.00038×" and "2600×" depend on a weak baseline, though. The fair headline against the best structure-free baseline is roughly 300× at k=16 E1 and roughly 120× at k=16 E2.

### 2. Leakage of hidden structure; query accounting — **PASS**

A grep for `.cols`, `.dec`, `.enc`, `s_hidden`, `t_hidden` and `decoy` (`SCRATCH/leak_timing.txt`) finds them only inside `Box.__init__`, `Box.apply` and the self-test. No solver, detector or route reads them. Solvers use only `box.s`, `box.t`, `box.k`, `box.apply`/`run` and XOR or equality on presented strings, which the presentation legitimately exposes. Every state transition goes through `apply`, which increments `q`, and that includes detectors, `gray_walk`, failed verifications and fallback BFS. The only uncharged operations are equality and dictionary-membership tests on held states, which is standard. Start and target are uniform hidden states with no selection. The phase decomposition (`SCRATCH/decoys.jsonl`) reproduces the SYS totals exactly from its parts, for example at k=16 E1: 152 for TRANS plus 8 for checking the answer, total 160.

One minor point: the fallback BFS shares the 2^21 cap with the queries already spent, so censoring in the decoy cells is charged consistently.

### 3. Is the TRY advantage an artefact; is "zero wrong" trivial? — **PARTIAL**

TRY is honestly charged. It spends k queries to read d at s, then |acts| queries to check the LIN answer, then the full GRP cost, its check and the fallback BFS. On E2, all 10 instances per k pay for a failed LIN attempt before GRP. TRY runs on the same instances (byte-identical replay), so the comparison is fair as a post-hoc observation.

**"Zero wrong answers" is guaranteed by the code's structure, not observed.** In `route` and `try_route`, a LIN or GRP answer is returned with `ok=True` only after `verified` has confirmed it by exact simulation; otherwise control falls through to BFS. BFS builds its path from real queries on a deterministic box, so the path cannot fail the check. `ok=False` is therefore unreachable for SYS and TRY. The forecast X1-c (.95) could only have failed through a bug. It is correctly scored as a hit, but it carries no evidential weight about transfer. The bold "**zero wrong answers in 240 runs**" should be presented as a design guarantee: answers are checked exactly and cheaply.

The claim "6–7× on clean puzzles" is **false for E2**. The SYS→TRY ratios on E2 are 8.5× (k=8), 4.1× (k=12), 2.07× (k=16) and 1.34× (k=20). The 6–7× figure holds only for E0 and E1.

"Decoy k=20 m=2: 1,049,631.5 → 32" compares a median with **5 of 10 SYS runs censored at the 2^21 cap**, so 1,049,631.5 is only a lower bound mixed with censored values. TRY also has 2 runs censored in that cell. The sentence should say so.

### 4. X1-b scored correctly; mechanism supported? — **PARTIAL (score correct, mechanism misstated)**

The miss is scored correctly: 4.853 < 5 at k=16. The report's "Grows with k as predicted" is not accurate for k=8→12, where the ratio goes 3.631 → 3.627.

Median queries by phase (`SCRATCH/decoys.jsonl`, same seeds as X1, totals equal the raw SYS medians):

|k|E1 (TRANS + check)|E2: TRANS fail / INVC / GRP / check / total|2·2^{k/2}|
|---|---|---|---|
|8|80 + 4 = 84|17 / 264 / 20 / 4 / 305|32|
|12|116 + 6 = 122|21 / 328 / 86 / 7 / 442.5|128|
|16|152 + 8 = 160|25 / 392 / 351 / 8 / 776.5|512|
|20|188 + 10 = 198|29 / 456 / 1309.5 / 9 / 1805.5|2048|

Up to k=16, the E2/E1 ratio is dominated by the **INVC detector's linear overhead** (8 test states × (2k+16) queries). It is not dominated by the square-root search. The GRP part is about 0.7–1.4·2^{k/2}, below 2·2^{k/2}. The square-root term dominates only at k=20. TRANS also inflates the E1 denominator: under TRY, the same E2/E1 ratio at k=16 is 375.5/24 = 15.6, which would have hit the threshold. The X1-b miss is therefore partly an artefact of how the detectors are charged. Suggested wording: "at k ≤ 16 the gap is set mainly by the cost of the INVC detector (~25k queries); the square-root search term dominates only at k = 20".

### 5. Do decoys break group laws; false-accept model? — **PARTIAL**

Measured over 400 instances per cell, with uniform states and 200 states per instance, decoys do break both laws, on a small fraction of states. Involution fails on 36%, 29%, 21% and 19% of states (m=2, k=8, 12, 16, 20), about 8–12% at m=4, and about 2.5% at m=6. Commutation fails on about the same fractions. INVC rejects decoys 61–96% of the time at m=2 and 17–23% at m=6. The self-test does not check any of this (see row 2).

The false-accept rate does **not** follow (1−ε)^tests at m=2. The model with s plus 8 test states gives (1−ε)^9 + ε^9 = 7.5% (m=2), 55.9% (m=4) and 86.8% (m=6). Simulating with 9 independent states reproduces this: 5–8%, 50–57% and 87–90%. The actual TRANS, which takes its test states from a random walk starting at s, accepts **14%, 21%, 31% and 32% at m=2 for k = 8, 12, 16 and 20 (pooled 24.4%, N = 1600)**. The rate rises with k because 8 walk steps rarely touch the m mask bits, so the test states stay correlated with s. The registered sample gave 7/40 = 17.5%. **If the true rate is 0.244, a sample of 40 shows ≤ 20% only with probability 0.33.** X1-d's m=2 half is a hit on the registered sample, but the best estimate of the true rate is above the threshold, so the hit is fragile. The m=6 half (pooled 89.5%) is robust.

Construction limits: decoys exist only under E1, and all of them are ε-perturbations of the true structure. No structurally *false* analogy is tested, meaning one that is wrong on most states but passes a few checks. Step 7 of the programme ("reject false analogies") is therefore barely exercised.

### 6. Overclaims — **FAIL (wording needs changes; no registered outcome changes)**

|Report sentence|Problem|Suggested wording|
|---|---|---|
|Title / commit "transfer pays 2600×"|The baseline is a level-completing BFS. The best structure-free baseline is 8.5× cheaper.|"SYS used about 300× fewer queries than the best structure-free direct baseline (random walk) at k = 16 under E1, and 2600× fewer than level-completing BFS."|
|"returned **zero wrong answers in 240 runs**"|True by construction.|"returned no wrong answer, which is guaranteed by design: every returned answer is checked exactly at a cost of ~k/2 queries."|
|"used the group mechanism automatically"|A hand-written selector with hand-written detectors routed to a supplied mechanism.|"the hand-written selector routed to the supplied group mechanism".|
|"mechanisms written for other domains"|GF(2) elimination and meet-in-the-middle over commuting involutions are exactly the standard solvers for lights-out.|"generic mechanisms not specialised to this puzzle instance".|
|"Grows with k as predicted"|Flat from k=8 to 12 (3.631 → 3.627).|"flat from k = 8 to 12, then growing".|
|"only a square-root saving remains (≈ 2·2^{k/2})"|At k ≤ 16, INVC overhead dominates.|See attack 4.|
|"This is the H1 distinction … made quantitative"|The toy is constructed so that the relabeling destroys linearity.|"illustrated in a toy constructed so that a nonlinear relabeling removes the linear structure while keeping the group structure".|
|"TRANS's false acceptance followed roughly (1−ε)^tests"|Off by 2–3× at m=2 (see attack 5).|"exceeded the independent-state model (1−ε)^9 at m = 2 (17.5% observed vs 7.5%; reviewer estimate 24% over 1600 instances), because random-walk test states are correlated with s".|
|"6–7× on clean puzzles"|E2 gives 2.07× at k=16 and 1.34× at k=20.|"6–7× under E0/E1; 1.3–8.5× under E2, shrinking with k".|
|"300,760 → 25.5" and "1,049,631.5 → 32"|The k=20 SYS median includes 5 runs censored at the cap.|Add "(5/10 SYS and 2/10 TRY runs censored at 2^21; median is a lower bound)".|
|"This repeats D003 … and E003 …"|The reviewer did not read D003/E003.|"consistent with D003 and E003 (per the report's reading)".|
|"Consequence for the programme's step 7 … rejecting analogies is unnecessary"|Shown only in this toy, with deterministic, exact and cheap checking, on ε-decoys.|"In this toy, where answers can be checked exactly for ~k/2 queries and decoys are ε-perturbations, rejecting wrong answers was sufficient and rejecting analogies cost more."|

The Limits section is candid, and its scope statements (mechanisms supplied, step 1 untested, nothing about HRLR) are accurate.

## Premises that are wrong or under-justified

* **"BFS is a fair direct baseline."** Under-justified (attack 1). Random walk and early-stopping BFS are both assumption-free and cheaper.
* **"Ten instances per cell suffice for medians."** Under-justified. The BFS median is a step function of the median d (±1.7× per unit), and X1-d's m=2 hit flips with probability about 0.67 under resampling.
* **"Random-walk test states are representative."** Wrong for the detectors at m=2: they are strongly correlated with s, and increasingly so with k.
* **"Decoys are a fair near miss."** Acceptable as ε-near misses, but they cover only one kind of false analogy.
* **"Query count is the right single cost unit."** Acceptable for this toy. Equality and dictionary lookups are free, which favours BFS (memory 2^k) and GRP (2^{k/2}) relative to the random walk.
* **"Presentations stand in for domains."** The report's Limits section already concedes this. It must not be dropped in summaries.

## Process notes

Heavy jobs run by the reviewer, one at a time: the step 3 replay (about 4.5 min), `baselines.py` (about 2 min) and the step 5 replay (about 3 min). `decoys.py` (43 s, light, no BFS) overlapped the step 3 replay. Nothing ran over 20 minutes, nothing was killed, and the ax25 processes were not touched. Reviewer scripts: `SCRATCH/baselines.py`, `SCRATCH/decoys.py`, `SCRATCH/mymed.py`.

## Overall: established with caveats

1. The registered X1 outcomes replay exactly and are scored correctly: a–f as reported, with X1-b missed.
2. The "2600× / 0.00038×" headline rests on a level-completing BFS. Against the best structure-free baseline the saving is about 300× (E1) and about 120× (E2) at k=16. Against bidirectional search assuming only involutions, the k=16 E1 ratio is 0.0101.
3. X1-c ("zero wrong") is tautological by construction.
4. The m=2 half of X1-d is a sampling-fragile hit (reviewer estimate 24% > 20%), and the (1−ε)^tests explanation is wrong at m=2.
5. The mechanism stated for X1-b is wrong at k ≤ 16, where detector overhead dominates; "grows with k" is false from k=8 to 12.
6. Exploratory TRY: "6–7× on clean puzzles" is false for E2, and the k=20 decoy median mixes in censored runs. The TRY result remains post hoc and unregistered.
7. Wording changes as in the attack-6 table. None of them flips a registered outcome.
