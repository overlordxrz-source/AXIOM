# Independent review of CROSS1 (24 December 2026)
*Fresh reviewer, no share in the work. **Recomputed**: own program on the raw files. **Measured**: new runs of mine, designed after seeing the data, so exploratory. Scripts: /private/tmp/claude-501/s/723110316957/scratchpad/review_cross1/ (temporary). Limit broken: for nine minutes two of my processes ran side by side, because I failed to stop one. Of the author's follow-ups I saw commit titles only. THIRD VERSION: two items still running.*

## Verdict: established with caveats
The numbers are right, and "undecided, twice" stands.
1. **With practice, .80 is not the network alone.** Practice ran once per network, and its outcome hangs on rounding. Repeated, the start explains .54 [.41, .66] of the variance, the single practice run the rest (section 6).
2. **Q1 hangs on 2 of 144 runs:** network 204 on set 12. At the level of its other sets the share would be .95 [.87, .98], a "yes". Without networks 211 and 212 it is .53 [.28, .92].
3. **The "90%" interval covers the true share in only 65 to 86% of tables like these.**
4. *What to conclude:* with practice, open in both directions. Without practice the start matters beyond doubt, probably for at least half (my odds: 85%), not shown.

## 1. Chain
|row|result|evidence|
|---|---|---|
|registration|PASS|253cb85, 15:18:33; files unchanged since|
|runs|PASS|8 of 96 files replayed (7 networks, both arms, both orders), equal apart from the seconds|
|raw data|PASS|48 + 48 files, 3 lines each, 15:18:42 to 15:33:46|
|reader|PASS|equal byte for byte|
|starting states|PARTIAL|weights equal mine in 8 of 8 checked so far; the optimiser's state is not saved, so runs with practice cannot be continued from them|

## 2. Intervals (recomputed)
Shares equal the reader's. REML gives the same by construction, so it confirms nothing.

|90% interval|with practice (.80)|without (.70)|
|---|---|---|
|registered, 200,000 redraws|.47 to .97|.46 to .82|
|same, corrected for bias and skew (BCa)|.37 to .96|.54 to .86|
|leaving out one network at a time|.13 to .97|.51 to .88|
|F-based, normal|.68 to .89|.55 to .83|
|normal, all four parts uncertain|.61 to .88|.50 to .81|
|parametric bootstrap, normal|.66 to .88|.53 to .81|

|4,000 made tables each|covers|wrong "yes" if truly .5|"yes" if truly .8 (with), .7 (without)|
|---|---|---|---|
|with, drawn from the 24 real networks|65 to 68%|**32%**|55%|
|with, other heavy tails; normal|79 to 83; 86|3; 3|51 to 69; 91|
|without, drawn from the 24 real networks|80|3|46|
|without, other heavy tails; normal|75 to 78; 85|2; 4|19 to 28; 56|

So a "yes" with practice would have been worth little, and "undecided" says little against a large share.

## 3. Attack points
|point|result|evidence|
|---|---|---|
|1 interval|PARTIAL|section 2; the reader's self-test used normal data only|
|2 two networks|PARTIAL|211 and 212 carry 63% of the network's sum of squares, 204 carries 76% of the fit's. On ranks .89, on raw updates .60. Without practice 209 carries 34%; without it .59|
|3 question set|PARTIAL|up to .18 not excluded (95%), both arms; the sets share 68% of their far questions, so only small differences were tested|
|4 costs|PASS|section 4|
|5 same facts|PASS|walked the circle: all 472 practice facts are in the direct set of both arms; 950 unseen questions, none in training|
|6 wording|FAIL in part|section 5|
|7 program|PASS|no leak between arms, sets or orders; 144 different order seeds. Effect of the 95% mark: still running|

## 4. Practice charged (recomputed)
A practice update shows 59 x 8 = 472 answers in 472 loops, a direct one 1,236 answers in 2,472 loops (code, lines 23 to 25 and 34). Practice took 800 to 1,800 updates, not 1,000 to 1,800 (packet).

|charged by|gain|networks that gain|
|---|---|---|
|nothing (reading)|3.4 [2.8, 4.1]|22 of 24|
|calculation|2.7 [2.3, 3.2]|22|
|answers looked at|2.2 [1.9, 2.6]|22|
|updates|1.45 [1.3, 1.6]|20|

## 5. READING.md
|sentence|fault|replacement|
|---|---|---|
|"the network (its state before the first direct question)"|correct, but hides that practice ran once|"with practice: the state after *one* practice run"|
|intervals in the table|unexplained|"90%, networks redrawn; covers about 65 to 86%"|
|"Missed by a hair"|too much with practice|"6.5% and 8% of the redraws lie below .50, 5% were allowed; other methods put the lower end at .13 to .68 with practice, .50 to .55 without"|
|"3.4 times ... 22 of 24"|uncharged|add section 4, and "scrambled practice helped as well in the trial"|
|"Among the 22 networks without a miss ... .95"|misleads|"without 204 .95, without 211 and 212 .53"|
|"#102 to #105 missed"|wrong for #105|"#105 (odds .30) did not happen, as its odds said"|
|"agree with the practice round (.86)"|too much|"near the practice round's .86 (with practice only, 12 networks, 1,600 questions instead of 2,000, 8 of 36 runs at the cap)"|
|"most of the difference ... sits in the state of the network"|that is Q1 and Q2|"the largest part in the estimates; at least half is not shown"|
|"none in the choice of questions as such"|too much|"none seen; up to .18 not excluded"|
|"a fifth in the fit"|too much|"with practice three quarters of the fit is one network, which rose on time and stalled below 95%"|
|"Both arms point to the starting weights"|not from these data|"only the arm without practice shows it; with practice the review's repeats put start and practice run at about half each"|
|"unread", "scored once"|cannot be checked|"by the author's account"|

## 6. Strongest alternative
**One accidental practice run stands in for the network** (measured: about half). Practice draws nothing at random, but it amplifies rounding. I listed the 59 symbols in another order, which leaves the mathematics unchanged. Two such practices differ by 2 parts in a billion after one update and by 3% after 500; in 64 bits a little later. Three repeats for all 24 networks (set 11, order 0) give start .54, practice run .46. Network 211: 3,350 (raw), 800, 750, 2,000. Network 212: 4,300, 600, 4,000, 4,000. 206, 219 and 222 turn slow once or twice. So .80 is roughly .43 [.23, .58] start and .37 practice run. Moving one single weight by its last bit is enough: 212 then jumps at 700, 4,300 or 4,650. Without practice the same change does almost nothing (5,150, 5,100, 5,050 against 5,100). A next design needs practice repeated, as a factor of its own.
Network 204 stalls on set 12 again in 2 of 3 repeats: a real misfit, but in the finish, not in the jump.
Second: set and order had little room to matter (68% overlap; half of the table in every update).

## 7. Forecasts, written before each computation
*An adviser model had suggested the figures for 204, 211 with 212, and the costs before I computed them.*

|computation|forecast|outcome|
|---|---|---|
|replays equal|.93|hit|
|normal methods: lower ends above .5|.8|hit|
|coverage 72 to 84% in tables from the real networks|.75|missed: 65 to 68|
|wrong "yes" there under 8%|.6|missed: 32|
|204 stalls below the mark|.5|hit|
|renaming the symbols changes nothing|.85|missed with practice; led to section 6|
|start under .3 over repeats|.65|missed: .54|
|one last bit moves a jump more than twofold|.85|hit|
|204 stalls again in at most 1 of 3 repeats|.65|missed: 2|
|gain in 22, 22, 20 networks|.75|hit|
