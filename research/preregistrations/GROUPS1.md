# GROUPS1 · can groups of questions with shared needs be foreseen? Registered 1 January 2027, before any group of the unseen files was scored
**Question (VC, centre question 4: can questions together be easier than one by one; the map's GROUPS_FORESEEN_AT_ALL):** do natural questions come in groups (shared needed facts) that can be foreseen from their statements, beyond their order in the files? **Not asked:** what a group saves. Each problem has one recorded proof, so overlap of needed facts is measured, not work.

**Nearest tried:** [X18](X18.md) (same record: does memory of earlier proofs help one problem? control failed), [ONLINE](../foundations/H1/ONLINE_QUESTIONS.md) (on paper: savings of a group that cannot be foreseen are lost), INTERACT (savings can hide from every pair), FORETELL (what the look foretells, made-up worlds). **Different now:** natural problems, and groups are chosen instead of single facts. The dropped line stays dropped: nothing is ordered by facts from earlier proofs; the chooser sees statements and places only.
**Also near:** KNOWING (on paper: which known facts make one question cheap; here which questions need the same facts). PRICING (closed; no translation between problems is looked for or priced). I2_I3 (parked: failures that complete each other; no failures or attempts occur here).

## Set-up, frozen in this commit ([run.py](../../experiments/GROUPS1/run.py))
- Record: 42,131 theorems of the Lean core library in file order, symbols of the statement, earlier facts used. Kept: no copies, at least one needed fact that at most 100 proofs use (facts nearly everybody uses make no group): 23,037 problems.
- A group = one problem and 9 of the next 1,000. **Overlap** = 1 − (different needed facts) / (needed facts counted per problem).
- **Chooser:** adds one problem at a time, by mean likeness of its statement (rare shared symbols) to the whole group so far, plus .2 x nearness in the file. **Rival:** the next nine in the file. **Room:** a chooser that sees the needed facts. Also shown: likeness to the first problem only; by lot from the same file.
- Every fourth file was looked at freely (89 files); the start problems now come from the other files, 3,000 by lot. Range: whole files drawn.
- **Control:** needed facts exchanged among problems of one file. The chooser must not beat file order there (share of the room: upper end below .05), else no verdict.

|| claim | needed |
|---|---|---|
|G1|groups can be foreseen beyond file order|share of the room between file order and all-knowing: range above 0|
|G2|by an amount worth having|that share at least .10|

G1 without G2: "yes, but little". Neither: "not beyond order, with this chooser".

**Seen files (exploratory, [first](../../results/GROUPS1/seen.log), [second](../../results/GROUPS1/pilot_2.log)):** likeness to the first problem alone is *worse* than file order (−.10); the chooser above was the best of ten tried, +.105 [+.022, +.170]. The best of ten looks better than it is.
**Forecasts:** G1 .75, G2 .30, likeness to the first problem alone stays below file order .85, control in order .9.

## Limits known beforehand
One library, one style; file order is made by people who put related theorems together, so it is a strong rival and itself a kind of foresight. X18 has read this record before, so "unseen" means unseen for this question. Windows of start problems may run into files looked at before. Nearly equal theorems that are no exact copies make groups cheaply. One proof per problem: other proofs may share more or less.
