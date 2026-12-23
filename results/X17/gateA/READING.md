# X17 gate A, reading (22 December 2026)
*Independently [reviewed](../../../research/reviews/REVIEW_X17_GATE_A.md) on 23 December: the STOP stands, the wording was narrowed in 19 places, one claim ("4.8 times more in the first ten formulas") is withdrawn. [Own check](../../../experiments/x17/own_check2.py) of that claim from the raw counts: mean of 20 ratios 4.77, median 1.01, ratio of sums .86.*
[Registration with amendment](../../../research/preregistrations/X17_GATE_A.md) · [report](report_nat_50.txt) · [sequence](sequence.txt) · [census](census.txt) · [post hoc](posthoc.txt). A count of tries by simple counting learners. Nothing was solved, no network was trained.

## Verdict: STOP, by the registered rule and by its amended form
This list is not used for the claim about links. What did not pass is one way of counting links: what stands directly inside what, in two levels, after 50 other formulas. A fairer count, declared in advance by the reviewer, does not pass either (contents/links 2.24 [0.27, 8.44], re-dealt/links 2.45 [0.30, 8.70]).
On formulas with an unfamiliar structure, after 50 others:

|comparison|bill at equal success (main)|registered total bill|typical bill|
|---|---|---|---|
|no memory / contents|**32** [4.1, 68]|2.90 [1.54, 8.82]|3.17 [1.48, 6.45]|
|contents / **links**|**1.94 [0.28, 6.15]**|0.84 [0.40, 1.59]|0.91 [0.57, 1.40]|
|re-dealt links / links|2.12 [0.32, 6.19]|1.06 [0.71, 1.79]|1.21 [0.79, 1.78]|
|contents / parts|0.69 [0.40, 3.25]|0.93|0.63 [0.41, 0.97]|
|contents / tests|1.08 [0.85, 2.39]|1.02|0.84|

- **Links do not pass.** Needed: 2, and an interval above 1 against re-dealt links. The 1.94 is not "almost": the interval reaches from 3.6 times dearer to 6 times cheaper. The ratio swings with the success level: links are 2 to 3 times cheaper at 66 to 76%, dearer at 51 to 61% and at 85 to 93%. The interval against re-dealt links contains 1 at every level, so the STOP does not depend on the 80%.
- **It is not a proof that links are useless.** For the main number this list can neither show nor exclude a halving; links would have had to be about 8 times cheaper to pass with 80% probability. For the typical bill a halving by this arm is excluded (0.91, interval ends at 1.40; the same measure gives 2.82 [1.80, 4.36] on the list where links exist). The registered total excludes nothing: it gives only 1.40 even on that list. Links that are really there do show in the made-up list (7.0, against re-dealt 16).
- **In hindsight,** when the formula itself is in the experience, links save 5.5 times by the new number and 1.93 times by the registered total; the new number gives 1.9 where there are no links. The registration's question "room or no room" therefore gets a different answer from each number and stays open.

## The list is much smaller than it looks
120 formulas → 38 are plain products and need no search → 80 with a search → **43 structures** (41 scored; two formulas have three variables left). 52 of the 80 have one variable left after standard tests. Any claim of "experience with 100 physics formulas" on this list is really about some 25 to 40 different things: the 41 structures are 25 families if structures that differ only in the powers of functions and sums are put together. "Unfamiliar" does not exclude such relatives.

