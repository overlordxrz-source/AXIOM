# What is a relation worth if you may stop trying at any time? (31 December 2026)
**Status: derived by Claude on the second computer; forecasts committed before each of two exact checks. Both checks had misses, listed below. REVIEWED by one fresh agent ([review](../../reviews/REVIEW_STOPWORTH.md)) and corrected the same day: the limit rule stands with conditions; my first headline and my main conclusion about VC were false and are struck through.**

**In one line:** if you may stop trying at any time, a relation is worth, in the limit, the evidence its answer gives against a tie, divided by the evidence one try gives, averaged over all questions. When that average is finite, it is a fixed number of tries. A fixed *share* of the bill is saved by a relation that still names the winner in close calls, **or that tells how close the close calls are.**

~~A fixed *share* of the work is saved only by a relation that still names the winner in close calls.~~ *Refuted:* told |d| exactly and nothing about who leads, a solver saves 13.9 / 17.1 / 19.4% of the bill at 10⁻³ / 10⁻⁵ / 10⁻⁷ (reviewer; repeated here with a closed formula, [log](../../../results/STOPWORTH/size_exact.log)). The figures 2.7 and 7.7 tries for this case already stood in the earlier note, and I passed over them.
Nearest tried: [WORTH_AT_THE_TIE](WORTH_AT_THE_TIE.md) point 5, different now: that note has the classification for one preset number of tries and says "the full classification for free stopping is open"; this one derives it. Known to me, not looked up: Wald's sequential test, Chernoff's and Schwarz's asymptotic shapes of sequential tests. No claim of novelty.

**Setting.** As there, but every question is tried until its solver chooses to stop. Two ways, difference d with density f, f(0) > 0. A try costs c. The worse way costs |d|. A relation answers r with chances p(r|d). *Worth* = bill without it minus bill with it, in tries.

**Derivation (sketch).** Take a question with difference a > 0. The solver stops when the chance that d < 0 has become small enough. What is hardest to exclude is not -a but a tie seen from the other side, 0-. A try adds D(a) = KL(a try at a ; a try at 0) to the case against it, on average. The relation's answer adds K(a) = KL(answer at a ; answer at 0-) once, before the first try. So it saves K(a)/D(a) tries on that question. Near a tie D(a) falls like a², and the reasoning ends at a of about c^(1/3), where it is no longer worth finding out. Hence:

> **Worth → E[ K(d) / D(d) ]** as tries get cheap, whenever this average is finite.

**What follows** (for two answers, both possible at a tie, and 0 < f(0) < ∞; an answer that is impossible at a tie behaves otherwise: "names the winner for certain with chance .4|d|, else silent" saves 2.3, 4.3, 7.2, 11.1 tries at 10⁻³ to 10⁻⁶, no fixed number).

|the relation|worth as the price falls|
|---|---|
|names the leader, chance (1 + C·\|d\|^k)/2, k > 1/2|**a fixed number**, the average above, over *all* questions and not only close ones|
|k = 1/2|grows by a fixed amount per tenfold fall of the price|
|k < 1/2|grows like c^(-(1-2k)/3); **k = 0: a fixed share of the bill**|
|tells whether \|d\| is above *one fixed threshold*, with errors|**a fixed number**, not nothing, reached like 1/√log(1/c)|
|tells \|d\| at every scale|**a fixed share of the bill** (row added after the review; exactly known: about 21% in the limit, reviewer)|
|tells for certain whether \|d\| is above one fixed threshold|**grows like log(1/c)**: the tie is excluded at once, the solver need only exclude the far side|

With a preset number of tries the border lay at k = 1 and size was worth nothing. With stopping it lies at k = 1/2, and clear cases count. *(If f behaves like |d|^β at 0 the border is (1-β)/2; derived by the reviewer, not run.)*

