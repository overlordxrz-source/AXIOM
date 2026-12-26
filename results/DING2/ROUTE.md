# ROUTE1: networks with equal accuracy and the same building block, but another order of practice and another first join, learn new tasks at different speed (25 December 2026)
*Question A of Astra. [Registered before](../../research/preregistrations/ROUTE1.md) · [design, pilot, tuning](../../research/designs/ROUTE.md) · [score](route1/score.txt) · [side numbers](route1/extra.txt) · raw `route1/`. Run once. **[Reviewed](../../research/reviews/REVIEW_ROUTE1.md): the registered result stands (replayed, other thresholds, other questions); two conclusions did not and are struck through below.***

**In one sentence (reviewer):** in 8 of 8 pairs the twin that practised bc first learned d·(bc) faster (2.7 times); the reverse advantage for d·(ab) is not shown on its own (1.5 times, 6 of 8, p = .09).

**The pairs.** Eight pairs of networks compute a·b·c·d in the group A5 (60 elements, order matters). The two networks of a pair start from the same numbers with their codes in the same form (building block 3) and get the same amount of every kind of practice. Only the order differs *(the short examples are drawn afresh in each phase, so the two arms do not see one bank in reverse order; each of the 3,600 pairs comes about 1,420 times per phase, the counts differ by 1.5% of the rows; Astra, checked)*: arm *ab* practises the short questions ab first, arm *bc* the questions bc first. The last third is the same for both.
At the end all 16 networks are 1.000 right, .98 to 1.00 of the final form is block 3, and both answer all short questions. But in 8 of 8 pairs arm ab joins ab first and arm bc joins bc first.

**The registered result: rule A1 is met.** New tasks: dab = d·(ab) fits arm ab, dbc = d·(bc) fits arm bc. The number I adds up how much longer each arm needs for the other arm's task; differences in ease between tasks and between arms cancel *as far as they multiply the time*.
|tasks|I positive|p (exact, one-sided)|~~factor per arm~~ I split evenly over both arms (not the effect in each arm)|
|---|---|---|---|
|**d in front: dab, dbc (registered)**|**8 of 8**|**.0039**|**1.9**|
|d at the end: abd, bcd (exploratory, odds written before)|7 of 8|.0078|1.6|
|registered tasks, other questions (reviewer)|7 of 8|.0078|1.9|

~~So with form, start, amount of practice and accuracy held equal, what a network practised first, visible in its first join, changes how fast it learns something new.~~
**With the same start, amount of practice, accuracy and building block, the order of practice changes how fast a network learns these tasks.** *"Form held equal" said too much: the answer explains .32 of the final state's variance in arm bc and .57 in arm ab, and arm bc is easier to change in general (reviewer). The mirrored tasks use the same 16 networks, so they are no independent repetition; there the whole effect comes from bcd. Read at every update instead of every tenth, the mirrored p is .0117, not .0078; so forecast #225 ("at most .01") came true only because of the coarse reading.*
*Two notes on the rule and the run:* the registration allowed as few as 6 usable pairs, but then the smallest possible p is 1/64 and the rule could not have been met (Astra); all 8 were usable. The first half was once started and stopped by me within seconds, to free a computing slot; no network had been trained and nothing was seen.

**The effect is lopsided** (looked at after the result).
|median updates to .95 right|arm ab|arm bc|untrained start|
|---|---|---|---|
|dab|285|540|745|
|dbc|240|**85**|930|
|dac, fits neither|1,075|400|770|
|abd|50|40|–|
|bcd|55|**20**|–|

- Arm bc learns its own task 4 times faster than the other one. Arm ab shows no such difference with d in front (faster in 4 of 8), and a small one with d at the end (1.3 times). "Every route favours its own tasks" is therefore *not* shown for arm ab alone.
- ~~Arm bc is also better at most other new tasks. *A guess, not tested:* its route a·(bc) joins once on the left and once on the right, the route (ab)c·d only ever adds on the right.~~ Arm bc is also faster on dac (6 of 8), equal on abd and slower on dab. *Only 4 of its 8 networks build a·(bc) cleanly in step 2 (reviewer), so my guess has no ground.*
- ~~**Old routes persist.** On the task that does not fit, 15 of 16 networks reach .95 without forming the needed product after the first step. They solve the new task along the old route. In arm ab this costs no more time than an untrained start would take (a quarter of it), so an unfitting route is mostly still a head start.~~
  **Withdrawn.** 15 of 16 networks do reach .95 without the needed product after the first step, but that is no sign of an old route: 12 of 16 untrained starts do the same, and arm bc builds the product one step later (8 of 8). Arm ab needs only a quarter of an untrained start's time on dbc; arm bc on dab is slower than an untrained start in 4 of 8, arm ab on dac in 5 of 8.
