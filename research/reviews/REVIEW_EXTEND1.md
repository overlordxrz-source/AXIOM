# Review of EXTEND1 (24 December 2026)
*Independent reviewer, no stake. Own program (own generator, lister, arms) in `/private/tmp/claude-501/s/578582102183/scratchpad/review_extend/` (temporary). An automated advisor saw my notes and suggested several of the checks and the verdict rule; the numbers are my own runs. "Solved" = of 20 test functions; brackets = 95% intervals.*

**In short**
1. **The registered numbers are real.** They come back on 400 fresh fields with my own code, and the program and the bill are clean.
2. **The conclusion is weakened.** A search *without any helper* that works from both ends solves **19.03**, *effect* **17.31**, at the same or a smaller total. It beats *effect* at every length I tried (none, 7, 9, 11, 13).
3. On top of that better search a self-made helper still adds +0.47 [0.37, 0.56] at W = 11. That is real and halves the remaining failures (0.97 to 0.50 of 20), but it is not shown to reach the 0.5 margin (a second sample of 150: +0.50 [0.32, 0.68]). The score is close to its ceiling of 20.

## 1. Rebuild (W = 11, B = 1,000,000)
|effect minus|registered, 200 fields|mine, 400 fresh fields|
|---|---|---|
|plain|+0.70 [0.43, 0.98]|+0.84 [0.62, 1.06]|
|effect_part|+1.04|+1.02 [0.84, 1.20]|
|order|+1.32|+1.39 [1.17, 1.60]|
|told|−1.76|−1.75 [−1.95, −1.54]|

## 2. Audit
- **Order of events holds.** Registered 12:27, program built 12:30, first counted file 12:39; program and reader unchanged since. The first 6 counted fields rerun bit for bit; the reader's output is reproduced exactly.
- **Caps hold.** Every arm uses exactly 1,000,000 (*order_x4* 4,000,000). *hindsight* prints B whatever its 50 trials cost; the text calls it a ceiling, so this is acceptable.
- **No leak.** Only *told* and *hindsight* use h or the test functions. No arm uses their number.
- **One undercharge, harmless.** A candidate costs 31 although one 961-value table is filled for each step of its body. Full charge: 8,900 instead of 5,500 per field; *effect* changes by 0.02.
- **Not charged, for any arm:** comparing the list with the answers of the test functions, and looking up training tables. State it.
- **The score cannot favour *effect* over the other helper arms** (*blind* uses shorter trial lists, as registered). The learned prices do not matter: *effect* with the untouched prices solves 17.29.
- **"h itself among the candidates" is a strict test** (equal table or swapped places). A near copy of h counts as "no", so 57 of 200 is a lower bound for useful finds. The lead over plain is +1.79 in those 57 fields and +0.27 ±0.26 in the other 143.
- "Half of the functions use h": in fact 8.1 of 20, because draws without h are thrown back.

## 3. Rivals at equal total (same 400 fields)
|rival|solved|effect minus rival|
|---|---|---|
|plain, best of the fixed prices tried (tuned on 150 other fields)|16.46|+0.85; the original prices were already as good as any|
|order learned from a small first list (B/10), 9/10 on one list|16.04|+1.28|
|up to three stored parts|16.10|+1.21|
|only true parts of solved expressions|16.22|+1.09|
|**both ends, no helper**|**19.03**|**−1.72 [−1.94, −1.49]**|

- *Compress with the same trial of candidates* is *effect* itself, so it was not built.
- **Both ends:** 8/10 of B on the plain list. For a function not in it, ask 12 places, then work backwards from these answers (undo φ, subtract a listed function) until a listed function appears; each backward step costs 1. It uses 0.83M on average, 1.00M at most, and fewer questions (162 against 187, proposals not counted, same count for both). This version splits its pool by the number of functions still to come, which no registered arm may know. **Without that knowledge,** with a fixed limit of 10,000, 3,000 or 1,000 steps per function, it solves 18.95, 18.82 and 18.59, still 1.28 [1.06, 1.50] ahead at worst. Its backward work is paid per function, not once per field, but is small: at the limit of 1,000 about 80 steps per function.
- **Checks.** Success needs all 31 values equal. Check of the code only: on 13,200 noise tables, 13,200 functions with one wrong value at an asked place and 13,200 with one at a place not asked it "solved" none. If its second index is charged 1 per listed function, it still solves 18.94 (150 other fields; 18.97 without that charge).
- **It is not in the registration,** so the registered pass stays a fact. It needs φ and + to be undone, which holds here and not everywhere. The project already met this rival: "the strong rival is search from both ends, not plain search" ([check of 24 December](../assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md)).

|length|plain|effect|both ends|both ends + helper|
|---|---|---|---|---|
|none (60 fields)|19.40|18.58|20.00|20.00|
|7 (150)|18.69|18.71|19.83|19.94|
|9 (150)|17.68|18.34|19.59|19.82|
|11 (400)|16.48|17.31|19.03|19.50|
|13 (150)|15.34|16.12|18.47|18.89|

## 4. Wording
- **"Abstraction and not mere reuse": holds in a narrow sense.** Two places beat one place, and beat true parts (+1.09), in a world whose hidden helper has two places and where that shape was supplied.
- **"A factor of about four at most lengths": overstated.** By the reading's own table it fits two of four lengths (+0.60 at 9 and −0.70 at 13, both intervals exclude 0). It is measured against *order_x4*, whose base is the weaker *order*. Against plain search at 11 words: twice the calculation +0.27 [0.04, 0.49], three times −0.03 [−0.26, 0.20], four times −0.18 [−0.41, 0.05]. Three fits best, four is not excluded, two is too little.
- **"No new growth law": say "not shown".** One multiplier at four lengths cannot decide it. *told* minus plain grows (0.65, 2.17, 2.47, 3.75 at 7, 9, 11, 13): the helper's own worth rises, the finding gets worse.
- **"Pays only in the middle": wrong at the long end tested.** At 13 words I get +0.78 [0.43, 1.13] on 150 fields; the registered +0.35 [−0.08, 0.78] on 60 was simply undecided. At 7 words I get +0.03 [−0.18, 0.24]. Say "pays from about 9 words, up to 13 at least".
- **"Finding better candidates has more room than choosing better": does not follow from the numbers given** (0.96 for choosing, 0.80 for the rest). My split test points the same way, though: choosing on ten test functions and scoring on the other ten adds only +0.10 ±0.29 (120 fields).
- **Recognition:** 54 of 60 and 32 of 60 are right, the failure is stated. "Pure noise 0 of 60" is certain on paper. "Longer search does not replace a new word" (2.65 against 12.40) compares with a first table that is noise half the time; use the fields without noise (4.97 against 18.57), and say that *first_x4* has a new word too, only a badly chosen one.
- **Margin and choice of W = 11: honest.** The rule was a mean of at least 0.5 with the interval above 0, and it was met. The interval reaches below 0.5, so the margin itself is not proved by that run (mine does). W = 11 and the harder tests were chosen after practice; the registration says so, the reading does not and should.

**Not checked:** part 3; my own rebuild of *editor*, *blind*, *foreign*, *storeall* and of part 1; lengths above 13 or of 5 words; many more than 20 functions per field; harder tests where both-ends search is not near 20.