**Forecasts, fixed now.** d uniform on (-1, 1), tries +1 or -1, C = .8 ([predict.log](../../../results/STOPWORTH/predict.log)); "peaked" is density 1 - |d|. Exact program: [exact.py](../../../experiments/STOPWORTH/exact.py), so far run only on controls (a coin toss is worth 0.0000, one free try 1.0000).
|relation|foretold|
|---|---|
|leader, k = 3/4 / 1 / 2|limits 1.264 / .619 / .195|
|leader 9 in 10 beyond 1/2|limit .661|
|size, 9 in 10 / 7 in 10|limits 3.156 / .609|
|leader, k = 1/2|+.491 per tenfold (peaked: +.982)|
|leader, k = 1/4 / k = 0|times 1.468 / times 2.154 per tenfold|
|size, certain|+2.77 per tenfold (peaked: +1.82)|
|peaked: leader k = 1 / size 9 in 10|limits .632 / 1.989|

*How a miss is called:* limits: still below the limit, rising in every step, and k = 1 within 15% of its limit at c = 10⁻⁷. Growth: the last step (10⁻⁶ to 10⁻⁷) within 15% of the number foretold. Limits of the size relations and of "beyond 1/2" are approached only like 1/log(1/c); they count as not contradicted if below the limit and rising, not as confirmed.
*Known beforehand* (review of WORTH_AT_THE_TIE, prices to 10⁻⁶, other constants for the leader): size certain .29, 1.65, 3.80, 6.20; size 9 in 10 .21, .83, 1.35, 1.70; beyond 1/2 .26, .21, .28, .34. A rougher finite-price formula in the log lies about 40% above these, so I do not rely on it.
*My chances:* k = 1 within 15%: .7. All three growth numbers (k = 1/2, 1/4, 0) within 15%: .6. Size certain within 15%: .65. Peaked k = 1/2 within 15%: .6.

## After the first check ([main.log](../../../results/STOPWORTH/main.log)), written before the second
|foretold|exact, 10⁻⁷|by the rule above|
|---|---|---|
|k = 0 / 1/4: times 2.154 / 1.468|2.193 / 1.530|held|
|size certain +2.77, peaked +1.82|+2.49, +1.74|held|
|k = 1: .619, peaked .632|.627, .640|within 15%, but it does not rise to the limit from below: **that part missed**|
|**k = 1/2: +.491, peaked +.982**|**+.727, +1.446**|**missed, by nearly half**|
|k = 3/4: below 1.264|1.411|**missed**|
|k = 2: below .195 and rising|.127, wavering|**missed** (not rising)|
|size with errors, beyond 1/2|1.91 of 3.16, .354 of .609, .370 of .661, rising|not contradicted, not confirmed|

**Reason I now suggest (found after seeing the miss).** The hardest rival lies not at the tie but a little beyond it, at about -1/(n·a), n the tries made. There the relation already speaks for the other side, by (1/(n a))^k. For k near 1/2 that adds a margin that shrinks only like 1/√(log 1/c). The mean-path calculation contains it and gives +.672 and +1.347 for the two missed steps, and foretells that +.49 is not near even at a price of 10⁻¹⁸ (+.58).
**New forecasts, for cases not yet run** ([predict2.log](../../../results/STOPWORTH/predict2.log), program [exact2.py](../../../experiments/STOPWORTH/exact2.py)):
- (A) A world without close calls (|d| flat on .2 to 1), where the hardest rival is -.2 and prices can go to 10⁻⁶⁰. Limits: leader k = 0 / ½ / 1 / 2: 7.045 / 1.681 / .622 / .181; size 9 in 10 / 7 in 10: 2.419 / .466; size certain +1.458 per tenfold. *Held* if the last value is within 5% for each.
- (B) Mean step from 10⁻⁵ to 10⁻⁷, per tenfold: flat k = .5, C = .4: .172; flat k = .6: .297; peaked k = .4, C = .5: 1.226. *Held* if within 15%.
- Chances: (A) all seven .7; (B) all three .65.

