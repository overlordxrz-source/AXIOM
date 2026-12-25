# Note (written as the work goes)
## Forecast, written before any run (25 Dec, 23:35)
- Bottleneck in A-D is the comparison with the smallest lead: package-unpaired in B and C (4 and 3 points), package-nothing/random/false in A (7).
- 1 problem, 1 answer: A about 700 kinds, B about 1,500, C 2,500-4,000 (60% that it is over 3,000), D 700-900, E and F 1,000-2,000.
- 8 problems, 4 answers: A about 60, C about 250, E about 150.
- False stop at the required number: under 1% in A-D.
- Extra problems per kind help more than extra answers per problem (90%).
- Biggest unknown: 1x1 -> how strongly difficulty is shared; 8x4 -> spread of leads between kinds (80%).

## Result (programs: core.py model, t1 checks, final.py main run, sweep.py unknowns, t2 other world, t3/t4 extra checks; main.py = first pass with 4,000 runs)
| case | 1 pr. 1 ans. | 2 pr. 1 ans. | 4 pr. 1 ans. | 8 pr. 1 ans. | 1 pr. 4 ans. | 2 pr. 4 ans. | 4 pr. 4 ans. | 8 pr. 4 ans. |
|---|---|---|---|---|---|---|---|---|
| A | 593 | 312 | 167 | 98 | 257 | 141 | 83 | 54 |
| B | 1071 | 560 | 303 | 173 | 464 | 253 | 150 | 97 |
| C | 2012 | 1050 | 561 | 322 | 860 | 467 | 276 | 179 |
| D | 575 | 299 | 162 | 93 | 246 | 136 | 80 | 52 |
| E | 685 | 356 | 192 | 111 | 292 | 160 | 96 | 63 |
| F | 966 | 498 | 270 | 156 | 413 | 226 | 133 | 87 |

Verdicts at that number, fresh seed, 20,000 runs, in %: pass/open/stop/undecided
A 1x1: 79.50/2.83/0.31/17.36; 2x1: 80.27/2.77/0.30/16.66; 4x1: 79.77/2.82/0.29/17.12; 8x1: 81.20/2.73/0.29/15.78; 1x4: 80.74/2.90/0.34/16.01; 2x4: 80.25/3.06/0.26/16.44; 4x4: 80.26/3.03/0.31/16.40; 8x4: 80.03/2.83/0.27/16.86;
B 1x1: 80.34/18.35/0.12/1.18; 2x1: 79.94/18.85/0.11/1.10; 4x1: 79.53/19.11/0.14/1.22; 8x1: 80.30/18.51/0.10/1.09; 1x4: 80.49/18.32/0.15/1.04; 2x4: 79.66/18.89/0.15/1.29; 4x4: 80.81/18.03/0.10/1.05; 8x4: 80.23/18.55/0.09/1.12;
C 1x1: 80.03/18.35/1.58/0.04; 2x1: 79.88/18.51/1.55/0.06; 4x1: 80.06/18.14/1.76/0.03; 8x1: 80.27/18.02/1.68/0.03; 1x4: 79.92/18.31/1.73/0.04; 2x4: 79.80/18.31/1.83/0.07; 4x4: 80.16/18.20/1.59/0.03; 8x4: 80.32/18.05/1.60/0.03;
D 1x1: 80.58/18.73/0.00/0.68; 2x1: 80.11/19.23/0.00/0.66; 4x1: 79.80/19.50/0.00/0.70; 8x1: 79.70/19.66/0.00/0.64; 1x4: 80.14/19.11/0.00/0.74; 2x4: 80.75/18.55/0.01/0.69; 4x4: 80.33/18.88/0.00/0.79; 8x4: 80.20/18.95/0.01/0.84;
E 1x1: 0.27/0.07/80.36/19.29; 2x1: 0.18/0.09/80.30/19.44; 4x1: 0.34/0.08/79.99/19.59; 8x1: 0.21/0.07/79.93/19.79; 1x4: 0.19/0.08/79.91/19.81; 2x4: 0.22/0.11/79.21/20.45; 4x4: 0.18/0.07/80.48/19.27; 8x4: 0.21/0.08/80.43/19.28;
F 1x1: 0.21/0.08/80.44/19.26; 2x1: 0.24/0.11/79.01/20.64; 4x1: 0.26/0.09/80.14/19.52; 8x1: 0.27/0.07/80.06/19.60; 1x4: 0.25/0.11/80.53/19.11; 2x4: 0.22/0.11/80.25/19.41; 4x4: 0.25/0.07/80.00/19.68; 8x4: 0.24/0.09/80.94/18.73;

