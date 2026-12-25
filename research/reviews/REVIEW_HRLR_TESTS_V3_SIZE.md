# Review of the five HRLR tests, third version: size, cost and chances (25 December 2026)
*Independent reviewer; wrote neither the design nor the check. Programs, outputs, forecasts: [review_v3_size](../../results/HRLR_MATERIAL/review_v3_size/). No model run, nothing trained, OEIS1 not opened. "Computed" means: in models with assumed spreads, not measured.*

## Verdict
**Ready after the must-changes.** The size table of T1 is right, but the size it recommends finds a true lead of 5 points only every second time. T3 usually ends undecided, and its gate in solving is almost never passed even by a better address. T4 names no numbers. The picking in T5 costs more than the test. Material fails before computing does.

**Words.** *Spread* = standard deviation. *Lead* = true advantage in points per 100. *Start* = one training run with its own random beginning.

## 1. T1 recomputed (computed)
One answer per problem. Ranges run from the checker's assumptions to mine, in which the gain of the near relative and of the rivals varies between kinds too.

|kinds × problems|spread between kinds|passes at lead 5|lead 7|lead 10|useless one stopped|
|---|---|---|---|---|---|
|20 × 47|5|43%|79 to 80%|99%|56 to 60%|
|20 × 47|10 *(text: 24 and 37)*|21 to 24%|42 to 51%|79 to 87%|16 to 35%|
|20 × 47|20|7 to 12%|15 to 20%|32 to 42%|2 to 16%|
|120 × 8|5|61 to 67%|93 to 95%|100%|83 to 87%|
|120 × 8|10 *(text: 55 and 78)*|51 to 55%|88 to 90%|100%|73 to 76%|
|120 × 8|20|31 to 33%|64 to 65%|94 to 96%|33 to 50%|

At 120 × 8 the number of answers is the limit: without any spread, lead 5 still passes only in 65 to 69%.

**Kinds needed for 8 in 10, eight problems each** (four answers help this much only if half of the disagreement between two arms is luck of the single try; assumed):

|spread|lead 5, one answer|lead 5, four answers|lead 7, one answer|useless stopped, one / four answers|
|---|---|---|---|---|
|5|160 to 180|100|80 to 100|120 / 60|
|10|180 to 200|**120**|100|140 / 100|
|20|300 to 350|240 to 260|160 to 180|240 to 260 / 180 to 220|

## 2. T2, T4, T5: needed for about 8 in 10 (computed)
|test|"real" and "useless" here|size|
|---|---|---|
|T2|real: the address reaches .6 of what reading finds beyond chance. Useless for HRLR: it reaches all of it|reading 40 points above chance: 60 kinds × 10 questions (79%, 79%). 20 points above: 200 × 10. With the published .26 and .81: 40 × 5|
|T4|real: the swap moves the method 10 points more often than a random swap. Still: no extra change|60 kinds × 4 pairs × 5 starts (82%, 78%) if 15% of the answers change by themselves; 120 kinds at 30%|
|T5, first part|one problem in ten needs both pieces: 6.5 points over all problems|*without picking* 120 × 8 (78%; useless stopped 90%)|
|T5, second part|each piece found .50 against .35, so both together 13 points more often|120 × 8; for .35 against .25 about 240 × 8|

## 3. T3 (computed)
**Chance to pass in finding:** five starts, 960 questions, every field left out in turn, interval over fields as a sample. Section 6 lists five rivals (A0, C, F1, F2, F1 + F2); brackets: the first four. Fields vary by 10, because the notes give gains of 21 and 37 points for two left-out areas. Starts vary by 3; "bad" = 15, because our own H3-E1 showed 16.

|left-out fields|lead 5|lead 10|lead 15|useless one stopped|
|---|---|---|---|---|
|5|0% (1)|5% (7)|26% (31)|not computed|
|8|2% (2)|23% (27)|70% (73)|16 to 21%|
|12|4% (5)|46% (51)|92% (93)|23 to 29%|
|8, bad starts|1% (2)|12% (14)|45% (47)|not computed|
|8, fields vary by 5|10% (13)|78% (81)|100%|31 to 44%|
|*needed for 8 in 10*|over 40|24|10|over 20|
|finding *and* solving, 8 fields, if the lead in solving were as large|0%|4%|47%|–|

