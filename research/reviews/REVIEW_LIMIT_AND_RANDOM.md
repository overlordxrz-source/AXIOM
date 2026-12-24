# Review: hidden assumption in the ceiling, orders against representations, random descriptions
*Fresh reviewer, 24 December 2026. Old = commit 065033f, new = d3081a5. Own Python and seeds, the project's unchanged checkers; exploratory. Intervals 95%, branches resampled. A second model advised on tests.*

**In short.** The counts and the main proofs hold. The most serious error is the control behind "two failures combined are no better than a blind partner": its descriptions were more than twice as large as those it controls. At equal size the tested pair is undecided on the hard machines, and clearly better than blind on machines not selected against it.

|question|old|new|
|---|---|---|
|1 section 2, simulation|section 2 UPHELD; "saved 2,128 bits" TOO STRONG|UPHELD|
|2 section 2b|proof UPHELD; "constant factor" WRONG; slides from first find to catching up|slide repaired; "constant factor" still WRONG; box omits 1/q|
|3 section 5b|proof UPHELD for one problem; three ways overlap and are incomplete|"only two ways" TOO STRONG|
|4 random descriptions|numbers, stop UPHELD; "nothing can be learned" TOO STRONG|same|
|5 two failures combined|**control WRONG**, conclusion TOO STRONG|same|
|6 outline|TOO STRONG: too small, two arms or rules missing|same|
|8 LIMIT_START_HERE|–|S1 to S5 UPHELD; S6 TOO STRONG; **S7 WRONG as worded**; S8 slightly TOO STRONG; two table rows WRONG|
|9 observed.py|–|S3 UPHELD; explanation of the control WRONG|
|10 roomier.py|–|UPHELD|

## 1. The ceiling and the simulation
- Section 2 is right. The limit covers solutions the newcomer is shown.
- My code agrees: 7.6 / 136 / 355 / 396 / 400 solved.
- **Fair to the newcomer.** With a fixed budget per problem, putting it all on one way is best here (a find within 400 problems at 72 tries: 37%, spread evenly 36%).
- **A lower limit is easy here** (the new text says none is shown). With N ways of V candidates, any planned try is right with prior probability 1/(N·V). So *every* newcomer needs at least about N/(2q) problems, averaged over the ways: 450 at 72 tries. The simple one needs 860.

## 2. Section 2b
- **"Rounds with growing limits cost a constant factor" is false for q below ½.** With one round per limit, each round is about twice as long as the last; the mean is infinite. Simulated at q = .1: 10^17 over 1,000 lives, 10^26 over 100,000. *Repair:* draw way M′ with probability 2^(−ℓ(M′)) on each problem. Mean at most 2^ℓ/q, no limit needed (simulated: 640 = 2^6/.1). S4's "must know a bound" goes too.
- **The new box, "at most about 2^ℓ problems", omits 1/q.** In its own 72-try example the mean is 860, not 90.
- First find is not the way: with 1,024 ways, M solving half and the others 5%, first find after 20 problems, way known after about 11,800; 2^ℓ/q is 2,048.

## 3. Order or representation
- The proof holds for one problem at a time; returning to A after solving B is no fixed order for A.
- Striking "one operation settles many candidates" is right, but two ways are not all. **Third: the new description contains candidates the old language cannot write;** no reordering reaches them. This needs a restricted language, as every real learner has. The note half says so, S6 does not.
- "Computing is free" also needs a checker the solver cannot run itself. In Lean and on the machines it can, so they fall under "computing is charged".

## 4. Random descriptions
- All 254 machines, own seeds: 175 against 173 (1.01 [.94, 1.08]). Equal mean cost is fair: checker seconds per move are similar. Random also keeps up on machines needing 4 to 7 classes. The stop rule was applied as registered.
- **129 machines:** numbers right, costs unequal. At equal mean cost random proves 80 to the rule's 84 (.95 [.84, 1.06]), 83 to blocks' 101 (.82 [.69, .96]).
- **"Where solutions are plentiful nothing about discovery can be learned" goes too far.** Descriptions that worked on half of the branches, tested on the other half (428 cases, three splits, 10,000 moves):

|draws|proved|minus fresh, per 100|
|---|---|---|
|fresh random|158||
|stored successes|217|+13.8 [8.7, 18.7]|
|**new ones: a success with 10% redrawn**|199|+9.6 [5.5, 13.8]|
|successes with arrows shuffled|159|+.2 [−4.9, 4.6]|

  The typical cost halves (24,900 to 12,200 moves), but the mean, capped at 200,000, falls only 7%. At 100,000 moves the lead is gone, learning (6 to 7 million moves per split) was not earned back, and this is capability 1 or 2. **The decision to stop stands.**
