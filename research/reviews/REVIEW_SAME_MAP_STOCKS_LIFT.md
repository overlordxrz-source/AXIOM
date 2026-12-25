# Review: price maps with numbers (SAME_MAP), stock of equation methods (STOCKS, gate K3), loops (LIFT, gate L1)
*Independent reviewer, 25 December 2026. Programs and outputs: [results/SAME_MAP_review/](../../results/SAME_MAP_review/). Labels: proved, recomputed (their figure), measured (mine), read, assumed.*

**In short.** Both stops stand. LIFT's stop rests on an exclusion that is in the program but not in the text of the rule. "Three winners are enough" and "small languages hold few kinds" do not stand.

|claim|verdict|what decides it|
|---|---|---|
|**(1) SAME_MAP.** Same laws, same goal: same map|**PARTIAL**|Holds with premises that are missing: methods never look at an item; every combination costs the same *whatever the items*, in all three resources; only the shared laws are used. Joining lists breaks the second: one by one costs about n²/2 copies, balanced n log n; fixed-size numbers cost n-1 steps either way|
|Cheap translation: same map up to its cost|**FAIL** (map), PASS (bill)|Proved: the cheapest *bills* differ by at most the translation. The winner is safe only where it leads by more than both translations. Example: A has (10,20,15), (20,10,15); B also has (14.9,14.9,14.9); translating costs 1 of each. A has two winners, B three|
|k winners leave 3(k-2) numbers|**PARTIAL**|Right for the cost table. The map shows 3(k-2)+1-c, c = separate pieces of the net of borders (400 of 400 random tables). If two of three regions do not touch: 2, not 3. That is 37% to 50% of three-winner tables|
|Chance figures|**PASS** for tables|Mine, 100,000 pairs: .11%, 1.06%, .41% within .05; powers .1%|
|"Three winners are enough, if costs are exact"|**FAIL** as worded|With the hidden number left free, unrelated pairs pass "within .05" in .9%, 4.7%, 1.4% (resources renamed) or .2%, 1.3%, .3% (names fixed). My model, costs growing with different powers of the size (n = 10,000): 15%, or 7%. There the rule is too coarse: middle methods slide to 0 or 1, and tables that "agree" give the same winner on only 86% of the price triangle (median)|
|"Measured running times will not do"|**FAIL** as worded|The 8% is one cost model, 30% noise, tolerance .1. Within .05, 1% noise leaves 95% to 99% recognised, 2% leaves 80% to 97%, 5% leaves 40% to 78%|
|Odds of 3%|**PARTIAL**|Not argued. Above the quoted chance (.1% to 1%), about equal to the corrected one|
|**(2) STOCKS.** Rule before count; N = 17|**PASS**|Commit 04:56:24, output 04:57:39. All 315 rows recomputed, 315 equal; another algorithm gives 17|
|Merging and leaving out by the rule|**PASS**|N stays 17 with `lie_group`, with power series, or with the homogeneous variants apart|
|"Seven fall away because every example they fit is also covered"|**FAIL**|`factorable` is alone on 19 examples; it drops out because it robs others of theirs. Three methods are in no largest set, eight in half of them|
|Does N hang on one or two examples?|**stop no, number yes**|Proved: one example moves N by at most 1. Losing row 23 gives 16. Adding y' = (x+2y+3)/(2x+y+1) and a y' + b y² + c y/x + d/x² = 0 gives 19. All 24 equations I tried: 19|
|Second stock not counted|**PARTIAL**|No breach (the rule said "may") and no escape towards a pass. But the reason came after the result, uncounted. In `manualintegrate` (my reading of "the integration rules") 42 of 54 rules are table entries, only 13 name a special function. The same reason would strike Airy, Bessel, hypergeometric here (N = 14). For it: only 12 rules are not table entries|
|**(3) LIFT.** Rule before count|**PASS**|Commit and first output both 04:34:41; the program was built 19 s earlier, so a trial run cannot be excluded|
|13, 1, 19; could a better packing reach 20?|**PASS; no**|Replay identical. Proved: each foreign loop needs its own companion from any set that serves all, and the outputs print such sets of 13, 1, 19. Exact *for these 2,000 loops*|
|All loops instead of 2,000|not in the text|His program and mine: **15, 1, 26**; luck .093, .063, .061. Still a fail|
|Applied as written|**PARTIAL**|Loops that no listed companion solves (1,379 and 1,197 of 2,000) were left out silently. Read literally they are foreign to all, and luck becomes .028, .063, .023: two families would pass. The exclusion was committed before the count and fits the purpose, so the fail stands|
|**WIPE 7:** small languages hold few kinds, "five of five"|**FAIL**|`pick`, fully listed: 26. The program's fourth family (all six words, not reported): at least 31 among 8,000 of 23,935 loops, luck .039. The laws and SymPy are not small languages, yet fell short too|

