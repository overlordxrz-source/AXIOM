# LIVE1: three real rounds with the real engine. Do a learner's own proofs pay, and do more of them pay more?
*23 December 2026, ~05:40 GMT. Final text, after an [independent design review](../../research/reviews/REVIEW_LIVE1_DESIGN.md), before the run. Earlier drafts in git: b2d32a6 (64 places), 0471408 (16 places).*

## Why
All positive results on own memory so far are replays: a problem counts as closed when the facts of a *known* proof are in the bundle. That is not solving. In maps the replay gives 7% without memory, the real engine 46% ([ROOM](ROOM.md)). In the [review's](../../research/reviews/REVIEW_LOOP3_R_OWN4.md) live samples in random order the lead of own memory was not shown (+7 [−32, 45] of 732, +10 [−14, 35] of 389). With 64 facts per try even the human's own facts add only 4 to 9 per 100; with 16 they add 8 to 15. If memory can make discovery cheaper with this engine, it should show there.

## What happens
**Problems.** Numbers 3,587, sequences 6,358, maps 7,883: theorems with at least two needed facts, no near copy, not provable without facts, *whether or not the engine is known to close them*. Each field is split at random into three blocks.
**A round.** For each problem of a block: choose 16 facts from those stated earlier in the library; the engine tries `grind only [16 facts]`; if the kernel accepts and nothing from the target or later is used, remember the facts *of the bundle* the proof used, linked to the problem.
**Three rounds.** Round 1 without memory, round 2 with the proofs of round 1, round 3 with the proofs of rounds 1 and 2. The blocks change roles in turn, so every problem is met in each round of one of three streams. No replay enters anywhere.

|arm|places|on|
|---|---|---|
|**N**|resemblance S′ alone|all|
|**X**|every fourth place from a *second resemblance order, no memory* (sum of idf ÷ (3 + length ÷ mean length))|all|
|**L1**, **L2**|every fourth place from own memory after one, two rounds: the 100 most similar remembered problems vote for their facts, as in OWN7|all|
|**P**|as L2, but only a random eighth of L2's stock may be consulted (drawn anew for each problem)|all|
|**H**|the human's needed facts first, then S′: the ceiling|1,200 per field|
|**T**|as L2, with a teacher's memory: the human's needed facts of all problems of the other two blocks|1,200 per field|
|**D**|as L2, its proofs re-dealt among its problems|1,200 per field|

**Second try, a reading without verdict,** on a random half of the problems N fails: **B2** the next 16 of resemblance; **X2** the first 8 of resemblance and 8 new ones from the second order; **M2** the first 8 and 8 new ones from L2's memory. Here memory takes no place from the first try.

## Outcome table, fixed (first row that fits; 95% intervals, files resampled within fields, fields pooled)
|outcome|then|
|---|---|
|H − N not above 0|nothing is read; one repair, then closed|
|L2 − N below 0|this memory harms; closed|
|L2 − N not shown, upper limit 1.0 per 100 or more|undecided: nothing closed, no download|
|L2 − N not shown, upper limit below 1.0, T − N above 0|consulting works with good proofs, the learner's own are too few or too poor: closed for own proofs of this kind|
|the same, T − N not shown|less than 1 in 100 from memory consulted *in this way*: closed for this way; nothing is said about own proofs used otherwise|
|L2 − N above 0, L2 − X not|no more than a second order without memory was shown: no download, no claim for memory; X joins the rival from now on|
|both above 0, L2 − D not|often-used facts help, not similar problems: closed for links|
|all three above 0, **L2 − P** not|own memory pays, growth not shown: no download for "progressively cheaper"|
|all above 0|the same, stamped, on a library nobody here has opened (stage 1 of [version 4](../../research/designs/HRLR_LOOP_V4.md)); ask the owner for the download|

"Closed" means: loop version 4 is not built with this memory, and no further variant of it is tried on these three fields.
**How to read two of them.** L2 − D only together with D − N: if D harms, L2 above D says "unrelated facts cost places". L2 − P: with more proofs the nearest one is also nearer. Amount and nearness come together here; that is look-up of neighbours, not structure.
**Beside the verdicts:** each field; without the largest file of each field; without problems whose last name occurs earlier; without the 238 number theorems that belong to the solver itself; strict leak filter; engine time (median, and mean capped at 2 s).

## Said openly
- **The control was changed.** The first draft used T − N. The 64-place pilot then printed NO for it (30 problems, 0.0), and I made H − N the control, whose result was already known (+15, +15, +8). H − N shows that better facts help. It does not show that four places filled by votes can help. T − N does, but its error is about 1.0. So T decides only *what* is closed.
- **Seen before the stamp.** Pilot, numbers, 64 places, 90 problems: L2 − N −3.3 (2 against 5), L2 − L1 −2.2, T − N 0.0. Pilot, maps, 16 places, 120 problems, scored by the reviewer: L2 − N −3.3 [−6.2, 0.0] (0 against 4), L1 − N the same, L2 − L1 0.0; 30 problems: H 10, N 7, T − N and D − N −13.3, L2 − D +3.3. Stocks there were very thin. A pilot of the final code on 60 problems per field was scored with all figures masked; only counts per arm and stock sizes were seen.
- **Replays by the reviewer** on these very blocks (known proofs instead of the engine): X − N +0.43 [0.24, 0.66], L2 − N +0.23, L2 − P +0.81, D − N −0.83. S′ and X are from the reviewers.
- The stock also holds theorems stated later in the library; only their facts from before the present problem count. Similarity between problems uses symbol weights of the whole library. Both concern statements, not proofs.
- 94% of the nearest remembered problems in maps, 82 to 83% elsewhere, lie in the problem's own file.

**Forecasts.** L2 − N above 0: .40 · L2 − X above 0: .30 · own memory pays (both, and D): .22 · L2 − P above 0: .40 · last row of the table .15 · closed for want of a lead (upper limit below 1.0) .35 · harm .10 · undecided .12 · H − N above 0 .98 · T − N above 0 .55 · M2 above B2 .65, above X2 .45.
**Power** (reviewer): a true lead of 1.0 shows in about 85 of 100 runs, .5 in 32, .25 in 11. If the true lead is 0, the upper limit falls below 1.0 in about 85 of 100.
**Not shown even by a full yes:** human statements, facts supplied as true, one engine, one budget, no structure.
**Cost.** About two hours on two lanes of the Mac, no money. Never beside other heavy jobs.

## Files (SHA-256)
|file|hash|
|---|---|
|experiments/loop3/live1.py|c7b4f7461a2cdbb7a3f528d95361ac2230d0c01ca06e86987b5fed9889e9e6fd|
|experiments/loop3/live1_stage.sh|807b6f2fe9b09e2b04c038de6a8004c1973d78594690f43a5a3b9112870f3b74|
|experiments/loop3/run_tac_used.lean|b660393f58a9b1a87040e6f008f24b10b64d539ac52e090d3654bb49f52ffe71|
|results/LOOP3/live1_refused.txt|70a6bb62e9e1e978967e0720ed29ec581beefee079f022313d53e089c44e77a1|
|results/X18/names.txt.gz|6c2ca8fc268429e7bfcc62a3b865f032897ffff12c0402a31b60504044c3b87c|
|results/X18/record.npz|901a0b8bf2a20eb89614e80c49b9cc37cd884fb08bdf70a3b420370fe6791eba|
|results/LOOP3/own4_engine.tsv.gz|96417314fda571665ef048db21cde9189c89215ea89214230a263b3308e47aa5|
|results/LOOP3/own7_engine.tsv.gz|d5ea37c96a4072436a401a1525f0bb1b6b5c08abad0053cf05698b1570b0e943|

---
# Outcome (added 23 December 2026, after the run; everything above is the stamped text, git 0abb3e5)
*Run 05:41 to 07:27 GMT, 119,569 tries, every stage complete. Raw outcomes committed (25653e5) before scoring; scored once (1f27fab). Status: computed, [independently reviewed](../../research/reviews/REVIEW_LIVE1_RESULT.md): the verdict stands (own code, blind: L2 − X +0.24 [−0.81, 1.07]; all 119,569 bundles rebuilt identically; 90 of 90 engine repeats agree; no leak). Wording corrected the same day, list at the end.*

**Verdict by the table: no more than a second order without memory was shown. No download, no claim for memory; X joins the rival from now on.**

|per 100 problems, pooled|lead [95%]|only the first / only the second closes it|
|---|---|---|
|H − N (control)|**+11.47** [8.67, 14.47]|474 / 61|
|L2 − N|**+1.63** [0.97, 2.22]|642 / 351|
|**L2 − X**|**+0.24 [−0.86, 1.09]**|619 / 577|
|X − N|+1.40 [0.92, 2.04]|374 / 125|
|L2 − D (1,200 per field)|+4.67 [3.58, 5.83]|176 / 8|
|D − N (1,200 per field)|−2.69 [−3.51, −1.83]|17 / 114|
|L2 − P|+2.11 [1.75, 2.48]|515 / 139|
|L2 − L1|+1.08 [0.71, 1.42]|410 / 218|
|L1 − N|+0.56 [0.10, 1.02]|469 / 370|
|T − N (1,200 per field)|−0.06 [−1.03, 1.12]|98 / 100|
|*P − N (added after review, no registered contrast)*|−0.48 [−1.01, −0.04]| |
|*L1 − X (added after review, no registered contrast)*|−0.84 [−1.68, −0.17]| |

Closed, of 17,828: N 4,750, X 4,999, L1 4,849, L2 5,041, P 4,665.
**By field, L2 − X:** numbers +1.42 [−0.29, 3.91], sequences −1.46 [−3.44, 0.32], maps +1.07 [0.12, 1.75]. The maps figure is one of three fields and carries no verdict.
**Beside the verdict:** L2 − N stays above 0 without the largest files (+1.57), without repeated last names (+1.50), without the solver's own theorems (+1.66), with the strict leak filter (+1.12). L2 − X stays not shown in all four (−0.08 to +0.24).
**Second try** (no verdict), of 6,543 failures: M2 379, X2 348, B2 158. M2 − B2 +3.38 [2.24, 4.51]; M2 − X2 +0.47 [−0.80, 1.58].

## What this says, and what not
1. **With the real engine the learner's own proofs help it close more new problems than plain resemblance does, and more of them help more** (one round +0.56, two rounds +1.63 over none). Earlier only replays said so. *Corrected:* of the lead over an eighth of the stock (+2.11) about .5 is harm done by a thin stock, which closes slightly *fewer* problems than no memory. The step from one round to two (+1.08) is free of that, but mixes amount, nearness and how the proofs were earned. Links matter: the same proofs re-dealt among the problems do harm. As the rules say, D harms, so L2 above D says at least "unrelated facts cost places".
2. **Against a second word order without any memory no difference was shown** (+0.24 [−0.86, 1.09]; *corrected, said "gains as much"*). Against this rival the same memory goes from −0.84 after one round to +0.24 after two. So there is no evidence that remembering is worth more than a second way of comparing statements. "Discovery gets progressively cheaper" is **not** shown: the lead over the strong rival is not shown, and growth was measured only against less memory. As the rules say, more proofs also means nearer proofs: this is look-up of neighbours, not structure.
3. Not excluded: a lead over X of up to 1.1 per 100. Not shown either: that memory and X are equal.
4. The human's facts add 11.5. Memory reaches about a sixth of that (1.97 on the same 3,600 problems; *corrected, said a seventh, which divided two different samples*).

## Seen afterwards (exploratory, chosen after the score; [after.txt](../../results/LOOP3/live1/after.txt))
- Memory and X change different places and close different problems. Of the 16 facts X changes 1.5, L2 changes 3.5, and they share 0.05. Of the failures of N, M2 closes 379, X2 348, one of the two 625; the pair without memory, B2 or X2, 425. This suggests memory could add *on top of* X. It is not a result: any third, different order might do the same, and that control was not run.
- The learner's own proofs are the better memory: L2 − T +2.03 [0.85, 3.15]. A possible reason, not tested: a fact the human needed is not always one this engine can use. Not foreseen, one look among several.
- The engine's limit counts steps, not seconds, so the slower last stage of maps (62 instead of 41 ms) costs no proofs.

## Forecasts scored
|forecast|given|came|
|---|---|---|
|L2 − N above 0|.40|yes|
|L2 − X above 0|.30|no|
|own memory pays (N, X and D)|.22|no|
|L2 − P above 0|.40|yes|
|last row|.15|no|
|closed for want of a lead|.35|no|
|harm / undecided|.10 / .12|no / no|
|H − N above 0|.98|yes|
|T − N above 0|.55|no|
|M2 above B2 / above X2|.65 / .45|yes / no|

The row that came had no forecast of its own; mine imply about .10. I was too pessimistic about memory against resemblance and did not see that the rival would take most of the lead (1.40 of 1.63; *corrected, said the whole*).

## Added after the review
- **The "not shown" is weaker than planned.** The stamped text says a true lead of 1.0 shows in about 85 of 100 runs. That holds for L2 − N (error .32). For the deciding L2 − X the error came out at .48: about 55 of 100. A lead above about 1.1 is excluded, a smaller one is not.
- **The fields disagree:** numbers and maps lean to memory, sequences to X. One sequence file (427 problems) alone moves L2 − X from +0.55 to +0.24.
- **Memory is not just re-ranked resemblance:** of the 642 problems that L2 closes and N does not, 237 proofs use a fact beyond place 64 of resemblance (reviewer's count).
- **On top of X?** The reviewer ran a small check, exploratory: of 1,000 problems that N *and* X fail, own memory closes 47, a third order without memory (cosine of the statements' symbols) 35, difference +1.2 [−0.4, 2.6]; the facts stated last before the problem 13. So not any third order does the same, but a lead over a sensible one is not shown. Followed up once, in [LIVE2](LIVE2.md).
- **What may be claimed:** with this engine and 16 facts per try, facts from the learner's own proofs of similar problems close 1.6 more problems per 100 than plain resemblance, and two rounds of proofs give more than one. A second order of resemblance without memory gives 1.4. That memory is worth more than such an order was not shown.
