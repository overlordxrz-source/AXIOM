# SWITCH1: in real choices between methods, does one influence decide the close calls, or do several balance?
Registered 31 December 2026 on the owner's Windows PC (branch pc2/start), before any test file was opened. Question: VC, second half (what decides which way is best). Written by Claude.

Nearest tried: [LAWTIE](../foundations/H1/LAW_AT_THE_TIE.md) (on paper: a switch keeps its worth in close calls, a balance fades), [FILEWAYS](../../results/FILEWAYS/READING.md) (close calls on real files, two packers, one-sided, failed), CROSSLOOK (27 textbook problems, exploratory), LOOK2, different now: no transfer between fields is tested. It is a count: which of the two kinds do real choices belong to? One-sidedness was checked first, on practice files.

## Material
Seven everyday problems with 3 to 6 textbook methods each, every cost an exact count of steps ([choices.py](../../experiments/SWITCH1/choices.py)): sort, smallest k, find text, common part of two lists, find in a tree, compare two texts, store a set. Questions are pieces of installed system files of 16 to 64 KB (code, text, binary); practice and test are different files, split by a hash of the name. Sizes are drawn by lot, evenly on a log scale. Problems, methods, step counts, sizes and descriptions are all chosen by me.

## Measure ([judge.py](../../experiments/SWITCH1/judge.py))
Per problem the two methods most often cheapest on practice. D = log2 of the cost ratio. Knowledge K = 2 × balanced accuracy − 1 of the best single influence (a quantity seen without running a method; chosen and learned on practice files only, afresh for each closeness), judged on test files in rings of |D| ending at .025 (1.7%) ... .8 (74%). 1,000 draws of whole files.
- ONE-SIDED: one method wins over 70% within |D| ≤ .4. TOO FEW: under 150 in the inner ring. NOT SEEN: lower limit of outer K under .2.
- SWITCH: inner K above half of outer K (95%), and *room* ≥ .2. BORDER: the same with room < .2: the influence is all there is, and close calls are its own border; not counted as a switch.
- BALANCE: inner K below half of outer K (95%) and its lower limit ≤ .1. MIXED: below half, lower limit > .1. Else UNDECIDED.

**Gates.** Six made-up problems must get their known answers. No shuffled control may come out SWITCH, BORDER, BALANCE or MIXED. If a gate fails, nothing counts.

**Reading, main list** (problems that are not ONE-SIDED or TOO FEW; at least five needed): "one influence usually decides" if more than half are SWITCH; "balance is usual" if more than half are BALANCE; otherwise "both kinds occur, neither is the rule". The second list (22 other pairs, chosen on practice) is description only: the pairs share methods and are not independent.

## Practice, and forecasts
Changed during practice: 4, then 8, then 40 questions per file; finer rings (a 7% ring was too wide to tell a slow fade from a switch); class BORDER added after "bitmap or list", where density is everything. Practice log: [practice.log](../../results/SWITCH1/practice.log).

| Problem | Practice | Forecast for test |
|---|---|---|
| sort: merge / counting | BALANCE | same, .9 |
| smallest k: heap / split | SWITCH (k) | same, .75 |
| find text: naive / skip | SWITCH (how common the first letter is) | same, .7 |
| common part: side by side / gallop | BALANCE | same, .85 |
| find in tree: level by level / deep first | SWITCH (depth) | same, .85 |
| compare: greedy / matches | NOT SEEN | same, .75 |
| store a set: bitmap / gaps | ONE-SIDED | same, .95 |

Overall: "both kinds occur, neither is the rule" .8. Gates pass .85. In the second list more BALANCE than SWITCH: .95.

## What this can and cannot show
It can refute "one influence usually decides" and "it is always a balance" **for this set**. It says nothing on how often either occurs in the world, since I chose the problems. The test files repeat the same problems, so agreement with practice shows a stable measurement, not a law. Noticed on practice, not tested: the three switches hang on a whole number with few values or on two costs that cancel almost exactly. A fair test needs new problems with a forecast from the cost formulas alone. No outcome is evidence for VC itself.
