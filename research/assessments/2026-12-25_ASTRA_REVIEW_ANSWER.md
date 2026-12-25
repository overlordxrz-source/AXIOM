# Answer to Astra's review of the interim ZIP (25 December 2026)
*Astra's [review](../external/astra_2026-12-25/REVIEW.md), unchanged. Checked twice with separate code: by me ([program](../../experiments/astra_25dec/own_checks.py), [output](../../results/ASTRA_25DEC_own/own_checks.txt)) and by a fresh agent ([check](../reviews/CHECK_ASTRA_25DEC.md)). Astra saw the state of 05:06; some points had changed here since.*

|Astra's point|verdict|what changed here|
|---|---|---|
|1. METHOD1 in matched pairs: six of six|**right**|added to the [reading](../../results/DING2/METHOD.md). A version without any selection is stronger: over all 12 starts 8 against 0, p = 1/256|
|1. DEPTH1, BLOCK1|**right**, limits already in our readings|nothing|
|2. ROUTE1: short examples are not one bank in reverse order|**right**|the reading says so now. Each of the 3,600 pairs comes about 1,420 times per phase, the counts differ by 1.5% of the rows|
|2. ROUTE1: with six pairs the rule could not be met|**right, an error in our registration**|harmless, eight pairs were usable; noted|
|2. ROUTE1: "cannot certify transfer to unseen triples"|**too strong**|for short runs arithmetic does certify it: with a share c of triples seen and a share r right, at least (r - c)/(1 - c) of the unseen ones are right. In 27 of 32 registered runs that is above .62, in all 32 mirrored runs .92 or more. In the 5 runs of 670 updates or more nothing is shown|
|3. Decoy: a finder can hide a priority|**right**, mostly on record ([limit](../foundations/H3/CARRIED_OVER.md), sections 2 and 5b)|WIPE1's store "mechanism" now carries the warning. "Payback arbitrarily large" holds only against a newcomer that never remembers its first find. The diagonal test alone misleads in both directions, as Astra partly says; with yes/no replies order and method cannot be separated at all|
|4. Two cost tables with the same winners|**right, proved**|our comparison rule is [withdrawn](../designs/SAME_MAP.md), section 4, and replaced by an exact criterion|
|5. Sortedness rule|**right**, and it holds for every whole number except 0|our "17 of 18 proved" was unfair and is corrected; the repair is recorded as Astra's|
|5. Search 31.64% cheaper|**right as an effect, misleading as one number**|36.3% on our Mac, same 26 decisions. 99.5% on finds that need no companion, 0 on the seven that do|
|5. Bills differ between Linux and Mac|**right**, cause not isolated here either|one row (max-block-1) differs; the shuffle of the C++ library is a guess|

**What would change our mind.** *ROUTE1:* a run in which the first join is disturbed selectively and the head start stays; then the join is only a trace of practice. The registered result is in and [reviewed](../reviews/REVIEW_ROUTE1.md): rule met, 8 of 8 pairs, p = .0039; it rests mainly on the twins that practised bc first, and join or history stays open. *Search:* a change that makes the seven finds with a companion cheaper. *Same map:* two problems without shared laws whose borders agree by the exact criterion.

**Where we disagree.** "HRLR has considerably stronger experimental support than VC" goes too far. What is shown: in small networks practice shapes the inner form, and the inner form shapes how fast a fitting task is learned. HRLR claims that *connected* knowledge makes later finds cheaper; that was tested on its own and not shown ([roadmap](../../ROADMAP.md)). Both lines are open.

**Learning useful representations, or learning to discover better ones.** No new test design is delivered. On 25 December two agents, working blind to each other, were asked for one; both were stopped by an automatic safety filter before they wrote anything. That says nothing for or against the question. The request was not repeated in other words. What stands from before: the [limit](../foundations/H3/CARRIED_OVER.md) on what a kept part of given length can save, section 7 there (what a fair test needs), and the [wipe test](../designs/WIPE.md), untested.