The fourth family is no pass: the rule names three others.

## Sentences to change (mark beside the old text)
|where|now|replace by|
|---|---|---|
|SAME_MAP 1, row 1|"if one combination costs the same in both fields"|"if methods never look at the items, every combination costs the same whatever the items, in all three resources, and only the shared laws are used"|
|SAME_MAP 1, row 2|"Yes, up to the cost of translating"|"The cheapest bills agree up to that cost; the map only where the winner leads by more than both translations"|
|SAME_MAP 2|"What remains with k winners is 3(k-2) numbers"|add: "in the cost table; the map shows fewer if its borders fall into separate pieces"|
|SAME_MAP 2; copies in BORDERS 2, HANDOFF 13, ASTRA_START_HERE 28|"three winning methods are enough, if costs are exact counts"|"Three winners are not shown to be enough. With the rule 'within .05' unrelated pairs pass in .9% to 4.7% (three cost models, resources renamed; .2% to 1.3% with names fixed), and in up to 15% when costs grow with different powers of the size. First fix the measure of agreement, then compute the chance for the cost model at hand"|
|SAME_MAP 2|"so measured running times will not do"|"so costs must be known to about 1% to 2%"|
|SAME_MAP 3|"That is hardly more than chance"|"A guess, not derived"|
|STOCKS|"Seven more fall away because …"|"Seven more do not fit into one set: three never do, the others exclude each other"|
|STOCKS|"and is the most any field has given us"|delete (LIFT gave 19, and 26 on its full list)|
|STOCKS|"Most integration rules … name a new function"|"Most integration rules are table entries (42 of 54; 13 name a special function). Decided after the first count"|
|STOCKS|"shrinks to 17 methods"|"shrinks to 17 on these 315 examples; two more equations give 19"|
|LIFT 3|"so a larger sample would not have saved it"|add: "Full lists: 15, 1, 26. Loops that no single companion solves were left out by the program; the rule's text did not say so"|
|WIPE 7 table, HANDOFF 10, ASTRA_START_HERE 22|"13, 1, 19"; "none reaches 20"; "all below 20"|"15, 1, 26 on the full lists (sample: 13, 1, 19); the gate asked for 20 in two families and luck under .05"|
|WIPE 7; LIFT 3, last point|"the reason is always the same: …"; "needs a language too large to list"; "Small languages seem to hold few kinds"|"No field passed its gate, for different reasons. That small languages hold few kinds is refuted by our own count: 26 in one fully listed family, at least 31 in another"|

## Not checked
GATES1 and the small machines. Whether SymPy *solves* what it says it fits. Loops that need two companions; longer companions or lists. The forecasts of (1): they entered git with the result (981a49c). My cost models and my definition of agreement are assumed.
*Small bug:* products in `lift.h` overflow 32 bits (16 and 2 false loops on the full lists of 0/1 and `pick`); repaired, the counts stay 1 and 26.
*Slips of mine:* a few runs of 14 to 60 seconds went past `heavy.sh`; some searches of single named files lacked the exclusion words. No forbidden file was opened.

**Changed since the unfinished draft that was committed at 05:54 (bb859bf) and already copied into other files:** (a) "at least 32" and "23,949" are now 31 and 23,935 (overflow repaired, new sample). (b) "Three winners are not enough in general" said too much: now "not shown to be enough". The 15% is how often unrelated pairs pass the rule "within .05", not how often the maps look alike. (c) New: LIFT's fail rests on the silent exclusion of loops no companion solves. (d) Odds of 3%: PARTIAL, not FAIL.
