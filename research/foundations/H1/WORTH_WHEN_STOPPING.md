# What is a relation worth if you may stop trying at any time? (31 December 2026)
**Status: derived by Claude on the second computer; formulas and forecasts committed BEFORE the exact check was run. Not reviewed.**
Nearest tried: [WORTH_AT_THE_TIE](WORTH_AT_THE_TIE.md) point 5, different now: that note has the classification for one preset number of tries and says "the full classification for free stopping is open"; this one derives it. Known to me, not looked up: Wald's sequential test, Chernoff's and Schwarz's asymptotic shapes of sequential tests. No claim of novelty.

**Setting.** As there, but every question is tried until its solver chooses to stop. Two ways, difference d with density f, f(0) > 0. A try costs c. The worse way costs |d|. A relation answers r with chances p(r|d). *Worth* = bill without it minus bill with it, in tries.

**Derivation (sketch).** Take a question with difference a > 0. The solver stops when the chance that d < 0 has become small enough. What is hardest to exclude is not -a but a tie seen from the other side, 0-. A try adds D(a) = KL(a try at a ; a try at 0) to the case against it, on average. The relation's answer adds K(a) = KL(answer at a ; answer at 0-) once, before the first try. So it saves K(a)/D(a) tries on that question. Near a tie D(a) falls like a², and the reasoning ends at a of about c^(1/3), where it is no longer worth finding out. Hence:

> **Worth → E[ K(d) / D(d) ]** as tries get cheap, whenever this average is finite.

**What follows.**
|the relation|worth as the price falls|
|---|---|
|names the leader, chance (1 + C·\|d\|^k)/2, k > 1/2|**a fixed number**, the average above, over *all* questions and not only close ones|
|k = 1/2|grows by a fixed amount per tenfold fall of the price|
|k < 1/2|grows like c^(-(1-2k)/3); **k = 0: a fixed share of the bill**|
|tells only how much is at stake, with errors|**a fixed number**, not nothing|
|tells for certain that d is not near 0|**grows like log(1/c)**: the tie is excluded at once, the solver need only exclude the far side|

With a preset number of tries the border lay at k = 1 and size was worth nothing. With stopping it lies at k = 1/2, and clear cases count.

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
