# LIVE1: three real rounds with the real engine. Do a learner's own proofs pay, and do more of them pay more?
*Draft of 23 December 2026, ~04:20 GMT, before any live outcome of this design. To be stamped after a design review and before the run.*

## Why
All results on own memory so far are replays: a problem counts as closed when the facts of a *known* proof are in the bundle. The [review](../../research/reviews/REVIEW_LOOP3_R_OWN4.md) gave real bundles to the engine. In library order the size of the lead held (+102 [25, 179] of 3,587, against a weak rival). In random order beside a good rival it was not shown: +7 [−32, 45] of 732 and +10 [−14, 35] of 389, where the replay said +27 and +12. The engine often finds another proof without memory. These samples were too small to decide. This run is large enough for a lead of about 1 problem in 100.

## What happens
**Problems.** Numbers and sequences: all theorems with at least two needed facts, no near copy, not provable without facts, *whether or not the engine is known to close them*: so the learner also meets failures. Split at random into three blocks.
**A round.** For each problem of a block: choose 64 facts from those stated earlier in the library; hand them to the engine; if it finds a proof that the kernel accepts and that uses nothing from the target or later, remember the facts *of the bundle* the proof used, linked to the problem.
**Three rounds.** Round 1 without memory. Round 2 with the proofs of round 1. Round 3 with the proofs of rounds 1 and 2. The blocks change roles in turn, so *every* problem is met in the first, second and third round of one of three streams. No replay enters anywhere.
**Choice of facts.** N: resemblance S′, the reviewer's best of twelve orders without memory. L1, L2: every fourth place goes to memory (100 most similar remembered problems vote for their facts, as in OWN7 and OWN11). Facts the finisher cannot take are left out beforehand for all arms alike.
**Engine.** `grind only [64 facts]`, one finisher. In the review's live runs it alone made 87 to 92% of all closures and the same differences between arms as three finishers, at 40% of the time.
**Controls,** on 900 random problems per field: T, a teacher's memory: the human's needed facts of all problems of the other two blocks (positive control). D: the proofs of L2's memory re-dealt among its problems.

## Verdicts, fixed (95% intervals, files resampled within fields, both fields pooled; each field is also reported)
1. **Own memory pays with the real engine:** L2 − N above 0.
2. **More own experience pays more:** L2 − L1 above 0. L2's stock has about twice as many proofs; no round is nearer to the problem than another, because the blocks are random.
Control: T − N above 0. If it fails, a "not shown" in 1 or 2 is not read as evidence against memory.

## What follows
|outcome|then|
|---|---|
|1 yes, 2 yes|the same, stamped, on a library nobody here has opened (stage 1 of [version 4](../../research/designs/HRLR_LOOP_V4.md)); ask the owner for the download|
|1 yes, 2 no|own memory helps, growth is not shown: no download for this claim. Next question is what a memory must keep to grow|
|1 no, control yes|**this kind of memory does not pay beside a good resemblance order.** Loop version 4 is closed for it, no download|
|control no|engine or budget unsuited; nothing concluded, one attempt to repair, then closed|

**Forecasts.** 1: .50 · 2: .20 · control .85 · L2 above D .55 · lead L2 − N between 0 and 2 per 100 .7.
**Power, honestly.** If the lead is 1 per 100 the chance of verdict 1 is roughly 70 to 85%. If the gain from doubling the stock is 0.4 per 100, the chance of verdict 2 is only about 30%. So "2 not shown" would be weak evidence.
**What a yes would not show:** human statements, facts supplied as true, one engine, one budget. Look-up of near solved problems, not structure.
**Cost.** Measured in the pilot below. No money. **Needs the owner's yes before it runs.**
