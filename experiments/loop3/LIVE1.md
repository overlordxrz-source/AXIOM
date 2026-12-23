# LIVE1: three real rounds with the real engine. Do a learner's own proofs pay, and do more of them pay more?
*23 December 2026, ~05:05 GMT. Written before any comparison of arms at this size was seen. A first draft with 64 places is in git (b2d32a6); [ROOM](ROOM.md) moved it to 16. To be stamped after a design review and before the run.*

## Why
All positive results on own memory so far are replays: a problem counts as closed when the facts of a *known* proof are in the bundle. That is not the same as solving. In maps the replay gives 7% without memory, the real engine 46% ([ROOM](ROOM.md)). In the [review's](../../research/reviews/REVIEW_LOOP3_R_OWN4.md) live samples in random order the lead of own memory was not shown (+7 [−32, 45] of 732, +10 [−14, 35] of 389). At 64 places even the human's own facts add only 4 to 9 per 100, so there is little to win. At 16 places they add 8 to 15, at a fraction of the engine time. If memory can make discovery cheaper with this engine, it should show there.

## What happens
**Problems.** Numbers 3,587, sequences 6,358, maps 7,883: all theorems with at least two needed facts, no near copy, not provable without facts, *whether or not the engine is known to close them*. So the learner also meets failures. Each field is split at random into three blocks.
**A round.** For each problem of a block: choose 16 facts from those stated earlier in the library; hand them to the engine; if it finds a proof that the kernel accepts and that uses nothing from the target or later, remember the facts *of the bundle* the proof used, linked to the problem.
**Three rounds.** Round 1 without memory. Round 2 with the proofs of round 1. Round 3 with the proofs of rounds 1 and 2. The blocks change roles in turn, so *every* problem is met in the first, second and third round of one of three streams. No replay enters anywhere.
**Choice of facts.** **N:** resemblance S′, the reviewer's best of twelve orders without memory. **L1, L2:** every fourth place goes to memory after one and two rounds (the 100 most similar remembered problems vote for their facts, as in OWN7). Facts the finisher cannot take are left out beforehand, for all arms alike.
**Engine.** `grind only [16 facts]`. In the review's live runs this finisher alone made 87 to 92% of all closures and the same differences between arms as three.
**Controls,** on 1,200 random problems per field. **H:** the human's needed facts first, then S′ (the ceiling). **T:** a teacher's memory, the human's needed facts of all problems of the other two blocks, used like L2. **D:** L2's memory with its proofs re-dealt among its problems.

## Verdicts, fixed (95% intervals, files resampled within fields, three fields pooled; each field also reported)
1. **Own memory pays with the real engine:** L2 − N above 0.
2. **More own experience pays more:** L2 − L1 above 0. L2's stock holds about twice as many proofs. Neither is nearer to the problem, because the blocks are random.
3. **It matters which problem a proof belonged to:** L2 − D above 0.
Control: H − N above 0. If it fails, nothing is read.
Not a verdict, reported: T − N; engine seconds per problem; each field.

## What follows
|outcome|then|
|---|---|
|1, 2 and 3 yes|the same, stamped, on a library nobody here has opened (stage 1 of [version 4](../../research/designs/HRLR_LOOP_V4.md)); ask the owner for the download|
|1 and 3 yes, 2 not shown|own memory helps, growth not shown: no download for the claim "progressively cheaper". Next question: what a memory must keep to grow|
|1 yes, 3 not shown|mixing in often-used facts helps, not experience with similar problems. Loop version 4 is closed for links|
|1 not shown|**this kind of memory does not pay beside a good resemblance order.** Loop version 4 is closed for it, no download, no further variants on these three fields|
|control fails|engine or budget unsuited; one attempt to repair, then closed|

**Forecasts.** 1: .55 · 2: .25 · 3: .55 · control .97 · T − N above 0: .75 · L2 − N between 0 and 2 per 100: .65 · L2 − N below 0 as a number: .25.
**Why not higher:** in replays own memory won about a tenth of the room (13% in numbers, 10% in sequences). A tenth of 8 to 15 is about 1 in 100. In replays at 32 places, with a larger share, it even did harm.
**Power, roughly.** With arms differing on 8 problems in 100 the error of L2 − N is about .2 per 100, perhaps .35 with files resampled. A lead of 1 would very likely show, a growth of .3 probably not.
**What a yes would not show:** human statements, facts supplied as true, one engine, one budget. Look-up of near solved problems, not structure.
**Cost.** Measured .07 to .21 s per try: about an hour on two lanes of the Mac, no money. Runs when the X16 rescue is finished, so that never more than two heavy jobs run.