## Second check ([main2.log](../../../results/STOPWORTH/main2.log), repaired column in [repair.log](../../../results/STOPWORTH/repair.log))
**A fault of mine, caught by the control.** At 10⁻⁵⁹ one free try came out as 1.41 instead of 1: the calculation was cut off after 6,000 tries. With 10,000 and 13,000 it is 1.0000 and both agree. The column at 10⁻⁴⁰ was right. The failed log stays.

(A) world without close calls, repaired:
|relation|foretold|10⁻²⁰|10⁻⁴⁰|10⁻⁵⁹|10⁻¹²⁰ (extra, not forecast)|within 5% at 10⁻⁵⁹|
|---|---|---|---|---|---|---|
|leader k = 0|7.045|6.940|6.999|7.016|7.031|yes|
|k = 1/2|1.681|1.686|1.684|1.683|1.683|yes|
|k = 1|.622|.625|.624|.623|.622|yes|
|k = 2|.181|.175|.179|.181|.180|yes|
|size certain, per tenfold|+1.458||+1.452|+1.454|+1.450|yes|
|size 9 in 10|2.419|2.082|2.200|2.244|2.300|**no** (7%), still rising|
|size 7 in 10|.466|.395|.420|.429|.440|**no** (8%), still rising|

(B) mean step per tenfold: flat k = .5, C = .4: .177 (foretold .172, held). Flat k = .6: .285 (.297, held). Peaked k = .4: 1.412 (1.226, **missed**, 15.2% with 15% allowed): below k = 1/2 the growth comes from close calls, which the mean path leaves out.

**So:** the rule is right where its limit can be reached. Size relations with errors creep towards it like 1/√log(1/c), because questions just past the threshold look like those below it; the reviewer's runs to 10⁻¹⁴⁰ extrapolate to 2.40 and .466. Check (A) has no close calls, so it does not test the border at k = 1/2. k = 2 wavered in the first check because tries are whole numbers (.08 to .14 within one tenfold).

**My bets, scored:** of six, four failed (the three growth numbers together, peaked k = 1/2, all of A, all of B); k = 1 and size certain came true. "Held" for k = 1/4 was easy: 15% admits any k from .16 to .36.
 At prices anyone would pay, use the exact calculation: near k = 1/2 the limit is off by nearly half.

## What it says about the north star (interpretation)
- **VC, "structure decides which way is best".** With one preset number of tries, structure could save a share in two ways: know the winner in close calls, or know which calls are close. ~~With free stopping only the first is left. Being told how close the call is, even for certain, saves a number of tries that grows like log(1/c), a vanishing share: trying finds that out by itself. So the strong half of VC again needs structure that acts like a switch, and now against the stronger rival, who stops when sure.~~ Both ways remain, also against the stronger rival who stops when sure. What does not save a share is one fixed threshold ("this is a hard question, yes or no"). So structure need not name the best way to be worth a share: knowing which close calls are hopeless, and quitting them at once, is worth one too. A test of VC should look for both.
- **Clear cases are not worthless.** Structure that fades towards a tie still saves a fixed number of tries per question. ~~Over many easy questions that can be most of what is saved.~~ In the limit the questions with |d| > 1/2 give 87% of that saving for k = 2, 49% for k = 1, 28% for k = 3/4; as a share of the whole bill it vanishes.
- **HRLR.** ~~A doubtful link between fields is worth about as many tries as its evidence outweighs one try's. If finding and checking it costs more than that number, it does not pay, however large the stakes, unless it still names the winner in close calls.~~ Per question, a doubtful link is worth the average of its evidence over one try's, if that is finite. A link that is used often earns this each time, so its cost must be compared with the sum. If the average is infinite, its worth grows with the stakes.
- It is no evidence that such structure exists.

**Limits.** Worth is counted in the bill, not in tries made (at 10⁻⁵, k = 1 saves .82 tries and pays .17 more in losses). Two ways, tries of +1 or -1, a known relation with known chances, d with f(0) > 0 or a gap. The derivation is a sketch, not a proof: that the order of limits (price to 0, average over d) may be exchanged for k > 1/2 is assumed.
