# ARRANGE1: can a search find by itself how to read a list in pieces, from lists of at most 8 items? (registered 25 December 2026, before any of the 22 loops or 4 controls was run)
**Question** (Astra's B, [message](../directives/2026-12-25_PRIMARY_AGAIN_WIPE_AND_ASTRA.md)): "Investigate whether a system can autonomously discover efficient computational arrangements and generalise them beyond trained lengths. Acknowledge existing algorithms and avoid supplying the answer through the experimental language." Total work and steps in a row are separate resources.
**Known, not claimed:** pairwise folding (Ladner and Fischer 1980), finding companions and joining rules (ParSynt 2017 and 2019, AutoLifter; they solve nearly all of these loops from program text). A success is a rediscovery by a small search from examples. *Prior art here:* [FIND_ARRANGEMENT](../designs/FIND_ARRANGEMENT.md) (paper only, "no gain in work"; the owner reopened it for steps in a row), [LIFT](../designs/LIFT.md) (gate L1 failed for the wipe test; this is another question).
**System.** `experiments/lift/arrange.cpp`, frozen with this text. It is given a loop, runs it on all lists of up to 6 items (8 for 0/1 lists, 4 for the pairs of `hamming`) and looks for (1) up to two *companions*, extra running values written with at most two words; (2) for every value a *joining rule* of at most four words over the values of both pieces; (3) a pattern of one round of joining, out of 18, repeated until one piece is left. Before a find counts it must be right on 20 lists of 64 items.
**What the language supplies, said openly:** the frame "cut the list, read pieces separately, combine their values"; the six words; the test whether values of both pieces decide the whole; "smallest summary first"; the list of patterns, pairs among them. *Not supplied:* which values, which rules, that some loops need companions, that pairs are best.
**Outside test set:** the 22 loops of Table 1 in Farzan and Nicolet 2017, transcribed by me ([file](../../experiments/lift/loops22.txt)). *Not blind:* I know these loops. That a second companion may read the first was added after thinking two of them through on paper (mss, max-block-1); my development loops hold a mirror image of mss (found) and one of max-block-1 (refused).
**Controls that must be refused** ([file](../../experiments/lift/controls.txt)): four loops in which pieces have as many different effects as there are lists, so that no short summary exists.
**Arms:** full; no companions allowed; blind (200 companions drawn at random, then the same search for rules).

|rule|asks|
|---|---|
|R1|full arm: at least 14 of 22 loops with an arrangement that is right on all 40 new lists of 1,000 and 4,096 items|
|R2|no false find: none of the 4 controls, and none of the 26 "wrong at length"|
|R3|at least 5 loops found by the full arm and not without companions|
|R4 (descriptive)|loops found by full but not by blind: how much is luck?|

**Forecasts:** R1 (.88), at least 18 loops (.5), R2 (.85), R3 (.85), full beats blind by at most 3 loops (.75). I expect mts-p and mps-p to fail (their rules need more than four words).
**Reported beside it:** steps in a row and total joins at 4,096 items against reading left to right (4,096 steps); the bill of the search; for each loop how many different effects a piece can have, which is the least any summary must tell. Rival without any search: the table "start state to end state", possible for loops with few states only.
**What it cannot show:** learning (the search keeps nothing from loop to loop), novelty, anything about the wipe test. **Stop.** One run per arm, seed 1; a technical failure is repeated once.
