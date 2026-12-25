# Check of the text of PAIRS1 before registration (25 December 2026) (DRAFT OF THE REPORT, dev numbers still to come)
*Independent reviewer. Programs and outputs: [results/PAIRS1_rulecheck/](../../results/PAIRS1_rulecheck/). No loop of the wide family was labelled. "Computed" = my own code; "their reader" = `pairs_read.py`, imported unchanged.*

**Do not register this wording.** Three things block it.
1. **A poor field can pass.** One single pair serves 4,981 of 5,000 loops, 19 odd loops do the rest: A, B, C and D are all met.
2. **B does not do its job and should not bind.** It lets a field through in which one companion takes part in 98% of the loops. It fails fields that contain a full pass of the old gate. Report it. Let the *number of parts* bind instead.
3. **The program applies rules the text does not state** (renamed answers, dropped loops, order of labels, undecided bounds). That was the flaw of the last rule in this field.

## 1. Invented tables (167 companions, 13,861 pairs; [tables](../../results/PAIRS1_rulecheck/tables.txt), [both rules side by side](../../results/PAIRS1_rulecheck/proposal.txt))
|table|PAIRS1|proposal|what it shows|
|---|---|---|---|
|T2 one pair serves 4,981 of 5,000 loops|**PASS**|fail|19 odd loops carry A and B|
|T4 8 companions serve 280 of 293 loops|**PASS**|fail|13 odd loops carry B|
|T3 one hub in 1,000 of 1,019 loops, 50 partners|**PASS**|pass, as hub field|B does not stop the hub|
|T6 one hub, 150 partners|fail (B = 1)|pass, as hub field|without the hub: 150 foreign loops, old floor 20|
|T5 Astra's table, 20 partners|fail (B)|fail, just (18 pairs, 19 companions)|the smallest hub field|
|T7 all 105 pairs of 15 companions|fail (B = 14)|fail (15 parts)|105 pairs, few parts|
|T12 A is really 20|**fail** ("at least 10")|–|the greedy search misses what exists|
|T13 a passing field plus 250 easy loops|**fail** (C = .013)|pass|more loops turn a pass into a fail|
|T15 a passing field among 5,000 unsolved loops|**fail** (D = 9.1%)|pass|the share punishes loops nobody needs|
