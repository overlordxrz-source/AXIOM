# X14: what it shows (corrected after independent review)
[Registration](../../research/preregistrations/X14.md) · [scores](score.txt) · [forecasts](forecasts.txt) · [what differed from the plan](DEVIATIONS.md) · [independent review](../../research/reviews/REVIEW_X14.md) · [my check of it](review_check.txt)

*The first draft (commit a4e7b5b) said more than was shown in three places: how new the test rules were, the size of 3a's practical gain, and why changed populations fail. Those and twelve smaller points are corrected here. No registered verdict changed. Numbers marked "review" were designed after the scores were known, so they are exploratory.*

**All three questions are answered yes under the registered rules, each on its own.** The limits matter as much as the labels: part A works only moderately and only for the practised population, and part B concerns familiar representations. The rules in question 3 are mostly close to practised ones.

Intervals are 95%, over six seeds. 50 is chance throughout.

## 1. Direct matching of two unfamiliar families: SUPPORTED
- Networks that practised with correct pairs rank the true partner at 78.6; the same networks without the pair term at 65.5. Gain **+13.1 [12.7, 13.5]**; over seeds and families together [10.2, 15.9]; positive for all 12 families and all 6 seeds.
- Practical value SUPPORTED: +10.5 [9.1, 11.9] over the best conventional method (Gromov-Wasserstein, 68.1); over seeds and families [7.6, 13.4].
- **This is in plain distance**, which is what training used. Under strong whitening of the descriptions the lead over `none` disappears (review: −0.8 [−1.6, 0.1]); under a distance fitted on trained kinds it stays (+11.9 [10.6, 13.3]).
- **The external reference surface was not needed.** X12's networks, which had it, score within about one point (`true` − `ref` −0.03 [−0.63, +0.58]). One re-evaluation by the reviewer found a small edge for the reference, +0.8 [0.3, 1.3].
- Still far from solved: the partner is the nearest of 64 in 7.8% of cases (chance 1.6%), and practice on the test families themselves gives 84.9.

## 2. Transitive composition among familiar representations: SUPPORTED
- Endpoints that were never paired: own twist minus other twist **+47.6 [46.9, 48.3]** percentile points; own partner at 99.8. Training on every pair directly gives +47.7; both are at the ceiling, so the test cannot rank them.
- **Counterfactual:** `chain1` and `chain2` differ only in the middle relation. The endpoint relation follows it in both (+47.6 each), and the natural partner stays near chance (52.9; own minus natural +46.9 [46.1, 47.8]). The registered label "replaces the natural relation" is YES, but no network was shown to hold the natural relation there beforehand.
- Practice on the middle link alone gives no gain at the endpoints, slightly the reverse (−1.6 [−2.7, −0.6], cause unknown), so the outer links are needed.
- The explicit chain of fitted maps also composes (own partner 94.0). The networks are ahead by 5.7 [1.3, 10.2], with far more training pairs, so this does not show that they are better. **The ability itself is neither new nor surprising:** a shared description space chains by itself.

## 3. Downstream rule transfer: SUPPORTED in both settings
- **3a, two unfamiliar families:** 61.4% on rules that were not themselves practised, against 54.3% without the pair term. Gain **+7.1 [6.0, 8.2]**; over seeds and families [4.6, 9.6]. With the true attributes the same learner reaches 92.1%.
  - **Most of these rules are close to a practised one** (median agreement 94%; 47 of 60 reach 90%). The registration said near copies above 90% were excluded; the code's limit was 95%, on uniform items. **On clearly different rules (below 80%) the gain is +2.8 [2.0, 3.7]** (review), so transfer is real but much of its size belongs to nearly practised rules. All systems practised the same rules, so the comparison itself is fair.
  - Against the best conventional method +2.1 [1.3, 2.9]: SUPPORTED as registered (seeds only). Over seeds and families it is [0.1, 4.0], so **marginal**.
- **3b, along the chain:** 89.1% under the own twist against 48.4% under the other. Difference **+40.7 [34.0, 47.4]**; directly trained +41.9. On clearly different rules +24.9 [20.7, 29.2] (review).

## Familiar and unfamiliar are different results
|claim|status|
|---|---|
|composition across representations met in training, new items|shown (part B)|
|matching between two unfamiliar representations, practised population|shown, moderate (part A)|
|rule transfer between them|shown mostly for rules close to practised ones; small for clearly different rules|
|the same for items from other populations|**not shown**: side test, matching `true` − `none` +2.1 [−1.4, +5.5], rules +1.8 [−0.4, +3.9]. By population the matching gain runs from about 0 to +6.6 (review). Matching stays ahead of Gromov-Wasserstein, +9.1 [4.6, 13.6]; rules do not|
|composition across unfamiliar representations|**not tested**|

## What stayed negative, read by the charter's rule 5a
**Changed population (side test, no verdict).** `true` falls from 78.6 to 66.6 in matching and from 61.4 to 52.8 in rules. X12's networks fall the same way, so the reference surface was not the cause. **Conventional methods, which never practise, fall as well** (Gromov-Wasserstein −10.7 in matching and −5.9 in rules; Isomap −8.3, PCA −7.1), while `none` hardly falls (−1.0).

|explanation|state|
|---|---|
|implementation|unlikely: same code and instances as the main test, leak checks pass; `met` is ahead of the others here too|
|architecture|open: `met` also falls (84.9 to 71.4), but it practised one population as well|
|learning|open: no system ever practised a second population. The draft called this the leading suspect; the fall of unpractised methods does not support that|
|something that also hits methods without practice|likely part of it. Why `none` hardly falls is unexplained. The rules are not harder there: with the true attributes the learner scores the same|
|compute or training|open: one length|
|impossibility|not shown; nothing in the identifiability note excludes matching for these populations|

**Pilot misses stay misses.** Twists among freshly drawn instances: 73% against a bar of 75% (one seed, 16,000 steps). Part B used fixed surfaces because of it. The lead is recorded in [X15](../../research/preregistrations/X15_DRAFT.md).

## Checks
- Leak checks passed; both deliberate leaks were noticed. `untrained_c` is off in the harmless direction (z −3.3; the alarm is one-sided, for scores that are too good).
- The networks without a bridge (`cut`) vary widely between seeds (−6 [−32, +20]): each joins its halves by one arbitrary rearrangement of the attributes, and in seed 2 this happened to be twist 2 (review; about 22% likely by chance, no leak path found). At 99% the interval includes 0, as required, but only a strong leak shared by most seeds could have tripped this check. The middle-only networks are the useful control.
- The reviewer recomputed every headline number with separate code, reran three evaluations (43,464 of 43,464 values identical), and wrote a separate matching test: part A +12.6 [11.4, 13.8], endpoints +47.7 [46.4, 48.9].
- Forecasts: mean Brier 0.101 over 13 (0.250 for always saying one half). One miss: I gave 3a's practical value only .30, and it held.

## Limits
One small network, 16 training kinds, three attributes, no noise, model-written families, **one practised population**, 256 practised rules on every training surface, test rules mostly near them, matching scored in plain distance. Every success is translation into a common description the network learned itself. Nothing here shows reasoning, or progress that grows with experience.
