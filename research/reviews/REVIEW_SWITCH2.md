# Review of SWITCH2 (31 December 2026)
**Verdict: honest and reproducible. "No SWITCH" holds in every variant I tried, but was nearly certain beforehand. "No BORDER" falls with one simple influence. "Balance is usual" is a coin toss at a threshold: withdraw it.**

Programs, logs: `results/SWITCH2/review/`. My variants are post hoc: they refute readings, not prove new ones. K inner = within 1.7%.

## What falls
**1. "Balance is usual" (4 of 7) hangs on .0003.** Long numbers is dropped because one method wins 70.03% in count A; the limit is 70%. Were it usable: 4 of 8, "neither is the rule". Word list stays in at 69.5%.
- Files drawn again, only this limit moving: "balance is usual" in 49%.
- "Neither" also comes out with ties of 0, 5 or 20 steps left out instead of 10, halves swapped (2 of 6), code files alone (3 of 6), outer ring .2 to .4.
- It survives other slice numbers, inner ring .05, outer ring .8 to 1.6.

Count A is lopsided too: Karatsuba pays for additions, school multiplication does not.

**2. "No BORDER" depends on how an influence is written.** In powers the list has the *share* of ones; the registered forecast table names the *number*. With the number (learned on practice files) both counts give **BORDER**: inner K .79 and .74.

**3. The theory was hardly tested.** On random smooth formulas with freely drawn sizes the rule gives **0 SWITCH in 200 usable**, 142 BALANCE, 10 BORDER. The ten problems draw sizes freely too.

**4. One verdict is an artefact.** Code a text, count B, "NOT SEEN" (−.24): the outer ring has 0 cases on one side, 3,603 on the other. With outer ring .2 to .4 both counts say BALANCE.

## Weak points
- **Two counts, not always two tests.** They name the same close winner in 100% (powers), about 84% (three tables), elsewhere about half.
- **Power.** At 200 to 600 close calls an influence must be right in about 90% to pass reliably, at 1,300 in 80%. The intervals say more: in the four balances inner K is at most .25.
- **Powers, BALANCE to UNCLEAR.** K hardly moved (.19 to .14); its lower limit rose to .102, the bar is .1. Imprecision is rewarded.
- **A hidden jump.** Long numbers, count B: the remainder of longer by shorter has inner K .35 [.31, .40]; the best listed has .15. Powers of two, parity, field: none.
- **10-step rule.** Removes 9 to 65% of the closest calls. Without it: still no SWITCH.
- **Larger inputs, text or binary alone:** too few problems.

## What holds
- Step counts: all but shortest ways written again, 250 random cases, no disagreement.
- All verdicts, with my own program.
- The four balances, mostly; three tables flips in one count when halves are swapped.
- The extension: committed before run 2, rule unchanged, disclosed. Same files, verdicts seen: no confirmation.

## Changes to READING.md
- "**"balance is usual"**, 4 of 7... any problem." → "The rule printed 'balance is usual' (4 of 7), hanging on one problem at 70.03% against a limit of 70%: no finding. No listed influence gave SWITCH or BORDER; the number of ones, not listed, gives BORDER in powers."
- "The theory's forecast, no switch among the ten, was not refuted." → "No switch in the seven problems that could be judged. Random smooth formulas give none in 200 either, so the theory was hardly tested."
- "Even where one influence... (.14)." → "In powers, length knows .99 far out and .14 within 1.7%; the number of ones still knows .79."
- "This is what LAW_AT_THE_TIE says about sums of smooth parts." → "This fits LAW_AT_THE_TIE, as almost any smooth formula would."
- "in the other balances" → "in the four balances, with this simple learner".
- Code a text, count B: "-.24" → "not measurable".

## Continue?
Not in this form. One more test is worth it only if the theory names **in advance** problems that *must* be switches (a yes-or-no property times an amount that can be small) beside ones that must not.
