# Independent review: design of LIVE1, before the run
*Finished 23 December 2026, 06:40 local (started 06:20). Reviewer: a fresh agent without shared context. Bundles rebuilt with my own code; the replays below use the script's own functions for blocks, resemblance, votes and filling, with a stand-in for the engine. N = resemblance without memory; L1, L2 = own memory after one and two rounds; H = the human's facts first; T = a teacher's memory; D = L2's proofs re-dealt among its problems. "Error" = standard error with files resampled, per 100 problems.*

## Is it worth its time?
**Yes, after changes 1 to 3.** It is cheap (about two lane-hours) and the pipeline does what the text says. As written, though, its most likely outcome ("1 not shown") would close loop version 4 on evidence that may not exclude a lead of 1 in 100, and a "yes" could come from mixing two orders without any memory.

## Changes before the stamp, in order of importance
1. **"Not shown" must not mean "does not pay".** Close the line only if the *upper limit* of L2 − N is below 1.0 per 100, the size LIVE1 itself hopes for. Otherwise the result is undecided. If the true lead is 0, that limit is reached in about 85 of 100 runs, so the rule can decide.
2. **Add the missing arm X: every fourth place from a *second resemblance order without memory*,** on all problems (about 32 lane-minutes). "Own memory pays" needs L2 − N **and** L2 − X above 0. Reason, from my replay of LIVE1's own blocks (known proofs instead of the engine), lead over N per 100:

   |fourth places filled by|lead over N|
   |---|---|
   |X: sum of idf, not idf², ÷ (3 + length/mean length); my only try|**+0.43 [0.24, 0.66]**|
   |own memory L2 (the replay's stock is thin, see 3. Power)|+0.23 (error .18)|
   |a rich memory: a known proof for *every* closable problem of the other blocks (optimistic)|+2.87 [1.85, 4.25]|
   |bundles of the nearest *tried* problems, solved or not|−0.17 [−0.39, 0.04]|
   |same neighbours, but as many *unused* facts of their bundles|−0.69 (error .12)|
   |D, proofs re-dealt|−0.83 (error .16)|

   So not every second order helps, but one without memory can, by as much as own memory may bring. D does not exclude this, because D *harms*. The unused-facts row speaks for memory: what the proof used does matter (L2 above it by +0.92, error .15).
3. **Say that the control was changed, and let the teacher decide *what* is closed.** The draft (b2d32a6) used T − N. The 64-place pilot then printed "control, teacher's memory above none: NO" (30 problems, +0.0), and 0471408 made H − N the control, whose result was already known from ROOM (+15, +15, +8). LIVE1.md mentions neither. H − N shows that better facts help. It does not show that *four places filled by votes of similar problems* can help; only T − N does. T is too noisy for a gate (error about 1.0, and more problems do not lower it, because a few files carry it), so use it as in the table below. T on 1,200 is enough.
4. **Read verdict 3 only together with D − N.** In the replay L2 − D is +1.06 while L2 − N is +0.23: most of "L2 above D" is harm done by D. Verdict 3 alone says "unrelated facts cost places", not "memory helps".
5. **Verdict 2: correct the sentence and widen the contrast.** "Neither is nearer to the problem, because the blocks are random" is false: with two rounds the nearest remembered problem is nearer for about half of all problems (mean similarity .545 → .615, .478 → .543, .383 → .439). L1's and L2's stocks also differ in *how* the previous block was solved. Better: L2 against L2 consulting a random eighth of the *same* stock. Replay: +0.81 (error .11) against +0.38 (.09) for L2 − L1. Nearness still comes with amount; say so. About 32 lane-minutes.
6. **Code.** (a) `score` prints YES or BELOW ZERO *before* it looks at the control. With made-up outcomes (H never closes, L2 always) it prints "control: NO" and three times YES; the text says nothing is read. (b) A field without `out3` is skipped silently and the "pooled" verdicts are then given on two fields. (c) Missing lines of H, T or D are dropped silently. (A cut-off stage 1 or 2 does stop the build, and missing N, L1, L2 stop the scoring.) (d) Seconds per problem need a median or a cap: one of the 1,222 tries of my last engine job took 26 s and doubled the mean of its arm.
7. **Before stamping:** `names.txt` lies in a temporary folder that a restart can clear. Put it, or its hash and the command that makes it, into the repository, and stamp code, refused list and names together with the text.
8. **Report beside the verdicts:** without the largest file of each field (maps: 1,561 of 7,883 problems in one file); without problems whose last name occurs earlier in the library (13%, 32%, **64%** of numbers, sequences, maps); without the 238 number theorems that belong to the solver itself; with the strict leak filter (no exempted names), because in numbers about half of all closures contain an exempted later theorem and the earlier review saw a verdict flip with the filter.

**Outcome table to replace the one in LIVE1** (first row that fits):
|outcome|then|
|---|---|
|H − N not above 0|nothing is read; one repair, then closed|
|L2 − N below 0|this memory harms; closed|
|L2 − N not shown, upper limit 1.0 or more|undecided: nothing closed, no download|
|L2 − N not shown, upper limit below 1.0, T − N above 0|consulting works with good proofs, the learner's own are too few or too poor: closed for own proofs of this kind|
|the same, T − N not shown|less than 1 in 100 from memory consulted *in this way*: closed for this way; nothing is said about own proofs used otherwise|
|L2 − N above 0, L2 − X not|no more than a second order without memory was shown: no download, no claim for memory; X joins the rival from now on|
|both above 0, L2 − D not|often-used facts help, not similar problems: closed for links|
|all three above 0, growth not shown|as LIVE1's second row|
|all above 0|as LIVE1's first row|

With changes 2 and 5 the run takes about 3 lane-hours, 1.5 hours on two lanes. If there is time only for one arm, take X.

## Answers
**1. Validity: holds.** N, L1 and L2 meet the same problems. For a problem of block z, L1 reads round-1 proofs of block z−1; L2 reads round-1 proofs of z−2 and round-2 proofs of z−1, which had used only z−2. No problem's own proof is ever in its stock (asserted on the pilot). The stock is only what the engine proved, and only facts that stood in the bundle. Human proofs enter N, L1, L2 only through the choice of problems (at least two needed facts) and through settings tuned earlier on these fields: S′ (favours N), a quarter share and 100 neighbours (favour L). Near copies: the copy rule catches only equal last name *and* equal symbol counts. The nearest problem in the other two blocks has the same last name in at most 3% of cases, but 94% (maps), 82%, 83% lie in the same file. To be said in the text: the stock also holds theorems stated *later* in the library (their facts are filtered to earlier ones), and the similarity between problems uses symbol weights of the whole library; both concern statements, not proofs.

**2. Code: right, apart from change 6.** All 420 bundles of N, L1, L2, H and T in the 16-place pilot of maps are identical to mine, order included; the 30 of D are random and were checked for form only. All 450 hold 16 different facts, stated earlier, none refused. No parse errors in 210 repeated tries: all 160 failures are honest ones, and all 210 outcomes repeat. 1,379 of 42,131 facts are refused, the same number as in the accept run. *Leak filter:* it exempts the solver's own theorems by name, so 238 number problems could be "proved" by themselves. In the 3,587 earlier tries with the human's facts this happened 0 times (898 closures, 45 of them among the 238). Leaks refused, N against stand-in memory: 20 and 22 of 150 (numbers), 1 and 2 of 257: no sign of a difference between arms.

**3. Power: the numbers in LIVE1 are honest for verdict 1.** Outcomes that differ from N when a rich stand-in memory takes the four places: numbers 19 of 150, sequences 21 of 257; maps, pilot with a thin stock, 4 of 120. Pooled about 7 in 100. Resampling files multiplies the variance by 2.9 (replay), so the error is about .34. *Assuming the replay's file effect holds live:*

|true difference per 100|.25|.5|1.0|
|---|---|---|---|
|chance of "yes" for L2 − N (error .34; L2 − X probably alike)|.11|.32|.85|
|L2 − L1 (error about .16)|.33|.86|1.0|
|L2 − D on 3,600 (error about .37)|.10|.27|.77|

A growth of .3 has a chance of about .45, a little better than LIVE1 says. **What is optimistic is the expected lead.** "A tenth of the room" comes from replays at 64 places. The replay of LIVE1's own blocks at 16 places gives +1.17, **−0.35**, +0.27 (numbers, sequences, maps), pooled +0.23. Its stock is thin: the replay closes 12, 13 and 4 in 100 without memory, the live engine 28, 30 and 26. With a known proof for every closable problem in the stock it gives +2.87 [1.85, 4.25]; that is optimistic, because those proofs are built on the human's facts. The earlier review found that most of a replay lead vanishes live. My odds for the design as written: verdict 1 .35, verdict 2 .25, verdict 3 .55 (D harms).
*Intervals:* few files carry the weight (as if 14, 46 and 10 equal files). In a simulation with file effects of the assumed size the 95% interval covered 93%. Acceptable.
*Other allocations.* One finisher is right. *Share:* with the rich stock a quarter beats an eighth (+2.87 against +1.91): keep it. *Fields:* keep maps in spite of its small room (+8) and few files; without it the replay's error of L2 − N grows from .18 to .29. D on all problems would lower its error only from about .37 to .25: not needed. The order of the 16 facts does not matter (1 of 150, 1 of 257, 0 of 120 outcomes changed after shuffling), so no arm is needed for that. **A second try after a failure** fits the question "cheaper" better, since memory then takes no places from resemblance: in the replay 8 rich-memory facts with the first 8 of S′ beat the next 16 of S′ by +3.51 [2.47, 4.86]. Worth adding as a reading, not a verdict: about 40 lane-minutes for both second tries on the problems N fails.

**4. Controls.** H can hardly fail and does not test the mechanism. T tests it, but noisily (change 3). D is a fair test of "which problem", not of "memory helps" (change 4). Missing: X (change 2). If there is time, one more: the same neighbours and votes with each proof's *used* facts replaced by *unused* ones of its bundle. That isolates what the proof itself taught.

**5. Verdicts and consequences.** Every combination has a row. Wrong is "1 not shown" (change 1), and what is closed should depend on T (change 3). Yes, a "yes" can arise without memory being useful; arm X excludes it (change 2). A yes to 1 to 3 would show look-up of near solved problems in the same file, as LIVE1 itself says.

**6. Changes:** the list and the table above.

## Everything seen before the stamp (please carry over into LIVE1.md)
- *Pilot, numbers, 64 places, 90 problems (known to the authors):* L2 − N −3.3, only L2 2, only N 5; L2 − L1 −2.2; T − N 0.0.
- *Pilot, maps, 16 places, 120 problems, **scored by me**:* N 38, L1 34, L2 34. L2 − N **−3.3 [−6.2, 0.0]**, only L2 0, only N 4; L1 − N the same; L2 − L1 0.0 (1 against 1). On 30 problems: H 10, N 7, L2 − D +3.3 (1 against 0), T − N and D − N −13.3 (0 against 4). A stock of 40 to 80 problems' worth of tries is far thinner than in the run, so this says little; but no pilot has yet pointed the way of the forecast.
- *Replays:* all figures quoted here and in the notes. They use the run's problems and blocks, but known proofs instead of the engine.
- *Engine, about 235 s in all:* the pilot's stage 3 again; its N bundles shuffled; 150 number and 257 sequence problems with N, N shuffled and a stand-in memory (known proofs). For these I counted only *how many* outcomes differ from N, not in whose favour. I stopped the last job at my time limit, 8 tries before its end.

## What I could not check
- The live file effect: the design effects come from the replay. The discordance in maps with a full stock is not measured.
- Whether X also beats N with the real engine.
- Bundles of the run at full size were not compared one by one; numbers and sequences were not rebuilt with my own code.
- The Lean program was read and run, not re-implemented.

---
# Notes in the order they were made (where they differ from the text above, the text above holds)
- **Own rebuild (own parser, own similarity, own votes, own filling), pilot with 16 places in maps:** the 420 bundles of N, L1, L2, H, T are identical to the script's, order included. All 450, the 30 re-dealt ones included, hold 16 different facts, all stated before the problem, none refused. Every stock comes from the other two blocks, in the right order of rounds.
- **Control replaced.** In the draft (b2d32a6) the control was T − N. The 64-place pilot of numbers printed "control, teacher's memory above none: NO" (30 problems, +0.0). In 0471408 the control became H − N, whose result was already known from ROOM (+15, +15, +8 on 200 problems each, subsets of the same problems). LIVE1.md does not mention this.
- **Verdict code.** `score` prints YES or BELOW ZERO before it looks at the control; the text says "if it fails, nothing is read".
- **Leak filter:** `own` exempts by name. 238 of the 3,587 number problems carry such a name themselves (Int.Internal.Linear..., Nat.ToInt...), so for them the filter lets the solver use the very theorem to be proved. None in sequences or maps.
- **Refused list** agrees in size with the accept run (1,379 refused of 42,131).
- **Replay of LIVE1's exact blocks and places, 16 places, all 17,828 problems (my code around the script's functions; "closed" = the facts of a known proof are in the bundle; no engine; used for clustering and contrasts, not as a forecast of the live result).** L2 − N +0.23 per 100 [error .18], sequences −0.35; L2 − L1 +0.38; D − N **−0.83**; L2 − D +1.06; T − N +1.57 [error .57]. Files resampled multiply the variance by 2.9 (L2 − N), 1.3 (L2 − L1), 2.6 (L2 − D), 17 (T − N; 40 in maps).
- Nearest remembered problem, one round against two: similarity .545 → .615, .478 → .543, .383 → .439; nearer for about half of all problems. So "neither is nearer" is false.
- Replay with a rich stock (a known proof for every closable problem of the other two blocks, as many as the live engine closes, but the human's facts: optimistic): Rich − N +2.87 [1.85, 4.25]; two blocks against one +0.65 [0.42, 0.89].
- **A second resemblance order without any memory in the fourth places (idf instead of idf², κ = 3; my first and only choice) gives +0.43 [0.24, 0.66] over N in the same replay: more than own memory (+0.23).** Bundles of the nearest *tried* problems, solved or not: −0.17 [−0.39, 0.04].
- Second try after a failure, replay: 8 rich-memory facts + first 8 of S′, against the next 16 of S′: +3.51 [2.47, 4.86].
- Files are few in effect: 13.7 (numbers), 45.6 (sequences), 10.3 (maps) equal-sized files; the largest file of maps holds 1,561 of 7,883 problems.
- Replay, further arms: unused facts of the same neighbours − N −0.69 (error .12), L2 − unused +0.92 (.15), L2 − random eighth of its stock +0.81 (.11), rich memory with an eighth of the places +1.91 [1.34, 2.59]; T − N on the 3,600 control problems +1.86 (error .60), without maps +1.46 (.59).
- *Corrected while writing:* I first put the error of L2 − D on 3,600 problems at .7. That used the discordance of L2 − N and the file effect of the full sample. On the real control sample the file effect is 1.2 and L2 and D differ less: about .37. I also first wanted T as a gate; its error of about 1.0 makes that useless.
