# Review of DEPTH1 and of the depth reading, parts 1 to 3 (24 December 2026)
*Independent reviewer, no share in the work. Tried to break it. "Bill" = multiplications per question.*

## Result
**The registered result stands; "about ten times" and two other sentences do not stand as written.**
All numbers of part 2 are right and the four rules are met. Depth stays cheaper than width after I gave the wide rival its
better form (symbols read once), but the gap is smaller and less certain than the reading says. One wide loop **can** solve
4 symbols at exactly W1's bill, where the reading's W1 has a median of .34; it does so only with some seeds.

## 1. Ceilings (recomputed, other method: own group tables, multisets with their weights) - confirmed
|symbols|A5|A4 x Z5|
|---|---|---|
|2|1,950 of 3,600 = .5417|2,400 of 3,600 = .6667|
|3|59,170 of 216,000 = .2739|108,000 of 216,000 = .5000|
|4|2,121,835 of 12,960,000 = .1637|5,272,500 of 12,960,000 = .4068|
- A5, 4 symbols: 15.07 different products on average (reading: about 15).
- Shuffling: a perfect solver keeps its answer in .062 (A5) and .308 (A4 x Z5) of cases by exact count; solved networks show .066 and .313. The one-loop median .127 ("87% change") is right.
- The best evidence that one loop uses order on 4 symbols is missing from the reading: all ten W1 networks (.181 to .417) lie **above** the ceiling.
- Slip: the "separate check" line in `order_ceiling_a4z5.txt` is the A5 check again (the program always loads A5). My count fills that gap.

## 2. Registration and numbers - confirmed
- Registered 20:15:44; first output file created 20:15:47; raw output committed before scoring and unchanged since. Six forecasts are in the ledger at 20:15 (147 to 152), all scored as hits.
- Development files use seeds 1 to 3 only. I found no earlier depth line with seeds 101 to 110; unlogged runs cannot be excluded.
- Own reader: 100 lines, 10 arms, all medians, counts and bills agree. D1 9 of 10 (p .0107), D2, D3, D4 10 of 10 (p .001), loops above ordinary depth 1 of 5.
- Replayed O3 and Z1, seed 101: both lines identical to the character. The later change to `depth.py` (size of the inner state) does not touch the registered arms.
- *"4,000 new questions" means freshly drawn, not unseen.* At 15,000 updates .327 of 4-symbol test questions had occurred in training (measured; about .69 for L1, calculated). It made no difference in the three A4 x Z5 networks I split (.621 against .634, .810 against .805, .986 against .984); not checked for A5.

