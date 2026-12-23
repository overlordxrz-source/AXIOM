# HRLR loop, version 4: the live loop
**Status, 23 December, ~11:00 GMT: stage 0 is done and did not reach the row that opens stages 1 and 2. They are not to be built with this memory.**

*DRAFT, rewritten 23 December 2026, ~03:15 GMT, after OWN4 to OWN11; stage 0 added ~04:20 GMT after their review. It replaces the draft of 02:25 GMT (in git, 8297789), whose arms and decision table were overtaken. Not reviewed, not built, not registered. Nothing here runs without the owner's yes.*

## The question
**Does a learner's own stock of verified proofs make new problems of the same kind cheaper, the more it holds, when all its work is charged?** And: is there anything in it beyond a memory of near neighbours?

## What the counts say so far ([reviewed](../reviews/REVIEW_LOOP3_R_OWN4.md) up to OWN11)
- *Replay, library order, numbers:* own proofs of near problems add to resemblance: +106 over the order used, +53 [6, 103] over a better one ([OWN7](../../experiments/loop3/OWN7.md)). With the real bundles the engine agrees in size (+102 [25, 179]). The 20 nearest solved problems, read off in order, do as well as the links: this is look-up.
- *Replay, random order:* the lead grows with the stock; amount alone adds 1 to 2 per 100 ([OWN10](../../experiments/loop3/OWN10.md), [OWN11](../../experiments/loop3/OWN11.md)).
- ***Real engine, random order, good rival: no lead shown*** (+7 [−32, 45] of 732, +10 [−14, 35] of 389). The engine often finds another proof without memory.
- In library order nothing could show whether amount matters: not even a teacher's memory gained ([OWN8](../../experiments/loop3/OWN8.md)).

## Stage 0: does it hold with the real engine at all?
**[LIVE1](../../experiments/loop3/LIVE1.md):** three real rounds on the known fields with 16 facts per try (at 64 there is little room, [ROOM](../../experiments/loop3/ROOM.md)), memory only from the learner's own live proofs. The rivals are resemblance alone *and* a second resemblance order without memory. [Design-reviewed](../reviews/REVIEW_LIVE1_DESIGN.md) and stamped. What follows from each outcome stands in its table; everything below happens only on its **last row** (own memory pays, more of it pays more). An undecided result closes nothing and opens nothing.

**Outcome, 23 December, [reviewed](../reviews/REVIEW_LIVE1_RESULT.md): not the last row.** L2 − N +1.63 [0.97, 2.22]; L2 − X +0.24 [−0.86, 1.09]. No more than a second order without memory was shown. **So stages 1 and 2 do not start and no download is asked for.** What it changes for any later loop: (1) the rival is resemblance *with* X, and better also a third order without memory; (2) a thin stock can do worse than none (an eighth of the stock: −0.48 [−1.01, −0.04]), so memory should not take places before it is large enough; (3) nearness is no switch ([FORESEE](../../experiments/loop3/FORESEE.md)). The last test on these fields, memory as a third try, is done: [LIVE2](../../experiments/loop3/LIVE2.md), reviewed, **dropped**. **This version is closed and not built.** Worth keeping for a later loop: memory and word orders solve different problems, so running both is better than two word orders (exploratory).

## Stage 1, only on the last row of LIVE1's table: confirm on problems nobody here has seen
All three fields are used up. A Lean library not yet on this Mac is needed. **The download needs the owner's yes.**

**Which one** (only public file lists and sizes were looked at, no statement read). *Batteries*, tag v4.38.0-rc1, the version of our Lean: 297 Lean files, 1.5 MB. Too small: with 2,194 scored problems the interval for "amount alone" was about ±0.8 per 100 at an effect of 1.0, so at least 2,000 scored closable problems are needed per field. *Mathlib*, same tag: 9,425 Lean files, 105 MB of text, of which `Mathlib/Order` 4 MB and `Mathlib/Algebra` 13 MB. **Proposal: Mathlib from its public repository at that tag, only `Order` and `Algebra` used, two fields.** To be measured before asking for more: how large the prebuilt files for these two folders are (the whole set is several GB; 55 GB are free here) and whether the engine's finishers keep their speed with it.
**One risk to fix beforehand:** Mathlib's statements use more abstract structures. If the teacher's memory does not beat no memory there, the engine or the resemblance is unsuited and nothing is concluded about accumulation.
 Everything is fixed and stamped before the library is opened: the resemblance order (the reviewer's best, chosen on the known fields), share, bundle, three draws, verdicts. Cost: engine outcomes for 8,489 theorems took about 8 minutes on two lanes here.
**Done live, as LIVE1, with the same verdicts,** not as a replay.

## Stage 2: live, only after stage 1
|step|what happens|charged|
|---|---|---|
|meet|the next theorem in random order; facts stated before it in the library are allowed|–|
|look|resemblance; the nearest remembered problems|**every entry read**: this grows with the stock and was *not* charged in the replays|
|try|bundles of 16, 32, 64 facts, three finishers each, until closed or the budget ends|engine work of all tries|
|verify|the kernel; proofs that use the theorem itself or later facts are refused|yes|
|remember|the facts the proof used, linked to the theorem|every entry written|

**Arms, equal budget:** none · own links · latest only · frozen after a third · re-dealt links · teacher's links (positive control) · **practice**: the same total work, part of it spent on harder tries at problems met and missed (proofs beyond easy reach were worth most, OWN5).
**Main number:** total work per problem until closed, reading and writing included.
**Rough cost:** 1.4 s per bundle of 64 (gate R). Seven arms, 2,000 problems: of the order of 15 hours of computing, 8 on two lanes of the Mac, no money. To be measured on 200 problems first; there the replay's order of the arms must also hold live.

## Recognising help or harm before paying
A damaged memory can be recognised beforehand (X18). Nearness of the nearest remembered problem tells, on average, where memory helps ([OWN12](../../experiments/loop3/OWN12.md)). But acting on it gains nothing over a fixed quarter ([OWN13](../../experiments/loop3/OWN13.md)), so no switch or dial is built in. Those were replays. [FORESEE](../../experiments/loop3/FORESEE.md) asked it of LIVE1's real outcomes: nearness tells where memory beats plain resemblance (+2.67 [0.83, 4.75] from the farthest to the nearest end), but not that this is about memory; the switch saves nothing; where a *second try* with memory is worth more than one without is not shown. Untested candidate for this loop: the small bundle as a probe (buy 64 only after seeing how 16 failed). It enters stage 2 as an extra arm only if a replay on the known fields shows a gain over a fixed rule first.

## The step after: structure, not coverage
What was seen is what any memory of neighbours does. HRLR claims more: that *relations between* stored items save work. Test to design: at an equal number of stored entries, does a memory that merges its proofs into fewer general patterns beat one that keeps the raw proofs? Matching ([gate C](../../experiments/loop3/GATE_C.md)) and reduction ([gate R](../../experiments/loop3/GATE_R.md)) did not pay here, so this needs a new idea, not a larger run.

## What even full success would not show
Human statements, one engine, facts supplied as true. Transfer between fields is not tested. That a growing memory of near neighbours helps is a known kind of effect; new would be the split into amount, nearness and links at fully charged cost.

## Gates, in order
1. LIVE1: design review, stamp, run (free, about two hours of the Mac, within the owner's standing permission). 2. Independent review of LIVE1, whatever it says. The rest only on the last row of its table. 3. Owner's yes to the download. 4. Stage 1. 5. Design review of stage 2 and the owner's yes to its Mac time.