- **Unseen combinations.** Training and test questions come from the same pool, so part of the test had been seen. For short runs most of the unseen part must still be right: with a share c of triples seen and r right, at least (r - c)/(1 - c). Above .62 in 27 of the 32 registered runs, .92 or more in all 32 mirrored ones, nothing shown in the 5 runs of 670 updates or more ([check](../../research/reviews/CHECK_ASTRA_25DEC.md)).
- With step .001 the interaction is the same (factor 2.2, 8 of 8).

**What it does not show.**
1. *That the join causes it.* The arms differ in what they practised first. The first join is the visible trace of that. Other traces of the same history could do the work. *The reviewer looked and could not decide; there are weak exploratory signs both ways.* For the route: networks that practised both pairs from the start and happened to join bc first are relatively faster on dbc than those that join ab first (3 against 8 networks, p = .024, only one of the three with a clean form). For the history: with the first join bc in both, the twin practised in order is faster on dbc in 6 of 7 (p = .023, carried by two slow networks).
2. *That any of this training is needed.* Both networks answer short questions already. Asked twice in a row, first ab and then d with the answer, they solve dab, dbc and dac at once with no training (1.000, [output](route/call.txt) for pilot seed 1; the reviewer found 1.000 on all 16 networks). A system that may call itself beats every route here. *The one who asks must know the rule; trying all 64 three-letter words found it from at most 3 examples in 200 draws, which makes this rival stronger (reviewer).*
3. Anything about other groups, other forms, large models, or a system that chooses its own route.

**Forecasts:** #220 A1 (.88) yes; #221 arm bc faster on its own task in at least 6 of 8 (.9) yes, exactly 6; #222 the same for arm ab (.35) no; #223 the unfitting task slower than from an untrained start in both arms (.4) no; #224, #225 mirrored tasks (.8, .45) yes, yes.

## Later looks at the same 16 networks (25 December, 07:24, after Astra's [second review](../../research/external/astra_2026-12-25_v2/Review.md))
*Exploratory, nothing new trained. The registered result does not change. Computed by Astra, by [me](../ASTRA_25DEC2/neutral.txt) and by a [fresh agent](../../research/reviews/CHECK_ASTRA_25DEC_V2.md).*

**The special gain of arm bc is not shown.** Arm bc is also ahead on dac, the task that contains neither practised pair:
|comparison, step .003, .95 right|factor|pairs|p (one-sided, not corrected for five looks)|
|---|---|---|---|
|bc first on dbc|2.73|8 of 8|.0039|
|ab first on dab|1.54|6 of 8, one tie|.094|
|**bc first on dac**|**2.41**|6 of 8|.020|
|bc first on dbc, measured against dac|1.14|5 of 8|.30|
|ab first on dab, measured against dac|3.69|8 of 8|.0039|

After correction for five looks the first and the last row stay; dac alone does not. A p of .30 is no proof that dbc and dac are equal (95% range of that factor: .65 to 1.95). One dac run of arm bc never finished and counts as 3,010; its true time is longer, so the lead of arm bc on dac is overstated.

**But dac is no stable zero point either.** It depends on where the clock is stopped. At half right instead of .95, the same runs give 2.34 for bc and 2.40 for ab, both measured against dac: no lopsidedness at all. The gap between dbc and dab stands at every mark and step size looked at.

**Three ideas, not separated:** the first join; "the new task holds the letter c"; other traces of the same history. Each new task leaves out one letter, so three free numbers fit three tasks whatever the cause (Astra). "Holds c" fits best at .95 right (error on a task left out .49, join 2.58), and worse than the join at half right (1.86 against 1.47). It was picked after seeing the data. **Verdict: open.**