- *Use:* "Luck matches the supplied rule, so we stop. Experience lowers typical cost here; capability 3 is untested."
- The five that stop are among the 254. The other 337 *do* never stop, given the proven maximum of 47,176,870 steps.

## 5. Two failures combined
- **The control was not of equal size.** The blind *partner* had 8 classes like "last 3 cells", but the *products* have 45 classes against 18 (median).
- **The machines were chosen against one parent:** everything "last k cells" proves had been removed. Section 1 withdraws a claim for this; section 2 does not.

|both parts fail on|product|exits × blind, at least as large (mean of 10)|difference per 100|
|---|---|---|---|
|hard, 228: exits × last 3|25|19.4|+2.5 [−1.4, 6.2]|
|the same: exits × last 4|40|25.4|+6.4 [.8, 11.9]|
|**not selected, 5 to 7 classes, 346: × last 3**|**199**|**102**|**+28.0 [17.2, 36.4]**|
|the same kind, 199: × last 4|135|74|+30.6 [18.1, 42.0]|
|stopping, 172: both|0|0||

- The 40 stand in `synth.txt`; the reading leaves them out. (Last 4 was looked at afterwards.)
- **Not a proof of form 2 either.** A larger single source can do as much: "last 5" alone proves 205 of the 346, exits at three places 169 of the 199. Of nine pairs tried, four beat matched blind partners (two narrowly); in five blind was clearly better.
- Upheld: the 52% belong to exits at three places; without cells it is still 107 of 228.
- *Use:* "At equal size, exits with last cells beat blind partners on unselected machines; on hard ones the lead is small or undecided."
- *Fairer still:* pairs fixed beforehand; more of either source as second rival.

## 6. The outline
- **Size.** Strict is the main measure; its lead was .58, half is .29. The plan's .45 is half of the *other* measure. For .29: about 41,000 problems; 17,000 give 55% power.
- If error shrinks with files, 17,000 problems need about 870, not "at least 300"; with 300, power for .45 is 50%.
- **Stop rule 2** fires in only 58% of runs if memory adds exactly nothing (26% with 300 files). Rule 3 has no error estimate.
- **Missing arm:** form 2 must beat "either source's own further facts", but there is no memory-long arm.
- **D** makes sense, but is chosen by solo strength only. The rule lacks overlap and a way out if no candidate matches (none of LIVE2's did). The candidates' tries are not counted.
- No decision hangs on the shuffled memory; memory's cost is both "charged" and "shown separately".
- Mixed tries need equal numbers of *distinct* facts, or the error of item 5 returns.

## 8. LIMIT_START_HERE
- **S1, S2, S5:** right. **S4:** right; the bound on length is unnecessary (item 2).
- **S3:** right, for any kind of reply. M is judged on the *newcomer's* path, not its own; that is why problems solved are not limited.
- **S6:** add "one problem at a time" and the language (item 3).
- **S7 is false as worded.** The source defines J as the store that ends the search *under shares depending on φ*, not the one that "finishes first". Counterexample: tries (10, ∞) or (10.1, 10) under one signal, (∞, 10) or (10, 10.1) under the other, all equally likely. The signal says nothing about which store is faster, yet saves .81 doublings.
- **S8:** add "answers without parts"; a random rule can be right with probability up to 1/u, u being the unproposed answers.
- **Section 4:** "right or wrong is the only reply" is needed for S1 and S6, not S2 to S4.
- **Section 5:** the row on two failing descriptions must change (item 5). Other rows match.

## 9. observed.py
Tests an identity, as it says. **The control's explanation is wrong.** Misses alone break the limit; 400 problems were too few. With more, all 100 lives exceed it at 72 tries (median problem 3,803) and 360 (586), the right way never tried; at 720 at problem 89, also before any find.

## 10. roomier.py
Replays: 208 against 187, .90 [.83, .97]; own seeds .88; 250 classes .91. Fairly described. Add: on the 129 it is .85 [.74, .95], so there the 80% rule is not safely met.

## 7. Not noticed; cheapest refuters
Equal product size (item 5) and redrawn successes (item 4), seconds each. Next: redrawing against the best fixed generator, learning charged.

## Not checked
LIVE2's raw data; `run_checks.py`; literature; `blocks.cpp`; proofs behind S7, S8 only read.
