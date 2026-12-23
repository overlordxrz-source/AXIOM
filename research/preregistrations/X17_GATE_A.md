# X17, gate A: is there anything for accumulated links to save on real physics formulas? (registered 22 December 2026, before any learner was scored on them)

**A count, not a learner that solves anything.** For each formula: how many candidates would a learner try before the right one, given its experience? Code: [gate_a.py](../../experiments/x17/gate_a.py), [formulas.py](../../experiments/x17/formulas.py). List: `datasets/feynman.py` of the MIT-licensed SRSD benchmark, 120 formulas, read as text, never executed (sha256 fd8fee32…). The owner approved the download on 22 December.

## What I already know, and what I do not
Known from the [census](../../results/X17/gateA/census.txt): 38 formulas are plain products, which a log-linear fit finds without search; two more dissolve under standard tests. 80 need a search. They have 43 different structures. 52 of the 80 have one variable left. **No arm has been scored on the natural list.** The code was tried on made-up lists only. I designed the grammar after seeing the formulas, and I know most of them: that cannot be undone, so the grammar has only general operations and no arm contains hand-set numbers about physics.

## Guards the owner asked for
|danger|guard|
|---|---|
|memorised formulas|the learner is a counting model with no pretraining. In the main test every formula of the target's *structure* is removed from experience|
|shared notation|names of variables and constants are dropped, every constant is "a fitted number", and different ways of writing a formula become one form (checked against the source at random points: 120 of 120)|
|superficial algebraic similarity|structure = the formula with every product of plain variables replaced by a hole. 1/√(1−x²) and x/√(1−xy) count as the same one. Structures, not formulas, have equal weight, and intervals are over structures|
|solved without search anyway|power laws, joint rescalings and x±y are stripped first **in every arm**, as in standard methods|
|prior exposure|see above: none in the learner; in its designer, declared|

## Arms (same grammar, same candidates)
none · contents (how often each operation with its power occurred) · **links** (the same given what encloses it, falling back on contents; strength chosen by likelihood on past formulas) · re-dealt links (enclosures shuffled) · parts (sub-expressions with holes, as in library learning) · random parts · tests (behaviour for small and large values, measured on the new problem; the learner picks from experience which measurement to trust) · re-dealt tests · store of whole answers.

Four things are kept apart: **representation** = bits saved by the standard change of variables; **search order** = none → contents → links, tests; **retrieval** = gain of the store, and whatever vanishes when the target's structure is removed; **reusable mechanism** = parts against random parts, with the target's structure removed.

## Measures and decision
Experience: 50 random formulas, 10 draws. Bill per formula: its place, at most 10⁶ tries. Main number: mean bill, structures weighted equally. Also typical bill (geometric mean), individual and cumulative bills along 20 random orders, and the bill side by side with a memoryless search.

- **Pass (links):** contents/links ≥ 2 in total bill for unfamiliar structures, and re-dealt/links has a 95% interval above 1. The same rule, with their own controls, for parts and tests; these may only nominate an arm for later, not rescue links.
- **Stop:** otherwise this list is not used for the claim about links. If even in hindsight (experience contains the formula itself) links do not halve the bill, the reading is "no room in this list", otherwise "room, but not reachable from 50 formulas".
- **Controls first.** Made-up list with strong links: links must pass. Made-up list without links but with the natural frequencies: links must not reach 1.5. If either fails, the natural list is not scored until the fault is found. Places from two halves of the candidate sample must agree within a factor of 1.5 for the median case.

*Not covered:* time per try, the cost of learning and look-up (small here, must be charged later), noise in data, wrong acceptances.

## Forecasts
|statement|probability|
|---|---|
|both controls behave|.75|
|contents at least halve the total bill against no memory, unfamiliar structures|.7|
|links pass|.12|
|links beat re-dealt links in the total bill at all (interval above 1)|.3|
|parts pass with the structure removed|.07|
|tests pass|.25|
|in hindsight, links halve the bill against contents|.45|
|the store and the parts halve the bill when copies are allowed ("as it comes")|.6|
|the standard change of variables saves more bits than all memory arms together|.8|

## Amendment, 22 December, before the natural list was scored
**The positive control failed the registered rule** ([output](../../results/X17/gateA/run_pos_50.txt)). Links are strongly present there and are learned (typical bill 2.8 times smaller, against re-dealt links 3.2 times), but the total bill fell only 1.40-fold [.96, 2.44]. My forecast that both controls behave (.75) **missed**.
**Fault found** ([check](../../results/X17/gateA/measure_check.txt), controls only): 85 to 95% of the total bill comes from the dearest tenth of the structures, which no arm reaches and for which every arm pays the same. The rule could not be passed by any learner. (I had carried it over from the draft; the reviewer's "count total tries" was right, but a cap turns the total into a count of failures.)
**New main number, bill at equal success:** the mean bill per structure, failures included, at the smallest equal budget per formula that finds 80% of the structures. It is still a total bill, not a typical one. On the controls: contents/links 7.0 [2.9, 39] with links, .51 [.35, 1.44] without; re-dealt/links 16 [4.7, 47] and .68.
**Rules unchanged otherwise:** pass needs a ratio of at least 2, and the interval against the own control above 1. The registered total is reported beside it. Draws: 12 instead of 10 (three seeds of four).
Limits seen on the controls: "in hindsight" flatters every flexible arm (1.94 even without links), so it is only an upper bound. Parts and tests have no positive list of their own, so a failure of theirs will mean "not shown here".
Forecasts for the new number: links pass .15; parts .07; tests .2; contents halve the bill against none .85.

## Correction to the reason given for the amendment, 23 December (after [review](../reviews/REVIEW_X17_GATE_A.md); the text above is left as stamped)
85 to 95% of the total bill comes from the dearest tenth of the structures. On the list with links, three of these five cost the limit in every arm, and even if links cost nothing on all the others the ratio would be at most 1.65. So the rule can only be passed by a learner that reaches some of the dearest structures; the number is insensitive to everything else. "No arm reaches", "every arm pays the same" and "could not be passed by any learner" were too strong: with the formula in experience links pass it with 2.65. The amendment itself was found legitimate, and the STOP does not depend on it.
