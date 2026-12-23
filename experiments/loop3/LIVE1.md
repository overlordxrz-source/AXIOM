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
