# Can a system extend its own language, and does that pay? Result of EXTEND1 (24 December 2026)
*Self-contained, for outside scrutiny. A made world, a calibration. Rule and forecasts written down before the run, main numbers rebuilt by a fresh reviewer with own code. Search from both ends was added **after** the run and is exploratory; reviewer and I each wrote our own version.*

## Answer
1. **A system can form a useful abstraction from its own solved problems.** It beat every rival that was fixed beforehand.
2. **The abstraction was worth less than using the old words better.** Search from both ends, without any new word and without learning, solves more with less calculation. I had left this rival out; the reviewer found it.
3. **It can notice that several problems share a structure its language lacks,** while at most about half of them are noise. For one single problem it cannot tell "my rule list is too short" from "there is no rule".
4. **Improving the discoverer itself was not tested.**

## The world
Functions of one variable u in 0..30, calculation modulo 31. Words: u, the 31 numbers, +, and φ, a random permutation table. A *field* has 10 training functions, fully known, and 20 harder test functions. A test function is asked place by place; from the sixth answer on, the first listed function that fits is proposed. Everything together may cost 1,000,000 calculations per field, the same for every arm.
**Part 2 (new abstraction):** a hidden helper h(x, y), an expression of W words, sits in half of the functions. Nobody knows that it exists. The arm *self-made helper* cuts pieces with one or two open places out of the expressions it has found for the training functions and keeps the one that saves most search there; discovering, ranking and trying are on the bill.
**Part 1 (recognition):** φ is unknown and part of the training functions is pure noise.

## Numbers
**W = 11, 200 fresh fields, solved of 20:**
|arm|solved|self-made helper minus this, 95%|
|---|---|---|
|**search from both ends, no helper (added later)**|**18.97**|**−1.64 [−1.93, −1.35]**|
|the same plus self-made helper (added later)|19.44|–|
|self-made helper|17.33|–|
|four times the calculation, learned order|17.36|−0.04 [−0.31, 0.24]|
|plain search|16.62|+0.70 [0.43, 0.98]|
|helper chosen by compression|16.50|+0.83 [0.59, 1.07]|
|parts of solved expressions only|16.29|+1.04 [0.78, 1.31]|
|editing solved expressions|16.14|+1.20 [0.95, 1.44]|
|blind short helpers|16.09|+1.24 [0.96, 1.52]|
|learned order of the old words|16.00|+1.32 [1.05, 1.60]|
|storing solved functions as words|15.93|+1.41 [1.15, 1.66]|
|helper from a foreign field (experience removed)|15.58|+1.75 [1.47, 2.03]|

*Registered rule:* lead over each of the seven fixed equal-budget rivals and the foreign helper at least 0.5 with the interval above 0. Met. Reviewer, own code, 400 other fields: +0.84, +1.02, +1.39 over plain, parts, order; −1.72 [−1.94, −1.49] against both ends.

**Search from both ends:** list expressions forwards with 80% of the total. For a function not in the list ask 12 places, then work backwards from these answers: undo φ, or subtract a listed function; each step costs one calculation, at most 10,000 per function. If a listed function appears, the expression is complete and is proposed. On noise it solved nothing. It wins at every hidden length tried (none, 5, 7, 9, 11, 13).
**What remains for the helper:** on top of that search +0.47 [0.34, 0.60] at 11 words, failures 1.03 to 0.56 of 20; +0.58 at 9, +0.23 at 13, nothing where no helper exists. Close to the ceiling of 20, below or at the limit of 0.5.

**What was learned, if not a reordering?** ~~Mostly the hidden helper itself.~~ *(Withdrawn: this is a difference between two groups of fields, not a cause; EXTEND2 later showed the gain is mainly an order.)* In the 57 of 200 fields where it was among the system's own candidates, the lead over plain search is +1.79; in the other 143 it is +0.27 ± 0.26. Learned order alone does not help (16.00 against 16.62).

**Recognition, 60 fields each:** common structure found in 60, 60, 54, 32 and 0 fields with 0, 3, 5, 7 and 10 of 10 tables noise. Limits fixed beforehand: 80% at 5 (met, 90%), 60% at 7 (**missed**, 53%).

## The five questions
- *Language too small:* provable from a few answers when the old language contains only lines.
- *Too little search:* provable only where a cheap test shows that the function lies inside the language.
- *No structure:* never provable for one function, only "nothing found". Several functions that explain one another are evidence for structure.
- *Complexity:* a helper is worth about three times the calculation of plain search at 11 words. That the effort grows more slowly with problem length was **not shown**.
- *Three possibilities:* (1) discovering useful compositions: **not shown**. What won is a better search *that we wrote*; the system discovers and reuses nothing there; (2) a new abstraction helps, but less; (3) not tested.

## What it means elsewhere (kept apart)
- **Representation discovery:** works in a small supplied frame (one helper, one or two places, cut from solved expressions). No advantage over the strongest rival has been shown.
- **HRLR:** not touched, no relation between different domains is formed.
- **Vagalinski Conjecture:** not touched, one kind of problem, made by us.

## Before anything like this is run again
Search from both ends is a mandatory rival. This world is nearly solved by it, so enlarging it would teach little. Needed, and to be decided on paper first: a world where steps cannot simply be undone, or where problems are so long that both directions fail.

## Where to attack
1. Is search from both ends fairly billed? Its lookup of a 12-place answer in the list is not counted (nor is any arm's comparison with the answers); with its second index charged the reviewer gets 18.94 instead of 18.97.
   *The backward work is paid for every test function, a helper once per field.* So the ranking is shown for 20 functions per field; with very many more it could turn, and that was not tested.
   *My version sets aside 20 × 10,000 steps, so it uses the number of test functions, which the registered arms may not know.* This does not drive the result: with 1,000 steps per function it solves 18.73, and the reviewer's versions with a fixed limit and no such knowledge 18.59 to 18.95.
2. Are 12 answers before the backward search fair, when the other arms propose after 6? All arms are scored by functions solved; the reviewer counts fewer questions in total for it (162 against 187 per field).
3. Is there an even better rival without a helper, for example with learned order in the backward steps?