## What experience buys here, separated as the owner asked
|kind|measured by|result|
|---|---|---|
|**representation**|bits saved by the standard change of variables (power laws, joint rescalings, x±y)|about **14 bits** of description length per formula (16.4 before allowing for the fact that the learner knows its variables), the same with and without memory; about one bit less if any valid reduced form may come out. The tests are not charged and the number of tries before the change was not measured|
|**search order, contents**|no memory → contents|3.6 bits; bill 32 times smaller at equal success, 3 times in the typical case|
|**search order, links**|contents → links|1.2 bits on average; a smaller bill is not shown|
|**retrieval**|store of whole answers|for unfamiliar structures a cost of 1.25 times in the typical case, because stored answers are tried first; copies allowed: 1.10 times cheaper [0.88, 1.55] in the typical case, 1.04 at equal success. (Corrected: the first count left out the other stored answers.)|
|**reusable mechanism**|parts against random parts, structure removed|not shown (1.15 [0.21, 4.4]; the arm's probabilities did not add up to one, normalised it does no better)|

**The largest saving in bits is a change of representation which no learner here discovered.** It is supplied, textbook, and worth about three times as many bits as contents and links together (some 14 against 4.8), with the cost of the tests left out. Bits are not tries: contents saves 3.6 bits but 1.7 doublings of the typical bill. That the larger room for cheaper discovery is there is a conjecture worth testing, not a result.

**Individual and cumulative bills, 20 random orders.** For *new* structures the typical bill does not fall along the sequence. It rises (contents: 1,130 → 1,044 → 2,085 → 4,693 by quarters), because what is still new late in a sequence is rarer and harder; without memory it rises faster (1,710 → 13,700). The advantage of contents grows from 1.5 to 2.5 and then about 3 times by the third quarter, and stays there. Cumulated, contents cost .40 of no memory at the end and stay cheaper from the 8th formula (median). Links: .47. In the first ten formulas they save little or nothing: median 1.01 of no memory, .86 by summed bills. (Withdrawn: "4.8 times more", a mean of ratios made by two of the 20 orders.) Run side by side with a memoryless search, all memories end at .38 to .44.

## After the fact (exploratory, not a result)
**Links help some structures and hurt others.** They make 24% at least three times cheaper and 27% at least three times dearer; re-dealt links 0% and 7%; links learned in the made-up list *without* links 2% and 19%. So the help is specific to this list, much of the harm is not. A written rule separates them (reviewer, after the fact): of 29 structures in which every thing-with-its-power has been seen inside the same kind of thing elsewhere, 34% become at least three times cheaper and 3% dearer; of the 12 that contain something new in its place (tanh, log, exp at the outermost place, sin⁻⁴, …), none becomes cheaper and 83% dearer. The three structures with (cos(\\_)·\\_ + 1)⁻¹ and a new factor become 11 to 35 times cheaper. The largest factors, 35 and 71, rest on places beyond the limit of 10⁶ tries, which are not reliable. Part of the loss is the form in which a function is written: for sin⁻⁴ it disappears when the function is written as (cos + 1)⁻² (links then about twice cheaper), for tanh, written as 1 − 2/(exp + 1), it shrinks from about 20 times to about 4 times. So counts per place sharpen what is made of known placements and penalise a first occurrence. The second half is a property of any finer count with little data, not of relations: it also appears where there are no links (1.8 doublings lost, against 3.3 here). Running contents and links side by side at double price gives 2.18 [0.57, 4.96]: suggestive, undecided.
Whether running both orders pays is not shown here (2.18 [0.57, 4.96] at equal success, 0.95 [0.73, 1.26] in the typical case). **Testable next: can a learner tell, before it searches, which of the two cases it is in?** The rule above uses the answer itself, so it cannot be applied beforehand; the learner would have to predict it from measurements on the new problem, and must beat always running both side by side.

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
|with the bill limited to 10⁴ the positive control's total ratio rises above 1.7|.6|**miss** (1.61)|
|the bill for the easiest 80% separates the controls at 2|.6|hit|
|census: at least 35 plain products|.8|hit (38)|
|at least half need no search or keep one variable|.7|hit|
|fewer than 50 structures|.65|hit (43)|

## Limits
One list. My grammar, designed after seeing the formulas. "Structure" is my definition. Standard tests are applied symbolically, as if data had no noise. Links = what stands inside what; other relations (which quantities occur together, which formula derives from which) were not tested. Time per try, learning and look-up are not charged. The parts arm's probabilities do not add up to one (plain variables are not charged for the choice "stored part or not"). Rules such as sin·cos = sin of twice the angle are not applied, so a few formulas are searched for in a dearer form than necessary. Places above about 10⁵ rest on few samples. The first run on the natural list crashed before any score because of a numbering error; no definition was changed by the repair.

## What follows
1. A list that could decide needs more *structures*, not more formulas. With the spread seen here (2.5 doublings between structures), about 50 structures suffice to see a halving of the typical bill with 80% power (this list had about 70%), but the bill at equal success needs some 400 to 500. A true halving would still fail the rule "ratio at least 2" half of the time. Larger public collections exist; each would be a new download for the owner to approve.
2. I do **not** recommend looking for a list on which links pass. The better question is the one above, and the larger room is in representation.
