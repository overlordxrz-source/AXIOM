# X14: what it shows (draft, before independent review)
[Registration](../../research/preregistrations/X14.md) · [scores](score.txt) · [forecasts](forecasts.txt) · [what differed from the plan](DEVIATIONS.md)

**All three questions are answered yes under the registered rules, each on its own.** The limits matter as much as the labels: part A works only moderately and only for the practised population, and part B concerns familiar representations.

Intervals are 95%, over six seeds. 50 is chance throughout.

## 1. Direct matching of two unfamiliar families: SUPPORTED
- Networks that practised with correct pairs rank the true partner at 78.6; the same networks without the pair term at 65.5. Gain **+13.1 [12.7, 13.5]**; over seeds and families together [10.2, 15.9]; positive for all 12 families and all 6 seeds.
- Practical value SUPPORTED: +10.5 [9.1, 11.9] over the best conventional method (Gromov-Wasserstein, 68.1).
- **The external reference surface was not needed.** X12's networks, which had it, score the same (`true` − `ref` −0.03 [−0.63, +0.58]).
- Still far from solved: the partner is the nearest of 64 in 7.8% of cases (chance 1.6%), and practice on the test families themselves gives 84.9.

## 2. Transitive composition among familiar representations: SUPPORTED
- Endpoints that were never paired: own twist minus other twist **+47.6 [46.9, 48.3]** percentile points; own partner at 99.8. That equals training on every pair directly (+47.7).
- **Counterfactual:** `chain1` and `chain2` differ only in the middle relation. The endpoint relation follows it in both (+47.6 each), and replaces the natural relation (own minus natural +46.9 [46.1, 47.8]).
- Practice on the middle link alone does nothing at the endpoints (−1.6 [−2.7, −0.6]), so the outer links are needed.
- The explicit chain of fitted maps also composes (own partner 94.0). The networks are ahead by 5.7 [1.3, 10.2], with far more training pairs, so this does not show that they are better. **The ability itself is neither new nor surprising:** a shared description space chains by itself.

## 3. Downstream rule transfer: SUPPORTED in both settings
- **3a, two unfamiliar families:** 61.4% on rules no network practised, against 54.3% without the pair term. Gain **+7.1 [6.0, 8.2]**; over seeds and families [4.6, 9.6]. Against the best conventional method +2.1 [1.3, 2.9]: SUPPORTED, but small. With the true attributes the same learner reaches 92.1%.
- **3b, along the chain:** 89.1% under the own twist against 48.4% under the other. Difference **+40.7 [34.0, 47.4]**; directly trained +41.9.

## Familiar and unfamiliar are different results
|claim|status|
|---|---|
|composition across representations met in training, new items|shown (part B)|
|matching and rule transfer between two unfamiliar representations, practised population|shown, moderate (part A)|
|the same for items from other populations|**not shown**: side test, matching `true` − `none` +2.1 [−1.4, +5.5], rules +1.8 [−0.4, +3.9]|
|composition across unfamiliar representations|**not tested**|

## What stayed negative, read by the charter's rule 5a
**Changed population (side test, no verdict).** `true` falls from 78.6 to 66.6 in matching and from 61.4 to 52.8 in rules. X12's networks fall the same way, so the reference surface was not the cause.

|explanation|state|
|---|---|
|implementation|unlikely: same code and instances as the main test, leak checks pass; `met` is ahead of the others here too|
|architecture|open: `met` also falls (84.9 to 71.4), but it practised one population as well|
|learning|open and the leading suspect: no system ever practised a second population|
|compute or training|open: one length|
|impossibility|not shown; nothing in the identifiability note excludes matching for these populations|

**Pilot misses stay misses.** Twists among freshly drawn instances: 73% against a bar of 75% (one seed, 16,000 steps). Part B used fixed surfaces because of it. The lead is recorded in [X15](../../research/preregistrations/X15_DRAFT.md).

## Checks
- Leak checks passed; both deliberate leaks were noticed. `untrained_c` is off in the harmless direction (z −3.3; the alarm is one-sided, for scores that are too good).
- The networks without a bridge (`cut`) vary widely between seeds (−6 [−32, +20]): they adopt arbitrary relations, not a twist in particular. At 99% the interval includes 0, as required, but this check is weak.
- Forecasts: mean Brier 0.101 over 13 (0.250 for always saying one half). Misses: I gave 3a's practical value only .30, and it held. S11 (the reference helps, .40) was false.

## Limits
One small network, 16 training kinds, three attributes, no noise, model-written families, **one practised population**, 256 practised rules on every training surface. Every success is translation into a common description the network learned itself. Nothing here shows reasoning, or progress that grows with experience.
