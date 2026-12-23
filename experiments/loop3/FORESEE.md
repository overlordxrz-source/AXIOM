# FORESEE: can the learner tell beforehand where its own memory will help, with the real engine?
*23 December 2026, 05:37 GMT. Written and stamped before [LIVE1](LIVE1.md) started; it uses LIVE1's raw outcomes and runs no engine. Not design-reviewed; the review of LIVE1's results covers it.*
**The owner's question:** "whether the system can autonomously recognize when accumulated relationships will help or hurt future discovery, before paying the cost of using them."
**So far, only in replays:** the similarity between the present problem and the *nearest remembered one* told where memory helps (in numbers from −4.0 in the farthest fifth to +16.7 in the nearest, [OWN12](OWN12.md)), and acting on it gained nothing ([OWN13](OWN13.md)). Replays count known facts found, not problems solved, and most of their leads vanished live.
**Signal, fixed, one only:** similarity to the nearest problem in L2's stock. The learner knows it before any try. Problems are ranked by it within their field.

|question|figure|yes if|
|---|---|---|
|**1. Seen?**|L2 − N at the nearest end minus at the farthest end (line through the ranks)|interval above 0, *and* the same for L2 − X. Otherwise nearness foretells any second order, not memory|
|**2. Does acting on it pay?**|a switch: memory only if nearness is at least c. c is the smallest value that did best on the block the same stream met one round *earlier*|better than always memory *and* better than never, both intervals above 0|
|**3. Where is a second try with memory worth its price?**|on the problems N failed: M2 − B2 at the nearest end minus at the farthest end|interval above 0, *and* the same for M2 − X2|

Files resampled within fields, fields pooled, each field reported. If LIVE1's control H − N fails, nothing is read here either.
**What follows.** 1 yes and 2 yes: the switch enters the full loop. 1 yes, 2 no: recognisable, nothing to save by *withholding* memory; confirmed live. 3 yes: the signal earns its keep by *spending*: with tries for only half of the failures, take the nearest. 1 no: OWN12's finding holds for replays only and is marked so. No further signal is tried on these data.
**Said openly.** The switch's learner pays double on the earlier block (with and without memory); that price is not charged, so a no is firmer than a yes. The signal was chosen because it worked in OWN12's replays on the *same* fields. Nearness rises with the size of the stock.
**Forecasts.** 1: .45 (slope above 0 for L2 − N alone .60) · 2: .05 · 3: .35 · farthest fifth: L2 − N below 0 as a number .65.
**Tried on invented outcomes at full size:** eight sets without any effect: 0 false yes in 24 verdicts. Planted slope of 4 per 100: found, no saving, as it should be. Planted harm at the far end: found, the switch pays. (Invented data have no file effects, so real intervals will be wider: a slope below about 2 will probably not show.)

|file|SHA-256|
|---|---|
|experiments/loop3/foresee.py|1eb493b05e74bbd8a5f2174362b8797ea7f66582caecd902391e98b9f310f130|
|experiments/loop3/live1.py|c7b4f7461a2cdbb7a3f528d95361ac2230d0c01ca06e86987b5fed9889e9e6fd|

---
# Outcome (added 23 December 2026, after LIVE1; everything above is the stamped text, git 7cabb8c)
*Run once on LIVE1's raw outcomes. Status: computed, [independently reviewed](../../research/reviews/REVIEW_LIVE1_RESULT.md): the three answers stand. Wording corrected the same day.*

**1. No by the rule. 2. No. 3. No.**

|question|figure|per 100 [95%]|
|---|---|---|
|1|L2 − N, nearest end minus farthest|+2.67 [0.83, 4.75]|
|1|L2 − X, the same|+1.48 [−1.75, 4.62]|
| |X − N, the same (no memory in it)|+1.19 [−0.61, 3.15]|
|2|switch − always memory|−0.01 [−0.10, 0.10]|
|2|switch − never memory|+1.62 [1.02, 2.20]|
|3|M2 − B2, nearest end minus farthest|+6.31 [2.24, 10.47]|
|3|M2 − X2, the same|+1.79 [−2.85, 6.24]|

L2 − N by fifths, farthest to nearest: +0.28 [−0.32, 0.85], +1.32, +1.54, +2.95, +2.08. By field the slope is +9.43 [5.15, 13.88] in numbers, +2.32 [0.40, 4.95] in maps, −0.71 [−3.46, 2.92] in sequences.

**What this says.**
- The learner can see beforehand where memory beats *plain resemblance*. That half of OWN12 now holds live, carried by numbers and maps. That the signal concerns *memory*, and not any second order, is not shown. The program's line "it foretells a second order without memory as well" says too much: that slope is not shown either.
- **Acting on it saves nothing, for a simple reason: with a quarter of the places, memory does no visible harm even to the farthest fifth.** There is nothing to win by withholding it *according to nearness* (*corrected, the last three words were missing*). Memory does lose 351 problems that resemblance alone closes; knowing them all beforehand would add 1.97 per 100. Nearness does not find them.
- The signal does not show either where a second try with memory is worth more than a second try without.
- **Nearness is above all a sign of easy problems** (*added after review*): without memory the engine closes 10% in the farthest fifth and 48% in the nearest.
- Not excluded: another signal. By the rule I try none on these data.
- *Seen by the reviewer, exploratory, one of seven signals tried:* how concentrated the remembered problems' votes are (the first fact's share of all votes, known before the try) tells where memory beats X: slope +6.25 [4.17, 8.56], in all three fields. But proofs re-dealt at random show a slope too (+3.38 [0.18, 5.80]), except within files (−0.36 [−4.29, 3.07]), and acting on it is not shown to pay. A hypothesis for fresh data, no result. *Added 23 December, evening:* in [LIVE2](LIVE2.md) the slope against cosine was not shown (+0.92 [−1.59, 3.60]); against X it was not tested again.

**Forecasts.** 1: .45, no (slope of L2 − N alone .60, yes) · 2: .05, no · 3: .35, no · farthest fifth below 0 as a number .65, no (+0.28).