sd (points) of one kind-mean difference, and K/sd^2 (sd as a fraction)
1x1 sd 50.5 A:2323 B:4195 C:7881 D:2252 E:2683 F:3784
2x1 sd 36.4 A:2352 B:4221 C:7915 D:2254 E:2684 F:3754
4x1 sd 26.7 A:2341 B:4248 C:7865 D:2271 E:2692 F:3785
8x1 sd 20.2 A:2410 B:4254 C:7919 D:2287 E:2730 F:3836
1x4 sd 33.2 A:2333 B:4213 C:7808 D:2234 E:2651 F:3750
2x4 sd 24.5 A:2347 B:4212 C:7774 D:2264 E:2664 F:3762
4x4 sd 18.7 A:2369 B:4281 C:7878 D:2283 E:2740 F:3796
8x4 sd 15.0 A:2398 B:4308 C:7949 D:2309 E:2798 F:3864
curve points used for K, normal theory vs right/wrong: largest gap 0.018867924528301883

Uncertainty of each number from chance in the simulation: about 1-2%. Far larger: the unknown choices (sweep.out).

## Model
See the head of core.py. Base: difficulty shared .70, text-suits-problem .10, luck of the draw .20 of the hidden variance;
the same text twice agrees in 81% of problems, two arms in 75%; every pair of arms differs from kind to kind with sd 10;
kinds differ in difficulty by sd 10 points. These shares are my choice, not measured.

## What failed or was imprecise
- Forecast scored: right on A at 8x4 (60, got 54), on "more problems beat more answers", on the biggest unknowns.
  Wrong: C at 1x1 (said 60% over 3,000; got 2,012), D (said 700-900; got 575), E and F at 1x1 (said 1,000-2,000; got 685 and 966), E at 8x4 (said 150, got 63),
  "false stop under 1% in A-D" (C has 1.6-1.8%).
- Also wrong: B at 1x1 (said 1,500; got 1,071) and C at 8x4 (said 250; got 179). Nearly all forecasts were too high.
- One change at a time in sweep.out; both corners together in t5_combined.out.
- World 2 gave up to about 4 points less than 80% at 8x4. Traced (t4): its kind-mean differences have a 1.5-2% larger sd; normal theory with its own covariance
  gives 77-79% there. The rest is chance (2,500 runs: +-0.8).
- t3_direct.py took 92 s, longer than the "about a minute".
- The sweep uses the normal-theory method; it is not a replacement without proof: it agreed with the right/wrong simulation in all 48 base cells and in 63 changed-world cells (t3).

## Added after a last check (t6)
- False stop in C is highest BEFORE the needed number: 5.5-5.8% at 55-75% of it (right/wrong, t3 part B: 1189 kinds at 1x1, 415 at 4x1, 101 at 8x4). A, B: at most about 0.4%, D below 0.1%, at any number.
- At the needed number the other verdicts hardly depend on the unknowns, with one exception: if the text arms move together (rho .9) at 8x4,
  C needs only 123 kinds but then has 5.1% false stops (right/wrong, 6,000 runs), 10.5% open, 3.2% undecided.
- With 4 answers, sharing .85 needs slightly MORE kinds than .70: the text part was held at .10, so luck of the draw fell from .20 to .05 and more answers have less to average away. Not a sign that sharing hurts.
- Pilot formula: v = (share of problems where two arms disagree) - (1-1/R)*(share where the same text twice disagrees); sd^2 = tau^2 + (v - tau^2)/P; K = c*sd^2,
  c about 2,350 A, 4,240 B, 7,870 C, 2,270 D, 2,700 E, 3,800 F. In t6 the formula's sd is 1-4% above the exact one; part of that is my printout, which sets case F's sd beside case A's disagreement.
- F at 2x1 (498) and E at 2x4 (160) gave 79.0 and 79.2% on fresh runs: 1-2% too low; normal theory says 503 and 161.
- "Agreed" for the 63 changed cells means: wanted verdict 78.1 to 82.0% where 80% was expected. The two combined corners (t5) were not checked with right/wrong answers.
