# OTHERKIND: is one check of another kind worth many checks of the same kind?
Registered 31 December 2026 (Windows PC, branch pc2/start), before any of the four deciding worlds was run on real objects. Question: HRLR (reject false connections), with [WORTH_IN_TRIES](../foundations/H1/WORTH_IN_TRIES.md), point 4. By Claude.

Nearest tried: [LINKFORM](../../results/LINKFORM/READING.md) (refuses invalid transfers in archived tables), [KEEP](../../results/KEEP/READING.md) and [DEPEND](../../results/DEPEND/READING.md) (a law tested on the text it came from), different now: a program proposes thousands of connections itself, and the price of refuting false ones is measured in checks of the same kind against one of another kind.

## Set-up
- **Connection:** two chains of one or two functions that always give the same answer, for example "sort, then drop repeats = drop repeats, then sort". Proposed because it holds on 5 objects of one kind (home).
- **Objects** are cut from installed system files, one object per file, none twice within a kind. **Kind = file type** (.py, .dll, .png ...), so the kinds are not made to break functions. A kind needs 85 objects, at most 150.
- **False:** the chains differ on some object of any kind. Chains that agree everywhere count as one. A true connection cannot be refuted here, so there are no false alarms to weigh.
- **Measured** ([judge.py](../../experiments/OTHERKIND/judge.py)): share of the surviving false connections refuted by one object of another kind (drawn by lot, not chosen), against 1, 2, 5, 10, 20, 50 more home objects. *Worth* = number of home objects that refute as many. The same after 30 home objects have passed. 240 starts, each weighing the same; ranges draw chains and starts again.
- **Worlds** ([worlds.py](../../experiments/OTHERKIND/worlds.py)): practice, whole numbers. Deciding: lines of text (29 functions), lists of 12 bytes (25), 3 x 3 tables (25), orderings of 8 (22). Functions, worlds and the notion of kind are my choice.

## Can the test tell an effect from chance? Yes, checked first
48 made-up worlds, twelve each with no, weak, medium and strong difference between kinds, judged after 5 and after 30 ([made_up.log](../../results/OTHERKIND/made_up.log)). No difference: 24 of 24 "no better than one". Weak (worth about 1.5): 21 of 24 "better than one", 3 missed, all after 30. Medium: worth 3 to 7 after 5, over 17 after 30, "grows" in 12 of 12. Strong: 24 of 24 "beats ten". False growth: none.
**Practice, whole numbers:** worth 1.0 [0.9, 1.1] after 5 and 1.5 [0.9, 2.4] after 30 ([practice.log](../../results/OTHERKIND/practice.log)): another file type is no better than one more file of the same type. So the outcome is open.

## Rule
Per world and stage: BEATS TEN (refutes more than ten home objects, 95%); BETTER THAN ONE, NOT THAN TEN; BETTER THAN ONE, TEN OPEN; NO BETTER THAN ONE; TOO FEW (under 2,000 pairs).
- **A. After 5:** "one check of another kind beats many of the same" is held up if at least three of four worlds BEAT TEN, refuted for these worlds if none does, else "depends on the world".
- **B. After 30:** the same count.
- **C. Theory:** same-kind checks run dry, so the worth GROWS from 5 to 30 (ranges apart). Held up if in at least three of four, not shown otherwise.
- **Gate:** the same with kinds shuffled, eight tests. Fails if two or more are better than one, or any BEATS TEN. Then nothing counts.

## Forecasts
| World | after 5: better than one / beats ten | after 30: beats ten | grows |
|---|---|---|---|
| lines | .75 / .10 | .35 | .45 |
| bytes | .85 / .25 | .50 | .50 |
| tables | .60 / .10 | .25 | .30 |
| orders | .50 / .05 | .20 | .25 |

A: held up .03, refuted .65. B: held up .12, refuted .35. C: held up .2. Gate passes .95.

## What this cannot show
Kinds are file types on one PC. Real connections between fields may fail for other reasons than these. The tester does not choose the other kind; a chosen one can be better. One run, no second set of functions after the result.
