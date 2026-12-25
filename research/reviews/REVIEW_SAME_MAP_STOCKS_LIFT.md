# Review: price maps with numbers (SAME_MAP), stock of equation methods (STOCKS, gate K3), loops (LIFT, gate L1)
*Independent reviewer, 25 December 2026. Programs and outputs: [results/SAME_MAP_review/](../../results/SAME_MAP_review/). Labels: proved, recomputed (their figure), measured (mine), read, assumed.*

**In short.** Both gates failed by their rules, and both stops stand. Three conclusions drawn from the counts do not stand: "three winners are enough", "small languages hold few kinds", and "seven methods fall away because others cover them".

## (1) SAME_MAP
|claim|verdict|what decides it|
|---|---|---|
|Same laws, same goal: same map|**PARTIAL**|Right, but premises are missing. (a) Methods never look at an item to decide what to do. (b) A combination costs the same for *every* item, in all three resources. Joining lists breaks (b): one by one costs about n²/2 copies, in balanced order n log n, while numbers of fixed size cost n-1 steps either way. (c) With several operations their price ratios must match. (d) It covers only methods that use nothing but the shared laws, not each problem's full map|
|Cheap translation: same map up to its cost|**FAIL** for the map, pass for the bill|Proved: cheapest *bills* differ by at most the translation. The winner is safe only where it leads by more than both translations. Example: A has (10,20,15) and (20,10,15); B has both plus (14.9,14.9,14.9); translation costs 1 of each. A has two winners, B three. Also needed: one call, unchanged size|
|k winners leave 3(k-2) numbers|**PARTIAL**|Right for the cost table. The map shows 3(k-2)+1-c numbers, c = separate pieces of the net of borders (derived; 400 of 400 random tables agree). If two of three regions do not touch, it shows 2, not 3. That is 37% to 50% of three-winner tables in the author's models|
|Chance figures|**PASS** for tables|Mine, exact winners, 100,000 pairs: .11%, 1.06%, .41% within .05; .7% to 3.6% within .1; powers .09% to .10%. Four winners: up to .24% and 1.3%, slightly above the text|
|"Three winners are enough, if costs are exact"|**FAIL** as worded|Chance that the *maps* agree: .9%, 4.7%, 1.4% in the author's models. Control: of pairs with truly the same map but a different hidden number, his comparison finds only 6% to 11%. My model, costs growing with different powers of the size (n = 10,000): tables 8%, maps 15%; even if all regions meet, 16%. Reason: middle methods slide to 0 or 1, so "within .05" says little. Exactness does not help|
|"Measured running times will not do"|**FAIL** as worded|The 8% is one cost model, 30% noise, tolerance .1 (at .05: 2%). With 1% noise 95% to 99% are recognised within .05, with 2% 80% to 97%, with 5% 40% to 78%|
|Odds of 3%, "hardly more than chance"|**FAIL**|Not argued. It is 3 to 30 times the quoted .1% to 1%. The reason given speaks for chance level|
|Two winners: nothing left|**PASS**|Proved, if resources may be renamed; with fixed names there are classes|

Rule and forecasts of (1) entered git together with the result (981a49c), so "both forecasts missed" cannot be checked. The file does call itself exploratory.

## (2) STOCKS, gate K3
|claim|verdict|what decides it|
|---|---|---|
|Rule before count|**PASS**|Commit 04:56:24, first output 04:57:39, program unchanged|
|N = 17|**PASS**|All 315 rows recomputed, 315 equal. Another algorithm: 17, with 16 largest sets|
|Merging and leaving out as the rule says|**PASS**|It does not matter either: with `lie_group`, with power series, with the homogeneous variants apart, or without the authors' "expected to fail" marks N stays 17|
|"Seven fall away because every example they fit is also covered"|**FAIL**|`factorable` is alone on 19 examples. It drops out because it fits 218 and robs others of their own example. 13 methods are in every largest set, 8 in half of them, 3 in none|
|Sensitive to one or two examples?|**the stop no, the number yes**|Proved: one example moves N by at most 1, so two cannot reach 20. Losing row 23 gives 16. Two ordinary equations, y' = (x+2y+3)/(2x+y+1) and a y' + b y² + c y/x + d/x² = 0, give **19**. All 24 of mine: still 19|
|"The most any field has given us"|**FAIL**|LIFT gave 19 the same morning, 26 on its full list|
|Second stock not counted|**PARTIAL**|No breach: the rule said "may". No escape towards a pass either: it shuts out a likely pass. But the reason came after the result and without a count. Read: 42 of 54 rules are table entries, but only 13 name a special function. The same reason would strike Airy, Bessel and hypergeometric here (N = 14). In its favour: only 12 rules are not table entries, so 20 *ways* are out of reach|

