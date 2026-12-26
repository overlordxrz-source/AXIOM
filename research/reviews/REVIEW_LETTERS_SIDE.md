# Independent review: LETTERS1 and SIDE1 (packet of 26 December 2026, part A)
*Draft; the longer re-runs (limit 15,000 instead of 3,000) are still going, their numbers are missing below.*

|row|verdict|evidence|
|---|---|---|
|rules|PASS, one false sentence|LETTERS1 commit 06:53:29, first run file created 06:53:30; SIDE1 commit 06:57:21, first run file 06:57:22. Later edits only append results.|
|LETTERS1|PASS, byte-identical|`FINAL: JOIN / firm`; F 1.35 p .0078, N -.60, D 1.96 p .0039|
|SIDE1|PASS, byte-identical|`VERDICT: NOT SHOWN / firm`; R -.21, p .8242; 118 at the limit, 81 in arm ab|
|runs at the limit|PASS, byte-identical|`diff` empty|
|reading|PARTIAL|points 2, 3, 6 and the list at the end|

## Attack points
1. N below zero: CONFIRMED. N = -.60, 95% -1.10 to -.10, 6 of 8 pairs negative (half right 7 of 8). D = F - N, so .60 of 1.96 is reversal. The join-only idea predicts N = 0 and is itself rejected.
2. Is "join" fair? NO. A made-up world in which only letter order matters (three kept forms +1.28, three reversed -1.18) and the product does nothing gets JOIN in 99.8% of 2,000 draws. Order kept against reversed fits the six form means better than join (squared error 4.5 against 8.5).
   But "xdy keeps most of the advantage" is not safe either: split by arm, fitting words 1.41 arm bc, -.05 arm ab; xdy .17 arm bc, .96 arm ab. (Word ease does not cancel in this split.)
3. ydx and bda: at half right, without ydx, the frozen rule says BOTH (N .16, p .0117), not JOIN. "The rule would still say join" holds at .95 only.
4. Program and rule: PASS for LETTERS1. SIDE1: FAIL on the words. There are 14 orders without ab and bc, not 15; **dbca contains bc**. Without it R -.20, p .81; half right +.21, p .18. Verdict unchanged.
5. Re-run: PASS, five transfers, repository loop and own loop, all numbers equal.
6. PENDING.

**Found besides:** LETTERS1 calls its seed-22 examples "new". All 64 runs on the fitting words with seed 22 were already on record since 25 December (`results/DING2/route1_review/main.txt`, `fine.txt`; 64 of 64 half-right counts equal). So the first gate (F) was decided before the rule was frozen; only N was new. My run with seed 31 is pending.
**In so far:** own loop, all 192 LETTERS1 runs equal to the raw file. Limit 15,000: JOIN, F 1.41, N -.90, D 2.31, xdy 1.53. New examples (seed 31): JOIN, F 1.41 (8 of 8), N -.78, D 2.19 (7 of 8), xdy 1.05.