**It cannot be as large.** An address helps solving only where it finds something else than its rival. So the lead in solving is the lead in finding times the worth of a right relative:

|finding lead 15, A finds half|lead in solving|beats all rivals: 960 / 4,000 / 20,000 questions|beats nothing, 960|
|---|---|---|---|
|a right relative is worth 10|1.5|1 / 11 / 59%|83%|
|worth 20|3|11 / 52 / 81%|100%|

## 4. Must change
|#|test|fault|evidence|exact words|
|---|---|---|---|---|
|1|T1|the recommended size misses lead 5 half the time|computed: 51 to 55%; with four answers 81 to 82%, useless stopped 92 to 94%|For "**At least 120 kinds with about 8 problems each.**" put: "**At least 120 kinds with about 8 problems each and four answers per problem and arm (with one answer: 200 kinds).** One answer each finds a true lead of 7 points in 9 of 10 cases, one of 5 only in about half. If the gain differs between kinds by 20 points: 260 kinds with four answers, 350 with one."|
|2|pilot|it cannot show the spread between kinds|computed: with 100 problems a true spread of 10 is measured as 0 to 22, a true 0 as up to 18; a gain of 15 is seen in 73%, one of 7 in 22%|Strike " · *far relative (only to see how much its effect differs between kinds of build)*". For "(an assumption; the pilot shall show it)" put: "(an assumption; 100 problems cannot show it. T1 begins with 60 kinds; only the width of its intervals is read, never the lead, and the final number of kinds follows from the width)". For "in about 8 of 10 cases, one of 7 points in 1 of 4" put: "in about 7 of 10 cases, one of 7 points in 1 of 5"|
|3|T3|"intervals over starts and left-out fields" does not say how; one reading passes useless addresses, the sound one ends undecided|computed: every start-by-field cell counted as independent gives 8 to 26% false passes per comparison instead of 2.5%. Over fields as a sample: useless stopped in 16 to 21%. Words at the right: lead 7 passes in 90 to 96%, useless stopped in 76 to 86%|For "intervals over starts and left-out fields" put: "every field is left out in turn, with its own 5 trainings per arm (10 if starts differ by more than 5 points in tuning), 8 fields, 200 kinds with 8 questions. The interval runs over kinds and starts, both sources of chance added, never over single cells. A pass is then called *holds for these fields*. *Holds for fields never seen* needs the interval over fields above 0 as well (about 24 fields for a lead of 10, 10 for one of 15)"|
|4|T3|the gate in solving is almost never passed by a truly better address|computed: section 3|For "A beats A0, C and each hand-made code, in finding and in solving; in solving it also beats *handing over nothing* (else it may only do less harm)." put: "A beats A0, C and each hand-made code in finding, and in solving it beats *handing over nothing*. Its lead in solving over the other arms is reported beside the lead to be expected (lead in finding × worth of a right relative in T1) and decides nothing."|
|5|T2|"find" is not defined, no address is named, a weak reader produces a stop|computed: reader .27 and address .27 give "stop" in 56% (120 × 10); beside a reader at .81 the same address misses three quarters|For "*Reading not above chance: no verdict.*" put: "*Found* = the true one is among the first ten. One ordinary address, chosen on other questions, decides. *Unless the whole interval of reading lies at least 20 points above chance: no verdict.* At least 60 kinds with 10 questions."|
|6|T4|"follows", "stays still", "nothing changes" have no numbers|read; size computed: 82% and 78%|After "If something changes only then, the space is a spare, not idle." add: "*Follows* = the change comes more often than after putting in the address of a random third problem (interval above 0). *Still* and *nothing changes* = at most 5 points more changes than when the same input is run twice (interval below 5). Intervals over kinds and starts; 60 kinds with 4 pairs, 5 starts."|
|7|T5|picking by result builds the pass in, and a useless soup never collects its material; the second part has no stop|computed: if joining never helps, 207,000 problems are screened for 320 picked; if one in ten needs both, 12,400 (187,000 answers). Without picking 7,680 answers do|For "*Problems that need both pieces, picked on separate, repeated runs (with one try each, about 15% look so by luck).*" put: "*All problems for which the record names two pieces, none picked by result; at least 120 kinds with 8 problems.*" After "**Pass:** links find *and use* both more often." add: "**Stop:** not so, and the lead in finding both ends below 5 against its toughest rival."|
|8|section 9|the odds for solving and T5 are out of date and do not fit together|argued: section 6|In the row "T3, in finding *and* solving" put "under .01 as first written, .03 with the changed rule" for ".04"; in the row "T5, both pieces found and used by links" put ".01" for ".04"|
|9|section 9|"no source passes" has no number in kinds|computed: below 100 kinds even four answers do not stop a useless relative in 8 of 10|After "Then that is the result, and the next step is people who mark pairs, not a made-up world." add: "For T1 a source must give at least 120 different *kinds* with 8 solvable problems each, for T3 200 kinds in at least 8 fields. This is counted beside the frozen rule of OEIS1, which stays as it is."|

