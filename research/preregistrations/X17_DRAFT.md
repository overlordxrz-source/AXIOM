# X17 (DRAFT, not registered, nothing built): does accumulated relational knowledge make discovery cheaper, and keep making it cheaper?
**Status, 22 December 2026: gate A was run and fired STOP for the physics list ([reading](../../results/X17/gateA/READING.md)). Gates B and C were not started. The question continues in [HRLR loop v1](../designs/HRLR_LOOP_V1.md).**
Written 2026-12-20 on the owner's [directive](../directives/2026-12-20_X16_X17.md). Theory and counts: [COST_OF_EXPERIENCE](../foundations/H3/COST_OF_EXPERIENCE.md). **Which testbed is used waits for X16 and for gate A below.**

## Claim under test
A learner that meets domains one after another, and keeps what it found **together with the links between its findings**, needs less and less (examples and computation, everything charged) to solve an unfamiliar domain, and the links are part of the reason.

## What earlier experiments already say
|result|what X17 takes from it|
|---|---|
|X8: stored fragments made search dearer and lost a family|memory always runs **side by side** with a memoryless search, so it can never cost more than a factor of two. What is measured is whether it gets *below* one|
|X8: links added nothing over 7 families; two of its link types were faulty|tens to hundreds of domains; links re-dealt at equal content as the control; a made-up world where links are known to matter, as positive control|
|X9: gains levelled off; costs never paid back; hand-made features were as good|the ideal curve is computed or bounded, so that "levelled off" can be read; a strong practitioner's method is a rival from the start|
|X12, X14: matched surfaces help, but mostly near what was practised|unfamiliarity is **measured** (agreement or information), not declared, and results are given by distance|

## Design
**World.** Two, with different jobs.
1. *Made-up world with known information* (chains of mechanisms with known links). **Positive control** (links informative), **negative control** (links empty; domains unrelated). Success here is guaranteed by construction for a working learner, so it is **never evidence** for the claim. It shows that the pipeline can see an effect of the expected size and sees none where there is none.
2. *Natural sequence,* not written by us: known laws from different fields, each to be found again from data. Candidate: published benchmark lists of physics formulas, followed by laws from other fields. Only this one counts.

**Arms** (same search engine, same budget, every operation charged)
|arm|what it tells|
|---|---|
|no memory|starting from scratch|
|no memory, with the memory arms' learning cost added to its search budget|equal compute|
|exact store of past solutions, and nearest stored solution with small edits|memorisation|
|contents only: how often each mechanism occurred|ordinary transfer|
|a small network trained on all past solutions to propose candidates|ordinary transfer learning, learned|
|**contents and links**|the claim|
|contents and **re-dealt links** (same number, same frequencies)|same-size memory with disrupted relationships|
|textbook prior fixed in advance by a practitioner|strong conventional method|
|the best established open tool for the task, at equal time|conventional method|

**Diversity against connectivity.** Two by two at equal numbers of domains: experience from one field or from many; links intact or re-dealt. The interaction is the difference of differences, in bits.

**Orders.** Many random orders of the domains; a claim needs the average over orders, with intervals over orders *and* domains.

**Change of world.** After field A, field B. Compared with a learner that starts in B with the same compute, and with one whose field-A links were re-dealt. If A helps in B beyond shared contents, the *way of discovering* improved. This is the only arm that bears on "improving its own learning".

**Candidate arm, I-2 (owner's idea, 2026-12-20; candidate only, not part of the design until the owner decides).** Structural synthesis from complementary failures ([ledger](../../IDEAS-LEDGER.md), [theory](../ideas/I2_I3_THEORY.md)). When a new domain arrives, the mechanisms already in memory become *sources*: each partly right, all wrong on some instances. Question: can the learner build, without the new domain's targets, a combiner that solves instances every source fails (and the vote fails), then reuse it in later domains, more cheaply as memory grows? Score on all-fail instances only, where oracle selection scores 0 by definition. Controls: equal compute (one source given the combiner's whole budget); random recombination; conventional ensembles (plurality, weighted vote, Dawid–Skene-weighted componentwise vote, which needs no targets); stacking and boosting with targets (they use information the claim may not use, so they mark a ceiling, not a baseline); oracle selection. First in the made-up world, where competence per component is known: a positive control, never evidence. Needs at least three conditionally independent sources per domain, or failure is predicted by identifiability alone.

## Measures
1. **Examples** to a fixed competence, per domain.
2. **Total cost** to a checked solution: proposing, testing, learning, look-up, storage, false accepts, failures at the full budget.
3. **Place of the solution** in the learner's order *before* it searches (typical and total), and bits saved; the share of what was available only in the made-up world, where it is known.
4. All of these by **position in the sequence** and by **distance** of the new domain from past ones.
5. Verdict per curve: POSITIVE (falls below no memory), STILL FALLING or SATURATED (with the ideal curve), NO EFFECT, INTERFERENCE (worse than contents only), NEGATIVE (above no memory). Definitions and margins to be fixed by simulation.

The owner's five distinctions are reported as five separate answers (table in the theory note). None is inferred from another.

## Gates, cheapest first
- **A. Counting, no search:** on the natural list, at what **place** does the true formula stand in the learner's order (typical and total tries), with no memory, contents only, links, and re-dealt links, over random orders? By sampling where candidates cannot all be listed. **Stop this testbed if, after 50 formulas, links do not halve the *total* tries against contents only, or if re-dealt links do as well.** *(Changed 2026-12-20 after review: the first version used bits, which do not measure search.)*
  It needs a public list of formulas; a download, for which the owner is asked.
- **B. Made-up world:** the whole pipeline must recover the known curves, and report no effect in the negative control.
- **C. Pilot on 20 natural domains,** spent afterwards: spread between orders, power simulation, budget.
- Then design review by a fresh reader, forecasts, timestamp, run.

## What could make a positive result empty
- **Contents disguised as links.** Guard: the re-dealt control keeps all frequencies.
- **The list itself is the answer.** Formulas in one benchmark are near copies of each other. Guard: near copies removed by measured equivalence before ordering; results by distance.
- **The prior is already known to practitioners.** Guard: the textbook prior and an established tool are arms, not footnotes.
- **A change of world that changes nothing.** Guard: report how much A and B share, in bits.

## Prior art to read in full before registration
Operator-link priors for formula search (Bartlett and others 2023), operator statistics of physics equations (2408.11065), LaSR (2409.09359), DreamCoder's physics-law experiment, Forgetgol, lifelong representation theory (2110.14098, 2511.01847). **The form "relations from known laws help to find others" is known.** Any contribution would lie in the charged, longitudinal measurement with disrupted links and a change of world.
