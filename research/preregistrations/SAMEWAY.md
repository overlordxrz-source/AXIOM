# SAMEWAY · do unrelated fields choose the same way for problems of the same build? Registered 1 January 2027 before any of the 81,441 unseen papers was read or scored
**Question (VC, second half):** which ways are best is decided by hidden structure that problems from unrelated fields share. **What this test can reach is less:** which method authors *chose*, not which is best, and a likeness of descriptions, not a proved shared structure. A yes is what VC lets one expect; it does not prove VC. A no speaks against it only as far as authors choose well and a first sentence shows the problem.

**Nearest tried:** [TABLES1](TABLES1.md) (real tables, our eleven ways: relations learned on other fields saved 4 to 7%), [CROSSLOOK](../assessments/2026-12-28_CROSSING_LOOK.md) (27 textbook problems, our methods: no better than the most frequent winner), NEXTQ, OWNPROP, OWNPROP2 (made-up worlds, no room), RATE1. **Different now:** problems and methods both come from strangers, tens of thousands of papers, and neither was made for the test. Not a retry of the parked crossing design: no problem is constructed, no mathematics of it reused.
**Also near:** PROPERTY_IN_MADE_WORLDS (closed for made-up worlds; its own note names a real collection of problems as the better place, and nothing here asks a system to find a property by itself). PRICING (closed; no translation is looked for or priced here). METHODS (on paper: equal structure gives equal best plans; here only choices of people are seen, no prices).

## Material and set-up, frozen in this commit
- arXiv titles and summaries from the local library. [ways.py](../../experiments/SAMEWAY/ways.py): 24 general methods, chosen by hand before any count. A paper counts if all its categories lie in one of six groups (physics, computing, mathematics, statistics, life, economy) and its summary names exactly one method, not in the first sentence. **The text used is the first sentence only.** Slice 0 of 16 (5,447 papers) was looked at freely; the other 15 only counted: 81,441.
- [run.py](../../experiments/SAMEWAY/run.py): at most 600 papers for each method in each group. For each group and method (30 papers there, 60 elsewhere at least): a linear reader learns "this method or another" **only from the other groups**, then orders the papers of the group left out. **Score:** how often a paper with the method stands before one without it, **pairs from one subfield only** (same first category), .5 = guessing. This takes away the field, the subfield and how common a method is.
- **Rivals:** the same reader on plain words; the same reader on meaning trained on the own group. **Control:** methods exchanged at random inside each subfield.
- Mean over cases; 95% range by drawing whole methods.

## What counts
|| claim | needed |
|---|---|---|
|S1|the first sentence tells the method, learned from other fields|mean at least .60, lower end above .57, at least two thirds of the cases above .55|
|S2|this is more than shared words|meaning minus words: range above 0|
|S3|most of it is shared, not special to the field|(other fields − .5) / (own field − .5): lower end above .5|

**Claim** "which way people choose follows something in the problem that unrelated fields share": S1 and S3. **"Beyond the words"** only with S2 as well. Control outside .47 to .53: no verdict. Nothing is loosened afterwards.

## Seen slice (exploratory: [log](../../results/SAMEWAY/seen.log), [control](../../results/SAMEWAY/seen_shuffled.log))
Other fields .646 [.619, .676], words .625, own field .699, share .73 [.59, .87]; control .482. Two easier versions scored higher and were dropped as too easy: whole text before the method, no subfields ([.78](../../results/SAMEWAY/pilot_1.log)); first sentence, no subfields ([.74](../../results/SAMEWAY/pilot_2.log)). The unit was changed because of them, so only the unseen papers count.

**Forecasts:** S1 .90, S2 .70, S3 .70, claim .65. Own-field score rises more than the other with more papers: .65.

## Limits known beforehand
A name is not always the method ("message passing" between computers; "percolation" can be the subject itself). Papers about one topic exist in several groups under other labels, so "unrelated field" is weaker than it sounds. A first sentence can hint at the method. The language model behind the meaning has read such papers and may know which method goes with what. Habit travels between fields too: people may copy a method, not share a structure.
