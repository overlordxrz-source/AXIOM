Written before any reviewer training run. Exploratory, post hoc; chosen after seeing X2b's table and the X3b review. 40% of the table.
Order P1..P7; no new job starts once 1,700 s of training CPU are used. Recipe = registered one unless stated.
P1 control: replay ALIGN 3201/Z48 (expect exact: val .893 held .882), then continue to 4,000 steps ignoring the stop.
P2 ALIGN restarts, all nine abelian cells: 9 embedding inits (init 0 = registered seed s+5; others s+5+1000r), 500 steps each, keep best validation
   (ties lowest init), finish only that one (<=2,000 steps, stop at val>=.95). Control: init 0 must match recorded curve.
   Forecast: >=8 of 9 cells reach held >=.90: probability .55. Mean held .92.
P3 SCRATCH told ONLY that the table is commutative: every fitted (x,y,z) also enters as (y,x,z). Three cells 3201/Z48, 3202/Z2xZ24, 3203/Z4xZ12, 10,000 steps.
   Forecast: at least 2 of 3 reach .90: .60. (validation/held unchanged; mirrors of fitted entries are in held, so also report held entries with unfitted mirror)
P4 SCRATCH 3201/Z4xZ12 (steepest recorded tail) to 30,000 steps. First 10,000 must match the record. Forecast held >=.9 by 30k: .35.
P5 SCRATCH 3201/Z48 two new inits, 10,000 steps. Forecast any >= .9: .03.
P6 SCRATCH 3201/Z48 weight decay 3, 10,000 steps. Forecast >=.9: .15.
P7 SCRATCH 3202/Z2xZ24 at 55% to 20,000 steps. Forecast >=.9: .65. One success makes the needed fraction 55% at that budget.
Reading: P2 >=8/9 means "not reached" holds for single fits only. P3/P4/P6 success means 4% is a property of the baseline recipe, not of learning from scratch.
--- Added after seeing P1-P3, before running:
P8 false acceptance under restarts: seed 3203 (widest init spread), targets D24, comm_isotope, near48 at 40%, same nine-init rule. Forecast: all rejected (.9).
P9 body strength: continue committed body 3203 (1,750 steps) by 2,000 steps with a fresh optimizer (total 3,750), registered recipe otherwise; redo its three abelian
   ALIGN fits at 40% with the registered init. Recorded .729/.685/.751. Forecast: mean rises by >= .10: .55. Compare body 3202 (4,000 steps) .943.
   Run only if total training CPU stays under about 30 minutes.
--- Added after P4 (grokked at 23,000 steps), before running: P7 is replaced, since the open question is now whether P4 is typical.
P10 SCRATCH at 40% to 30,000 steps, registered recipe and init, two cells NOT picked for a rising tail: 3202/Z48 (recorded .025, the median of nine) and
   3203/Z4xZ12 (recorded .012, the lowest). Forecast: first reaches .90 (.40), second (.25). Order: P10 first cell, P8, P10 second cell, P9 only if CPU allows.
   Stop train.py once P6 is written.
--- Added after P6 (weight decay 3 reached .920 held within the registered 10,000 steps), before running. P10 above is withdrawn, P9 dropped for CPU. train.py stopped during P7 (no row written).
P12 SCRATCH 40%, weight decay 3, registered init, cap 15,000 (report 10,000 too): 3202/Z48, 3203/Z4xZ12, 3202/Z2xZ24. Forecast: at least 2 of 3 reach .90 by 15,000: .65.
P8 as above.
P13 SCRATCH 30%, weight decay 3, 3201/Z48, cap 20,000. Forecast reaches .90: .25. Only if CPU in this process is under 450 s at that point.