## (3) LIFT, gate L1, and WIPE 7
|claim|verdict|what decides it|
|---|---|---|
|Rule before count|**PASS**|Commit and first output both 04:34:41, no output older. The program was built 19 seconds earlier; a trial run cannot be excluded|
|13, 1, 19 and .094, .063, .059|**PASS** for the sample|Replay identical|
|Greedy is a lower bound; could a better packing reach 20?|**PASS; no**|Proved: each foreign loop needs its own companion from any set that serves all. The outputs print such sets of size 13, 1, 19. So the counts are exact maxima *for these 2,000 loops*|
|The same for all loops|**not in the text**|Measured, his program and my own: **15, 1, 26**; luck .093, .063, .061. The gate still fails: one family of three, luck too high|
|Applied as written|**PARTIAL**|Loops that no single companion solves were left out without a word: 1,379 and 1,197 of 2,000. Sensible, but it also decides the luck figure: over all loops that need something it is .029, .063, .024. The count still fails then|
|Program|**PASS**, small bug|Products overflow 32 bits: 16 and 2 false loops on the full lists, no effect on counts|
|WIPE 7: "a language small enough to be searched completely holds few really different methods (five of five)"|**FAIL**|`pick`, fully listed: 26. The program's fourth family (all six words, never reported): **at least 32** among 8,000 of 23,949 loops, luck .037. The laws are no small language, and the sixth row (SymPy, 17) is no language of ours and failed too. So "the reason is always the same" and "needs a language too large to list" do not follow|

The fourth family is no pass: the rule names three others, and choosing it now would be choosing after the result.

## Sentences to change (mark beside the old text)
|where|now|replace by|
|---|---|---|
|SAME_MAP 1, row 1|"proved …, if one combination costs the same in both fields"|"proved, if methods never look at the items, every combination costs the same whatever the items (in all three resources), and only the shared laws are used. Joined lists or growing numbers break this"|
|SAME_MAP 1, row 2|"Yes, up to the cost of translating"|"The cheapest bills agree up to the cost of translating; the map agrees only where the winner leads by more than both translations"|
|SAME_MAP 2|"What remains with k winners is 3(k-2) numbers"|"The cost table keeps 3(k-2) numbers. The map shows fewer if its borders fall into separate pieces: with three winners 2 instead of 3 in about 4 of 10 cases"|
|SAME_MAP 2, BORDERS 2 (last sentence), HANDOFF 13, ASTRA_START_HERE 28|"three winning methods are enough, if costs are exact counts" and its copies|"Three winners are not enough in general. Unrelated maps agree within .05 in .9% to 4.7% of pairs in three cost models, in 15% if costs grow with different powers of the size. The chance must be computed for the cost model of the two problems, and on a scale that keeps small costs apart"|
|SAME_MAP 2|"so measured running times will not do"|"so costs must be known to about 1% to 2%"|
|SAME_MAP 3|"3%. That is hardly more than chance"|"3%, a guess. Chance is .1% to 1% for the tables above and unknown for two problems from one language"|
|STOCKS, result|"Seven more fall away because every example they fit is also covered by others"|"Seven more do not fit into one set: three never do, the others exclude each other. `factorable` alone fits 19 examples, but takes other methods' own examples away"|
|STOCKS|"is the most any field has given us"|delete|
|STOCKS|"Most integration rules … name a new function"|"42 of 54 integration rules are table entries, 13 of them name a special function; 12 are not table entries. Decided after the first count, without counting. By the same reason Airy, Bessel and hypergeometric would fall here too (N = 14)"|
|STOCKS|"shrinks to 17 methods once every method must have a problem of its own"|"shrinks to 17 on these 315 examples; two more ordinary equations give 19 (review)"|
|LIFT 3; WIPE 7 table; HANDOFF 10; ASTRA_START_HERE 22|"13, 1, 19"; "none reaches 20"; "all below 20"|"13, 1, 19 in a sample of 2,000; 15, 1, 26 on the full lists. One family passes 20, the gate asked for two and for luck under .05"|
|LIFT 3|"Small languages seem to hold few kinds."|"Withdrawn: see WIPE 7"|
|WIPE 7|"the reason is always the same: … (five of five fields …)" and "A field with many kinds needs a language too large to list"|"No field passed its gate. The reasons differ: the gate was out of reach, the sample or the examples were few, or luck was too high. That small languages hold few kinds is refuted by our own count: loops over all six words hold at least 32 (review)"|

## Not checked
How GATES1 and the small machines were counted. Whether SymPy *solves* what it says it fits. Larger loops, longer lists, companions of three words, loops that need two companions. Whether the prediction ledger holds the forecasts of (1). My cost models are assumed, not taken from real problems. "Agreement of maps" is my definition: the hidden factor is free, all places within .05.
**Slips of mine:** two runs of 54 and 15 seconds and the first replays (14 seconds) went past `heavy.sh`. Several searches of single named files lacked the exclusion words; no forbidden file was opened.
