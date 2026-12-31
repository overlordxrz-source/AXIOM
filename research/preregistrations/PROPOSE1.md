# PROPOSE1: can a system learn what to propose, with all costs charged?
Registered 31 December 2026 (Windows PC, branch pc2/start), before any deciding life was run. Question: learning to discover (H2). By Claude; asked for by the coordinator after JUDGEROOM.

Nearest tried: [JUDGEROOM](../../results/JUDGEROOM/READING.md), different now: there a judge filtered pairs drawn blindly; here the learner decides what is tried at all, only *new* finds count, and learning is on the bill. [EXTEND1](../../results/EXTEND/READING.md): a rival without learning, left out, won; so sorting is an arm from the start. [LOOP](../../results/LOOP/L1_L2_READING.md): laws ordered by experience beat size, links added nothing. [X8](../../results/X8/RUN_READING.md): stored pieces made search dearer. [WHAT_TO_ASK](../designs/WHAT_TO_ASK.md): in a made world the way worlds are drawn decides whether stored rules or a learned builder wins, so this can show that a system *can*, not that nature is so. Nothing here erases what a finder knows; that test stays closed.

## World ([world.py](../../experiments/PROPOSE1/world.py), [life.py](../../experiments/PROPOSE1/life.py))
Three unknown, nameless operations on 4 to 6 numbers; all 11,451 terms with up to three operations over x, y, z. A connection = two terms that always agree. Whatever follows from connections already found is free and known: no renamed copies, no trivial repeats. (Checked in 12 worlds: no false consequence, and the full set is reached.) Goal: 95% of all connections known. The experimenter reads off when; no arm uses it before 99%, where all stop.
**Bill:** one operation on one assignment 1 (values are kept), looking at one candidate 1, and every look-up or score a learner makes 1. Learning happens in the life itself: every arm starts with nothing, so all experience is paid for.
**A life:** 20 worlds with new operations (random formulas), then 5 whose operations come from another family (bits, divisors, powers, choices; no step in common). Worlds with fewer than 1,000 connections are left out, for all arms.

## Arms
- *Sorting:* terms from short to long go into drawers by how they behave; two in one drawer to the end are a law. No proposals, no learning. (Blind pairs: about 20 times dearer, [room.log](../../results/PROPOSE1/room.log).)
- *Hand rules:* sorting in random order within size; few letters first; letters before size; textbook laws first.
- *Learners:* **own laws** tried first, by past success; **kinds**: how did each kind of term (length, form, number of letters and operations, equal halves: 45 kinds) pay so far, best first; kinds adapting inside a world; only this world; kinds with labels mixed up (control).
- *Frozen order:* what six other lives learned about kinds, given free: the best fixed order I can supply. *Told the best laws:* the floor (greedy).
What a kind is, is supplied by me; which kinds pay is learned.

## Practice (6 lives; [practice.log](../../results/PROPOSE1/practice.log); two earlier versions kept)
Bill to 95% in worlds 11 to 20, sorting = 1: told .29; frozen .40; kinds .41 (all charged .50); random order .69; few letters .80; own laws 1.06 (2.37); mixed-up labels 3.8. My first two learners (own laws; own laws by likeness to past worlds) gained nothing, also after I repaired a stop rule and the counting; likeness was dropped for its price. Whole life summed, learning included: kinds 1.22 times random order.

## Deciding: 20 new lives, once. Bills to 95%, geometric means, ranges draw lives again
1. **Learning what to propose pays once learned:** kinds / random order (the best hand rule in practice), worlds 11-20, all charged. HELD if the upper limit is below .9; FAILED if the lower is above 1; else OPEN.
2. **Reusing one's own laws does not pay:** own laws / sorting, worlds 11-20, all charged. HELD if the lower limit is above 1; FAILED if the upper is below 1; else OPEN.
3. **It carries over to another family:** as 1, in the last five worlds, limit 1 instead of .9.
4. **What is learned is one good order, no more:** kinds / frozen order, worlds 11-20, checks only. HELD if the range lies within .9 to 1.1; FAILED if wholly outside; else OPEN.
5. **It pays back within a life:** summed bills of worlds 1-20, kinds / random order, learning included. HELD if the upper limit is below 1; FAILED if the lower is above 1; else OPEN.

**Forecasts.** 1 HELD .85. 2 HELD .95. 3 HELD .6. 4 HELD .6. 5 HELD .1, FAILED .5.

## What it cannot show
Links between fields of knowledge; that the learner forms its own notion of kind; improvement without end (4 says the opposite); anything about natural collections.