## 5. What this Mac can pay for (amounts computed, speeds assumed)
Assumed: the 3B model writes 60 tokens a second (memory speed allows about 65) and reads 1,500; an answer has 300 to 2,000 tokens; one small address trains in 10 to 60 minutes.

|step|amount|time|payable here?|
|---|---|---|---|
|pilot|500 answers|1 to 5 h|yes|
|T1, 120 × 8|8,640 answers; with four each 34,560|12 to 80 h; 48 to 320 h|yes if answers are short; material missing|
|T2, 60 × 10|90,000 readings|10 h|yes; needs a reader that sees builds|
|T3, first question (A0, A, C, A+)|160 trainings + 24 for tuning|31 to 184 h|computing yes, **material no**|
|T3, all seven trained arms|280 + 42|54 to 322 h|barely; leave B, B+ and G for later|
|T4|10 trainings of the 3B solver, 4 to 8 h each|40 to 80 h|at the limit of 16 GB|
|T5, first part, not picked|7,680 answers|11 to 71 h|yes; material missing|
|T5 with picking|187,000 answers|260 h and more|no|

## 6. Odds
|line|text|mine|why|
|---|---|---|---|
|T1|.15|.19; .26 with four answers|computed from reviewer 3's belief (lead 1 ± 4). Fair, rather low|
|T2, address reaches 80%|.15|.10 with a strong reader, .25 with the 3B model|argued: a weak reader makes the address look sufficient. "No verdict" has no odds; I say .4 for the 3B model|
|T3, first question, finding|.15|.05 to .06 with fields as a sample; .15 to .17 with must-change 3, .08 to .09 if starts are bad|computed from my belief (A against its toughest rival −5 ± 10). Too high as written, fair for the repaired rule|
|T3, finding and solving|.04|under .01; .03 repaired|argued from section 3|
|T4|.40|.40 for "a method label travels", .15 for "carries structure"|argued: the line does not say which|
|T5|.04|.01|argued: its second part comes only after T3, so it cannot be as likely as T3|

## 7. The cheapest first step that could still end the line
**A count without any model:** kinds, solvable problems per kind, fields. Below the numbers of must-change 9 the line ends with "cannot be tested fairly here", not with "HRLR is false".
**Then a pilot that can say no:** nothing, random, near relative, method in one sentence, on 120 kinds × 8 (3,840 answers, 5 to 36 h). It needs no far relatives. If near relative and method both end below 5, this solver cannot use a handed-over link. That happens in 75% of cases if nothing helps, and in 1% if both help by 5 (computed). It ends the solver, not the idea.

## 8. Should change
- "Kinds of build count more than problems" stops being true near 120 × 8 (computed).
- On OEIS the address by behaviour *is* the answer key, which section 6 forbids. Write: "T3 is not run on OEIS." (read)
- Say who writes down the relations that "break one relation" needs, and how many texts T3 trains on. The study in the notes used 10,573 pairs (read).

## 9. What held
- The size table of section 5, in two models (computed).
- T1 passes a useless relative, or stops a good one, in at most 2% (computed).
- T2's formula E gave no false verdict (computed).
- Whole fields left out, the mark A+, the demands asked before the place, no training first (argued).

## 10. Not checked
The papers, the true spreads, real speeds, whether the 3B model can use examples or read builds, the material counts, OEIS1. My models may be too friendly if starts fall into two groups, as in H3-E1. My reading of the picking (five runs per condition) is a guess. Nobody has checked this review.