**A slip in the program's text:** `score.txt` prints 1.9067 as "median of exp(I/2)". That number is exp(median(I)/2); the median of exp(I/2) is 1.9203. The rule asked for at least 1.25, so nothing changes. The file stays as it was printed.
**What could separate letters from joins** (needs the owner's yes, because it trains): new words from the *same* three letters in another order, 128 short transfers of the stored networks. It cannot separate the join from the rest of the history.

## Join or letters? LETTERS1 and SIDE1 (26 December 2026, 07:08; both registered before the run, not reviewed yet)
**[Reviewed](../../research/reviews/REVIEW_LETTERS_SIDE.md) (08:11): established with caveats. What stands: *the three letters in any order do not carry the advantage. Whether the ready product, the kept order or something else does, is open.*** All numbers were replayed, all 192 runs repeated. But:
- *"Join" is not to be used as a finding.* In made-up worlds where only the order of the letters counts and the product does nothing, my rule says "join" in 99.8%. It could not tell the two apart.
- *The gate F was known before the rule was frozen:* its 64 runs with seed 22 were on record since 25 December. I called them new. With really new examples (seed 31) the reviewer gets the same verdict (F 1.41, D 2.19).
- *SIDE1 is "not shown", not "firm", and was far too weak:* a factor of 1.6 would have been found in about 12%, not 90%. One of its 15 words, dbca, does contain bc; without it R = -.20, p .81. With a limit of 15,000 updates R is .14 (p .36) at .95 and .64 (p .03) at half right; the last hangs on one word and is exploratory.
- *That xdy "keeps most of the advantage" is unsafe, too:* its lead is of similar size, but comes mostly from the other arm, so it may be another effect. "Easier to change" is a guess; arm ab is faster on dab, abd and cdb.

*The first reading, kept as it was written:*
**[LETTERS1](../../research/preregistrations/LETTERS1.md): verdict "join", firm.** 192 short transfers of the same 16 networks ([output](letters1/read.txt)). The known effect comes back ~~with new examples~~ *(with examples already on record)* (F = 1.35, 7 of 8, p = .008). With the same three letters in an order where the product never occurs, the mean advantage is gone (N = -.60); the difference stands in 8 of 8 pairs at both marks (p = .004).
**The verdict says less than it sounds.** N is a mean of four numbers that are *not* near zero: +1.1, -2.6, +.4, -1.4 (in 8, 0, 5 and 1 of 8 pairs positive). So words without the product also differ strongly between the arms, for a reason the rule did not foresee. ~~What is safe: *"it just holds the letters" does not explain the advantage.*~~ That the ready product is the whole cause is **not** shown.
**Corrected 07:17, after advice; [numbers](side1/capped.txt), exploratory:** the verdict leans on the forms with the letters *reversed*. Without ydx (its word bda hit the limit in 7 of 8 runs of arm ab) N is .06 and D 1.30, 8 of 8, so the rule would still say join. But the form that changes least, xdy (a·d·b against b·d·c: same letters, *same order*, only d between them, product absent), keeps most of the advantage: 1.13 against 1.35, 8 of 8 pairs; its difference from the fitting words is not shown (.22, p = .28; at half right .59, p = .08). *What is safe: the letters alone, in any order, do not carry the advantage. Whether the ready product does is less clear than the verdict's word "join" suggests.*
**[SIDE1](../../research/preregistrations/SIDE1.md): my explanation for the rest ~~failed~~ is not supported; the limit of 3,000 updates weakened the test.** Afterwards the words beginning with b stood out (factor 4.3 between them and the others, 8 of 8). Guess: arm ab learned b only as the right partner, arm bc as the left one. On 15 *new* words of four letters ~~nothing of it is left~~ it does not show: R = -.21, p = .82; at half right +.09, p = .35 ([output](side1/read.txt)). Forecast .80, wrong. **The guess is not pursued.** *Limit:* 118 of the 240 runs did not finish within 3,000 updates (81 of them in arm ab), which blurs the .95 mark; ~~half right is less affected and says the same.~~ **Corrected 07:17:** half right is bent, too. There arm ab hit the limit in 17 of 32 runs on the words beginning with b (32 of 88 on the others), and two of the other words hit it in both arms; the first pushes R down, the second can push it either way. Only comparisons that both arms finished: R = -.19, p = .78, but that choice drops just the runs in which arm ab was slowest. The 90% power came from made-up worlds almost without such runs and does not apply. *So: no support, and no refutation.*
**What is seen instead, exploratory:** arm bc is faster on nearly every new word, about 2 times on average, whatever it begins with. Its networks are simply easier to change (the reviewer of ROUTE1 had said so for five tasks). Why is open. *No third guess from these 16 networks: they have been looked at too often. A next step would need newly trained pairs.*
