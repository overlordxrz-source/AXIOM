# Independent review: TABLES1, slices A, B, C and P6 (30 December 2026)
Fresh reviewer, own programs. My learners: a bent ridge of fixed strength, and extra-trees. Percent = loss saved, 95% intervals.

## Steps
1. **Code, leaks, order: PASS.** No way, measure or trial run reads a hidden cell; no paper is in both training and test. Controls and the A and C main logs reproduce. Registration 19:25:15, fresh tables 19:25:36; addition 19:26:25, A verdict 19:26:29; C's rules 19:29:51, its tables 19:30:21. P6 (19:31:02) was committed while C was being scored, before any verdict (19:31:26). The four frozen programs are unchanged; the extended `extract.py` (one part each) and `pool.py` rebuild A and B byte for byte.
2. **Recomputation: PASS.** Winner on A .5320, as logged. Three ways by hand agree on 206 columns, except in one multiplication table, where every column ties as "best".

| my ridge | A | B | C |
|---|---|---|---|
| P1 | +7.3 [4.5, 10.1] | +4.9 [2.5, 7.1] | +6.5 [4.8, 8.2] |
| P2 | +10.9 [7.8, 14.4] | +7.3 [4.5, 9.9] | +7.5 [5.6, 9.4] |
| P3 gain | .062 [.036, .088] | .010 [−.081, .068] **fails** | .049 [.034, .065] |

Trees on A: P1 +3.4 [1.5, 5.3], P2 +4.2 [2.4, 6.1].

**NOT RUN:** P4 and the registered judge (P5) with my own code; replay of B's main log and the `fields` logs; "only one way within 5%" (12 noisy hidings).

## Attacks
1. **Twins: PASS.** Without 115 A tables that repeat seen numbers or share 30% of them with another: P1 +7.7, P2 +10.5, secure. Up to 41 B tables repeat earlier numbers (kept).
2. **Is the look fair? PASS, wording too strong.** Three better-fed looks reach at most +0.9 [−0.0, 1.9] on A. Trees on B and C: −1.3 and +0.5, not secure; with equal table weights +0.5 [0.1, 1.0] on B.
3. **Is the build a cheap trial run? PARTIAL, the main caveat.** By their formulas most of the 19 relation measures resemble a fit check for one of the ways (correlation: line; bend: rows above and below). `nolink` removes nine. Without all 19 the gain is gone (A +0.8, B −0.4, C +0.4), but only six size-like measures remain, so this cannot separate structure from cheap fit checks. Against a one-try trial run, of similar cost, the build wins: A +5.9 [1.3, 10.4].
4. **Weights: PASS on A and C, PARTIAL on B.** Fields drawn too: P1 A [2.5, 12.2], C [4.3, 8.7], B [−1.1, 8.8] (five biology tables). Equal table weights: +5.3, +6.3, +6.1, secure. Whole blocks of kin fields left out: +8.5, +4.8, +6.7.
5. **Odd columns: PASS on A and C, PARTIAL on B.** Without near-copies of another column (27%): P1 A +8.8, C +6.2, secure; B +4.3 [−1.0, 9.0]. P2 secure on all.

## Slice B: FAIL for the main claim
P1, P2, P5 hold; P3 fails, also with my ridge. (It holds against my tree look; that rescues nothing.)

## Slice C: acceptable, as a declared follow-up
The registered P1 to P5 hold. The new field rule did not make the result: with the nine excluded textbook tables back, P1 to P3 still hold. **But these are mostly not new papers:** 943 of 1,143 (82%) gave a table to A or B, including *every* paper outside learning. The 200 new papers, all learning, give P1 +2.1 [−0.6, 4.8], P2 +3.7 [0.7, 6.9], P3 gain .028 [−.005, .062].

## P6: PASS as registered, explanation PARTIAL
Mine on C: smallest quarter +4.0 [0.4, 7.7], largest −3.6 [−5.9, −1.2], difference .040 [.015, .064]; same direction inside 9 of 9 fields. It goes with rows, not securely with columns; hidden cells are a fifth by design, inseparable from size. Mostly the trial run changes: against the winner it saves 0.8% on small and 11.5% on large tables, the build 4.8% and 8.3%. With twenty tries instead of five the lead on small tables is no longer secure (C +1.9 [−1.8, 5.6], B +1.7 [−2.0, 5.3]).

## Sentences in READING.md to change
- **"It is worth most on small tables": not shown.** Against the usual winner the logs give, smallest and largest quarter: A 5.2/3.6%, B 5.6/8.7%, C 6.7/9.1%. Only the *lead over five tries* is greatest there.
- "simply trying is better", "When does knowing beat trying?": add "five tries".
- "The look tells nothing here": "at most about 1%".
- **"A machine can learn to read its own trials": not shown.** Learning from trials alone, against the plain trial run: A −0.8, B −1.3, C +1.8, none secure. Build *plus* trials helps; P5 failed on A.
- "many of its papers": 82%, and all those outside learning.
- P4: give intervals; A rests on one field, C on two, upper ends 3.0 and 3.4 pass the 2% line.
- "hidden structure", "decides": "simple relations among visible cells", "predicts".

## Verdict: **established with caveats**
Supported: *in these tables, relations among visible cells predict part of which of eleven supplied ways fills a column best; how to read them carries over to other fields; the looks tried add at most about 1%; a five-try trial run does about as well overall.* P1 and P2 held on all three slices, P3 on two; the main claim rests on C and must carry that history. Not supported: discovered structure, or VC beyond this menu.
