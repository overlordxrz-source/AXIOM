# X17 gate A, reading (22 December 2026)
[Registration with amendment](../../../research/preregistrations/X17_GATE_A.md) · [report](report_nat_50.txt) · [sequence](sequence.txt) · [census](census.txt) · [post hoc](posthoc.txt). A count of tries by simple counting learners. Nothing was solved, no network was trained. **Not yet independently reviewed.**

## Verdict: STOP, by the registered rule. This list is not used for the claim about links.
On formulas with an unfamiliar structure, after 50 others:

|comparison|bill at equal success (main)|registered total bill|typical bill|
|---|---|---|---|
|no memory / contents|**32** [4.1, 68]|2.90 [1.54, 8.82]|3.17 [1.48, 6.45]|
|contents / **links**|**1.94 [0.28, 6.15]**|0.84 [0.40, 1.59]|0.91 [0.57, 1.40]|
|re-dealt links / links|2.12 [0.32, 6.19]|1.06 [0.71, 1.79]|1.21 [0.79, 1.78]|
|contents / parts|0.69 [0.40, 3.25]|0.93|0.63 [0.41, 0.97]|
|contents / tests|1.08 [0.85, 2.39]|1.02|0.84|

- **Links do not pass.** Needed: 2, and an interval above 1 against re-dealt links. The 1.94 is not "almost": the interval reaches from 3.6 times dearer to 6 times cheaper, and at 60% and 90% success instead of 80% links are *dearer* (1.5 and 1.4 times).
- **It is not a proof that links are useless.** With 41 structures this list can neither show nor exclude a halving. Links that are really there do show in the made-up list (7.0, against re-dealt 16).
- **Room exists only in hindsight:** when the formula itself is in the experience, links save 5.5 times. The same measure gives 1.9 where there are no links, so this is a loose upper bound.

## The list is much smaller than it looks
120 formulas → 38 are plain products and need no search → 80 with a search → **43 structures** (41 scored; two formulas have three variables left). 52 of the 80 have one variable left after standard tests. Any claim of "experience with 100 physics formulas" on this list is really about some 40 different things.

## What experience buys here, separated as the owner asked
|kind|measured by|result|
|---|---|---|
|**representation**|bits saved by the standard change of variables (power laws, joint rescalings, x±y)|**16.4 bits per formula**, the same with and without memory|
|**search order, contents**|no memory → contents|3.6 bits; bill 32 times smaller at equal success, 3 times in the typical case|
|**search order, links**|contents → links|1.2 bits on average, but no smaller bill|
|**retrieval**|store of whole answers|nothing for unfamiliar structures, by construction. Copies allowed: 1.5 times in the typical case, 1.04 at equal success|
|**reusable mechanism**|parts against random parts, structure removed|not shown (1.15 [0.21, 4.4])|

**The largest saving by far is a change of representation which no learner here discovered.** It is supplied, textbook, and worth about four times as many bits as everything memory adds. If the aim is progressively cheaper discovery, that is where the room is.

**Individual and cumulative bills, 20 random orders.** For *new* structures the typical bill does not fall along the sequence. It rises (contents: 1,130 → 1,044 → 2,085 → 4,693 by quarters), because what is still new late in a sequence is rarer and harder; without memory it rises faster (1,710 → 13,700). The advantage of contents grows from 1.5 to about 3 times by the middle and then stays. Cumulated, contents cost .40 of no memory at the end and stay cheaper from the 8th formula (median). Links: .47, and in the first ten formulas they cost 4.8 times *more* than no memory. Run side by side with a memoryless search, all memories end at .38 to .44.

## After the fact (exploratory, not a result)
**Links do carry information, but they cut both ways.** They make 24% of the structures at least three times cheaper and 27% at least three times dearer; re-dealt links do so for 0% and 7%. By eye, they help when a new formula *recombines* known enclosures, such as (cos(\\_)·\\_ + 1)⁻¹ with a new factor (7 to 20 times), and hurt when it contains something not seen in that place: tanh, log, sin⁻⁴, a function of a plain sum (3 to 70 times). So relational memory sharpens what resembles the past and blinds for what does not. Running contents and links side by side at double price gives 2.18 [0.57, 4.96]: suggestive, undecided.
This fits the transfer study of the same day: what is worth keeping depends on whether the next problem is a variant or something new, and complementary orders are worth more than the single best one. **Testable next: can a learner tell, before it searches, which of the two cases it is in?**

## Forecasts
|statement|p|outcome|
|---|---|---|
|both controls behave|.75|**miss**: positive control failed the registered measure; measure replaced before the natural list was opened|
|contents halve the registered total / the new number|.7 / .85|hit / hit|
|links pass|.12, then .15|did not pass|
|links beat re-dealt in the total bill|.3|no|
|parts pass, structure removed|.07|no|
|tests pass|.25, then .2|no|
|in hindsight links halve the bill|.45|new number yes (5.5); registered total **no** (1.93)|
|store and parts halve the bill when copies are allowed|.6|**miss** (1.04 and 0.84)|
|change of variables saves more bits than all memory arms|.8|hit|

## Limits
One list. My grammar, designed after seeing the formulas. "Structure" is my definition. Standard tests are applied symbolically, as if data had no noise. Links = what stands inside what; other relations (which quantities occur together, which formula derives from which) were not tested. Time per try, learning and look-up are not charged. Parts and tests had no positive list of their own. The first run on the natural list crashed before any score because of a numbering error; no definition was changed by the repair.

## What follows
1. A list that could decide needs more *structures*, not more formulas. With the spread seen here (2.5 doublings between structures), about 50 structures suffice to see a halving of the typical bill with 80% power, but the bill at equal success needs several times that. Larger public collections exist; each would be a new download for the owner to approve.
2. I do **not** recommend looking for a list on which links pass. The better question is the one above, and the larger room is in representation.