## 3. Program and fairness
- Places are visible in every registered arm: own table per place (R, F, O, W, L, Z) or a learned mark (P). Only the control `sum` is blind.
- The bills are right by hand, also for `once`: 3 x 2 x 64 x 256 + 64 x 256 (reading) + 64 x 60 (answer) = 118,528. Small overcharge: arms that read again are billed for a zero state in the first loop (49,152 of W1's 298,752).
- Settings tried: W1 **7** (all at 15,000 updates, but only at width 768); F3, O3, P1, P3 4 each at 8,000; R1, R3 4 each at 6,000. Tuning did not disadvantage W1. **Its form did:** it pays 384 per unit of width, a read-once wide loop 128. The best deep arm got the cheap form, the wide arm did not.
- R3 was never tried at step .001, the step that F3 was given. So R3 against F3 is not a fair test of loops against ordinary depth, and the read-once twin with different layers (`onceff`) was left out of the registered run.

## 4. Is depth cheaper than width? Yes, but the factor is open (measured, my seeds 301, 302, 303)
Same training program, 15,000 updates, step .003 unless named, share right on 20,000 drawn questions with 4 symbols.
|network|bill|301|302|303|solved|
|---|---|---|---|---|---|
|3 steps, width 128, read once|69,376|.993|.952|.385|2 of 3|
|2 steps, width 256, read once|85,760|.979|1.000|.079|2 of 3|
|3 steps, width 256, read once (O3)|118,528|1.000|1.000|.936|2 of 3|
|**one** step, width 768, read once|118,528|.330|-|-|0 of 1|
|one step, width 1536, read once|216,832|.684|-|-|0 of 1|
|**one step, width 2176, read once**|**298,752**|**.974**|.792|.198|**1 of 3**|
|the same, step .002|298,752|.246|.950|.238|1 of 3, on the line|
|one step, width 3072, read once|413,440|.603|.620|.614|0 of 3|
|one step, inner state 128, width 1008|298,496|.372|.438|.461|0 of 3|
|one step, state 128, width 2176|597,504|.918|-|-|0 of 1|
|one step, state 128, width 3072|826,880|.984|.604|.257|1 of 3|
|for comparison: three loops reading again (R3)|298,752|.775|-|-|0 of 1|

Also tried on seed 301 (one step, state 64): width 2176 at steps .001 and .006 (.113, .546), 1536 at .006 (.578), 768 at .006 (.232).
- *Smallest bill at which one pass solved 4 symbols:* 298,752, with luck of the seed (1 of 3 at the registered step). That is 2.5 times O3 and 4.3 times the smallest deep network that solved. It is an upper limit: smaller widths had one seed each.
- *Dependable solving by one pass was not found at any bill I tried.* Accuracy does not even rise steadily with width, so training, not size, decides much of it. The step was hardly tuned for the wide networks.
- "Ten times" is 1,183,488 / 118,528: the costly wide form against the cheap deep form, one seed, one setting, two widths. Fair wording: "one pass needed about 2.5 to 10 times the calculation, and was much less dependable".
- At equal bill (118,528) the deep network won on the one seed compared (1.000 against .330).
- **D1 is a win over the costly wide form only.** R3 against the read-once wide network at the same bill is open: on the one shared seed R3 *lost* (.775 against .974). The safe claim rests on O3, which was better on all three seeds (1.000, 1.000, .936 against .974, .792, .198) at 40% of that bill.
- D1 to D4 survive as registered. "Not necessary" is supported. "Not a lack of training" is shown for width 256 only; W1 was still rising in all ten seeds.

## 5. A4 x Z5: what .86 means
- *Exact:* the part where order does not matter has 15 classes of 4 elements. Knowing only that part gives **1/4 = .25**; the best order-blind solver gets .4068. A5 has no such part (floor 1/60).
- *Measured (seeds 101, 104, 107 retrained):* the class is right in 1.000 of all answers; practically every error is inside the right class. Wrong answers match another order in .91, .92, .89, as random picks inside the class would (.92, .91, .89).
- So .86 is a solved easy part plus about (.86 - .25) / .75 = **.81** of the hard part. That is well above order-blind, so one loop does much of the ordered part here. But .86 against .08 is not like for like, and it does not show that "solvable" is the reason: A4 x Z5 also has smaller building blocks.

## 6. Smallest depth by length, and 64 symbols - overstated
- One network per cell cannot carry a table. "4 symbols: 2" failed on one of my three seeds (.079).
- "Trained up to that length" is wrong for 3 symbols: those networks were trained to 4, 5 or 6.
- Left out: with state 128, **2** steps reached .938 on 5 symbols and were still rising. The "3" hangs on the .95 line. On 6 symbols the larger state did worse (.349 against .784 with 4 steps), a sign of training trouble, not of a depth limit.
- The missed forecast (ledger 158: three steps solve 6 symbols; .21 and .05) should be named.
- 64 symbols: the raw lines are right (.98 to 1.00, three seeds per arm). Not said: with 4,000 updates the pairwise arm had only .19 to .32 at 64 and needed 12,000. The *order of joining and the repetition* were supplied; the network learned a pair product precise enough to repeat 63 times. "Comes from the arrangement" is an interpretation: no arm without the arrangement was tested at 64.

## Corrections needed
1. Replace "about ten times the calculation" (short answer and part 2) by the range above, and say W1 used the costly form.
2. "Loops as such add nothing over ordinary depth" -> "no advantage of loops was seen; steps were tuned unequally, 5 of 10 pairs tied".
3. Limit "not a lack of training" to width 256.
4. State the A4 x Z5 floor (.25; order-blind .4068) beside .86, and drop any reading of it as an effect of solvability.
5. Part 3: call the table single runs, correct "trained up to that length", add the .938 and the missed forecast.
6. "New questions" -> "freshly drawn; about a third had occurred in training". Correct the A5 check line in the A4 x Z5 file by a note.

## Not checked, and limits
Part 4 of the reading; the literature; `wide.txt` and `scale*.txt` were read, not replayed; the other 98 registered lines were not replayed. My runs use the authors' training program, so a fault in it would be shared; ceilings and reader are independent. Three seeds cannot give a solving rate. While looking for my own job output, a careless wildcard printed parts of other sessions' job outputs; nothing from them was used.
