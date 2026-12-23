# Confirmation: a quarter of the places for own links
*Rule and forecasts, 23 December 2026, written and stamped before the engine run it needs.*
**Why.** OWN4 gave memory a third or half of the places, fixed. It did not beat an empty memory. In OWN6 (exploratory, seven mixtures compared in hindsight) *a quarter* of the places for own links was the best mixture in sequences (1,287 against 1,203 without memory) and maps (681 against 471). Chosen in hindsight, so it proves nothing yet.
**Where.** Numbers. No share was ever varied there, and which facts the proofs really used was never computed there. *Not untouched:* OWN2 and its review used the same problems with equal shares, and found own links ahead there; the same library and engine. So this is a confirmation of the *share*, not of the world. **[Corrected after review: it tests own links at one share fixed beforehand. No verdict compares shares; on numbers any share from an eighth to a half gives 732 to 744.]**
**Everything as in [OWN4](OWN4.md)** (problems, engine, kernel, leak filter, "closed", bundle of 64 different facts, remembering only what was closed from the arm's own bundle), except the shares: S and memory take turns 3:1.
|arm|places|remembers|
|---|---|---|
|none|S|–|
|links|S:L 3:1|own|
|counts|S:C 3:1|own|
|dummy|S:L 3:1, proofs re-dealt|own|
|adaptive|the rule of OWN6, unchanged|own|
|first third, first two thirds, latest|S:L 3:1|as in OWN4|
|links-all|S:L 3:1|every provable theorem (positive control)|

**Fixed verdicts** (bundle 64, 95% intervals, files resampled; "above" means the interval too)
1. *Own memory helps:* links above none.
2. *It is the links:* links above counts **and** above dummy.
3. *The learner can find its share itself:* adaptive above none.
4. *More experience makes the same later problems easier* (last third only): links above first third, **and above none**, and first two thirds not below first third.
5. *Amount, not nearness* (last third only): links above latest.
"Progressively cheaper", in the narrow sense of this replay, needs 4 and 5.
The same table is computed for sequences and maps, as **exploration only**.
**Forecasts:** 1 .75 · 2 .55 · 3 .55 · 4 .45 · 5 .25 · links-all above none .95.
**If 1 fails:** the quarter was a lucky pick; own memory is not shown to pay anywhere at this budget, and the loop is not built.

---
# Outcome (23 December; raw engine outcome committed before scoring; [reviewed](../../research/reviews/REVIEW_LOOP3_R_OWN4.md) the same day: numbers reproduced, verdicts 1 and 2 stand, 4 withdrawn, corrections marked below)
50,934 tries on 8,489 number theorems. [Table](../../results/LOOP3/own7_numbers_64.txt). Exploration: [sequences](../../results/LOOP3/own7_sequences_64.txt), [maps](../../results/LOOP3/own7_maps_64.txt).
|closed, bundle 64|**numbers (confirmation)**, 3,587 scored, 1,166 closable|sequences (exploration)|maps (exploration)|
|---|---|---|---|
|none|638|1,202|471|
|**own links, a quarter of the places**|**744**|1,287|681|
|own counts, a quarter|682|1,194|633|
|own links, proofs re-dealt|611|1,124|485|
|the learner chooses its share itself|724|1,231|646|
|only the latest proofs, as many as after the first third|751|1,284|647|
|links from every provable theorem|837|1,575|1,090|

|verdict (numbers)|result| |
|---|---|---|
|1. own memory helps|**YES**, half of it owed to a weak rival|links − none +106 [55, 170]: 106 of 1,166 closable problems, 3 points of the 3,587 scored. **Beside a better memory-free order +53 [6, 103]**, 757 → 810|
|2. it is the links|**YES**|over counts +62 [20, 114], over re-dealt +133 [67, 222]; beside the better order +40 [13, 73] and +82 [41, 132]. The 20 nearest solved problems read off in order do as well, so this is look-up, not a web|
|3. the learner can find its share itself|YES against no memory; **not shown as recognising**|+86 [25, 168]; a random choice does as well (+21 [−17, 60]); beside the better order +16 [−32, 68]|
|4. more experience makes the same later problems easier, and beats none|YES by the rule, **withdrawn after review**|last third: over first third +58 [9, 140], over none +20 [2, 43]; but +13 [0, 31] without one file, NO under stricter leak filters, **−3 [−32, 18] beside the better order**|
|5. amount, not nearness|**NO**|over "latest" −3 [−16, 8]|

Forecasts: .75, .55, .55 and .45 for the first four, which all happened; .25 for the fifth, which did not. Four of five leaned the right way.

## What this says, and what it does not
> **Qualified by [OWN8](OWN8.md), after scoring.** Verdict 3 stands as registered (against no memory), but on numbers a *random* choice of the share does as well, so it shows no recognising. Verdict 5 had no positive control: a teacher's memory does not gain from its older part either, so in library order this test could not have shown accumulation.

- *Corrected.* **In this replay on numbers, own proofs stored as links raise the count from 638 to 744 of 1,166 closable problems. Half of that is owed to a weak rival:** beside a better memory-free order they add +53 [6, 103]. In OWN4 memory had two thirds of the places and pushed resemblance out; on numbers a half does no harm yet, two thirds does (735, 652).
- **The real engine agrees with the size here** (review): with the actual bundles handed over, links lead no memory by +102 [25, 179] of 3,587, though single problems often differ.
- **Accumulation is not shown.** A learner that keeps only its latest 456 proofs does as well as one that keeps all 1,838. In the two exploratory fields the difference is +3 [−4, 10] and +34 [−7, 109]. What helps may simply be that *recent* proofs are about the same things. **So "each discovery makes the next one cheaper, more and more" is still not shown.**
- The lead over no memory does not grow along the stream on numbers: 47, 39, 20 problems in the three thirds.
- *Limits.* A replay; the review ran the engine on 415 of the real bundles, see above. Human statements in human order. One library. The same number problems were used before with equal shares, where links were ahead too. "none" is one particular measure of resemblance; a better one may leave less for memory to add. The places left over in the links order are filled by use counts.
