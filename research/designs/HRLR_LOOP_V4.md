# HRLR loop, version 4: the live loop
*DRAFT, rewritten 23 December 2026, ~03:15 GMT, after OWN4 to OWN11. It replaces the draft of 02:25 GMT (in git, 8297789), whose arms and decision table were overtaken. Not reviewed, not built, not registered. Nothing here runs without the owner's yes.*

## The question
**Does a learner's own stock of verified proofs make new problems of the same kind cheaper, the more it holds, when all its work is charged?** And: is there anything in it beyond a memory of near neighbours?

## What the counts say so far (replays; [OWN7](../../experiments/loop3/OWN7.md) registered, the rest exploratory; under review)
- Own links beside resemblance beat no memory, use counts and re-dealt links. Use counts as a third order did harm.
- In library order, and in an order sorted by depth, nothing could show whether *amount* matters: not even a teacher's memory gained ([OWN8](../../experiments/loop3/OWN8.md), [OWN9](../../experiments/loop3/OWN9.md)).
- When problems are met in random order, the lead grows with the stock in all three fields, also beside a stronger resemblance order; amount alone does it in two of three ([OWN10](../../experiments/loop3/OWN10.md), [OWN11](../../experiments/loop3/OWN11.md)). The steps shrink.
- A learner choosing its own share does no better than a random choice in two of three fields.

## Stage 1: confirm the replay on problems nobody here has seen
All three fields are used up. A Lean library not yet on this Mac is needed. **The download needs the owner's yes.**

**Which one** (only public file lists and sizes were looked at, no statement read). *Batteries*, tag v4.38.0-rc1, the version of our Lean: 297 Lean files, 1.5 MB. Too small: with 2,194 scored problems the interval for "amount alone" was about ±0.8 per 100 at an effect of 1.0, so at least 2,000 scored closable problems are needed per field. *Mathlib*, same tag: 9,425 Lean files, 105 MB of text, of which `Mathlib/Order` 4 MB and `Mathlib/Algebra` 13 MB. **Proposal: Mathlib from its public repository at that tag, only `Order` and `Algebra` used, two fields.** To be measured before asking for more: how large the prebuilt files for these two folders are (the whole set is several GB; 55 GB are free here) and whether the engine's finishers keep their speed with it.
**One risk to fix beforehand:** Mathlib's statements use more abstract structures. If the teacher's memory does not beat no memory there, the engine or the resemblance is unsuited and nothing is concluded about accumulation.
 Everything is fixed and stamped before the library is opened: the resemblance order (the reviewer's best, chosen on the known fields), share, bundle, three draws, verdicts. Cost: engine outcomes for 8,489 theorems took about 8 minutes on two lanes here.
**Verdicts, last third, random order:** (1) links − none above 0; (2) links − latest above 0: *amount*; control: teacher all − teacher latest above 0, otherwise (2) is not read. **If (1) fails, stop. If (2) fails with a positive control, the live loop is not built around accumulation.**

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
A damaged memory can be recognised beforehand (X18). Nearness of the nearest remembered problem tells, on average, where memory helps ([OWN12](../../experiments/loop3/OWN12.md)). But acting on it gains nothing over a fixed quarter ([OWN13](../../experiments/loop3/OWN13.md)), so no switch or dial is built in. Untested candidate for this loop: the small bundle as a probe (buy 64 only after seeing how 16 failed). It enters stage 2 as an extra arm only if a replay on the known fields shows a gain over a fixed rule first.

## The step after: structure, not coverage
What was seen is what any memory of neighbours does. HRLR claims more: that *relations between* stored items save work. Test to design: at an equal number of stored entries, does a memory that merges its proofs into fewer general patterns beat one that keeps the raw proofs? Matching ([gate C](../../experiments/loop3/GATE_C.md)) and reduction ([gate R](../../experiments/loop3/GATE_R.md)) did not pay here, so this needs a new idea, not a larger run.

## What even full success would not show
Human statements, one engine, facts supplied as true. Transfer between fields is not tested. That a growing memory of near neighbours helps is a known kind of effect; new would be the split into amount, nearness and links at fully charged cost.

## Gates, in order
1. Review of OWN4 to OWN11 landed and applied. 2. Independent review of this design. 3. Owner's yes to the download. 4. Stage 1. 5. Owner's yes to the Mac time for stage 2.
