# Review of SWITCH1 (31 December 2026)
**Verdict: run as registered, and the verdicts reproduce. Both balances hold. Neither switch shows one influence outweighing the rest: one comes from a step charge, the other from one answer at which one method can never lose. "Both kinds occur" falls.**

Programs, logs: `results/SWITCH1/review/`. My splits came after seeing the results: they refute readings, not prove a new count. K inner = within 1.7%, outer = 32 to 74%.

## What falls
**1. "Smallest k" is a switch only through the charge.** The three-way split needs a second less-than test for elements not below the pivot, but pays for one; heap pays for every test. In 66% of the closest calls the split ends after one pass at exactly n+3, and heap also costs about n (median gap 2 steps in 226).
- Second test charged: K .01 inner, .61 outer, **BALANCE**.
- One-pass questions left out: −.07, .74, BALANCE.
- At n 400 to 6,400 the lump grows: 85% one-pass.
- Even as charged it is UNDECIDED with outer ring .8 to 1.6, cut two thirds, inner ring .0125, k ≥ 3, text alone, or near-copies removed. Code alone: −.07 (107 cases).

**2. "Find in tree" is a rule about the deepest level.** Trees end at depth 5, where deep first can *never* lose. These are 28% of the closest calls and supply all the knowledge: "depth 5 or not" alone gives .45 and .46. At depths 3 and 4 level by level wins 57% and 50%. Without depth 5: −.15 inner (149 cases, one too few); BALANCE in rings of .03, .05, .1. A real jump, silent for other depths.

**3. The rule cannot tell these apart.** A made-up balance in which one way never wins in a quarter of the questions gets SWITCH (.43, .40). So does a balance plus 3% of questions a hair apart (.78, .31).

**4. The outcome hangs on this.** With both corrections no main-list switch remains, and the registered rule would print "balance is usual" (3 of 5; post hoc). "Both kinds occur" is the rule's *otherwise* case: it can be printed without any switch.

## What holds
|item|result|
|---|---|
|Step counts|No error on 5,000+ random inputs per method. Not checked: heap sort, storing sets, scan, counting. "Matches" is a formula, never run|
|Six verdicts|All reproduced with own code|
|common part|BALANCE for all inner rings, slices, cuts, fields, larger inputs|
|sort|BALANCE for all slices, cuts, outer rings; MIXED with inner ring .05 or .1; untestable for large n|
|find text|UNDECIDED. Compares two influences (first letter, length). 63% of its closest calls have m = 2, a tie made by charging 1 per shift|
|Influence chosen afresh|Harmless where decided|
|Registration|Committed before the run, code unchanged; rebuild identical (two problems compared)|
|Leak|One identical file; 97 of 756 share over half their pieces. Removing near-copies changes only smallest k (UNDECIDED) and find text (SWITCH)|
|Forecasts|Mostly repeat practice|

## Changes to READING.md
- "Real choices of both kinds exist in this set." → "Two choices between textbook methods, with my step charges, are balances. Two were labelled SWITCH; one comes from a step charge, the other from the deepest tree level, where one method can never lose."
- "...worth a great deal when the race is clear and nothing when it is close, as LAW_AT_THE_TIE says." → "...tells much (.93) or something (.48) when the race is clear, and nothing detectable within 1.7% (upper limits .17, .11). This fits LAW_AT_THE_TIE; worth in tries was not measured."
- "In the switches it stays worth about the same." → "Depth keeps its K (.46, .45); k loses a third (.68, .43)."
- "The switches hang on whole numbers with few values." → strike.
- After the outcome add: "The rule's *otherwise* case, not evidence for switches."

## A decisive next test
New problems, kind forecast from the cost formulas alone. Two defensible charges each; both must agree. A switch must keep K without answers at which one method can never lose, without ties closer than a fixed number of *steps*, and when inputs grow tenfold. Point 3's cases as gates. No near-copies. "Both kinds" only if each is shown.
