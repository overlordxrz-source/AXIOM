# LIFT: a field in which the wipe test can be run (design, 25 December 2026, begun 04:33)
*For the owner's question: can a system keep an improved ability to discover useful methods after everything it discovered has been erased, all costs charged? ([message](../directives/2026-12-25_PRIMARY_AGAIN_WIPE_AND_ASTRA.md)). Serves Astra's question B as well. Earlier: [WIPE](WIPE.md) (not testable in the strategy language), [FIND_ARRANGEMENT](FIND_ARRANGEMENT.md) (balanced joining, paper only). Published nearby: [note](../prior_art/WIPE_LIFT_ROUTE.md).*

## 1. The field
A **loop** reads a list item by item and keeps a running value, for example "the best sum of a stretch ending here". Read in one go, 64 items take 64 steps in a row. If the list is cut in halves and each half is read by itself, 6 rounds of joining are enough, **but only if the halves' values determine the value of the whole.** Mostly they do not. Then the system has to invent a **companion**: a further running value kept only so that halves can be joined (for "best stretch ending here" it is the plain sum). Companion and joining rule together are a small self-made representation.
*Why this field.*
- **Many products.** Every loop needs its own joining rule, many need a companion (count below).
- **Other questions than "right or wrong".** Whether a set of running values is enough can be tested without knowing the joining rule: if two pairs of halves look alike and their wholes differ, it is not enough. That is what our earlier fields lacked.
- **Computing is charged**, so an order of trying and a better mechanism can be told apart ([CARRIED_OVER, 5b](../foundations/H3/CARRIED_OVER.md)).
- **Natural examples exist** that are not ours: 22 loops in Farzan and Nicolet 2017, 27 in 2019.
- **It answers a real need:** the found arrangement works for any length, exactly, not only for trained lengths.

*Known, not claimed:* finding companions by program synthesis (ParSynt 2017 and 2019, AutoLifter), balanced folding (Ladner and Fischer 1980), and for loops with few states the table "start state to end state" (Hillis and Steele 1986), which needs no invention at all. Not found in our search: whether experience in finding companions makes finding *new* ones cheaper after the found ones are erased.

## 2. Which level is wiped
|level|here|
|---|---|
|1 solution|the joining rule for one loop|
|2 useful operations|companions and pieces of rules that recur|
|3 priorities|which words and companions are tried first|
|4 mechanism|the procedure that looks for companions and rules|
|5 carry-over|the same on families of loops with other words|
**The floor of 20** (ways of *searching*) belongs to a stronger claim: that finding mechanisms itself gets cheaper over a life. That claim stays untested and is not made here. This design asks the owner's question one level lower: products = companions and joining rules; ability = everything that helps to find new ones.

## 3. Gate L1: are there many different companions? (rule fixed before the count)
All loops with at most two running values are listed: the helper is updated with at most one word, the answer with at most two, words add, max, min, els (first unless none), mul, eq; constants 0, 1, none. Loops that give the same answers everywhere are one loop. 2,000 of them, drawn at random, are examined. A companion is any running value written with at most two words. "Enough" is tested exactly on all pairs of halves up to length 3 (5 for the 0/1 family). *Mutually foreign loops:* no companion works for both.
**Pass:** at least 20 mutually foreign loops (greedy choice, so a lower bound) in at least two of the three separate word families, **and** a random companion works for a given loop in less than 5% of cases (otherwise luck does it). **Fail:** the field is dropped for the wipe test.
**Forecasts:** 20 foreign loops in two families (.6); chance below 5% (.7); both (.45).

**Result: fail, both forecasts missed** ([num](../../results/LIFT/gate_0.txt), [0/1](../../results/LIFT/gate_1.txt), [pick](../../results/LIFT/gate_2.txt); exact on these lists, one sample of 2,000 loops; [reviewed](../reviews/REVIEW_SAME_MAP_STOCKS_LIFT.md): on the full lists **15, 1 and 26**, luck .093, .063, .061; the gate still fails. Loops that no single companion solves were left out by the program; the rule's text did not say so. Read word for word, with those loops counted as foreign to all, two families would pass; why the fail is kept: [WIPE, section 7](WIPE.md)).
|family of words|mutually foreign loops (floor 20)|a random companion works (limit .05)|
|---|---|---|
|num: add, max, min|13|.094|
|0/1: add, mul, max, eq|1|.063|
|pick: els, eq, mul, add|19|.059|
**By the rule the field is dropped for the wipe test.** *(Corrected 25 December, 04:37: my first wording, here and in the commit message of 25 December, 04:35, said "dropped for a test that needs many different companions". That narrowed my own rule after the result. The rule said: dropped for the wipe test. The limit on luck failed in all three families as well, so a larger sample would not have saved it.)* The field may still serve question B, for which this gate was not made. Two readings, both noted after the result:
- *A loophole I had not seen:* in the 0/1 family one companion serves every loop, v ← 2v + x. It writes the whole list into one number. That is no summary at all: it moves the work into the size of the number. Any later use of such a field must charge for the size of a value or forbid values that grow with the list.
- *A pattern across everything counted so far:* really different kinds were 3 (search strategies), about 4 (small machines), 12 (logic formulas), 10 to 33 (laws), now 13, 1 and 19. ~~Small languages seem to hold few kinds.~~ *Withdrawn: refuted by our own field, see [WIPE, section 7](WIPE.md).* Then keeping the short list of kinds is the strongest rival to any "better finder", and only a wipe that deletes this list can tell them apart. *Observation, no theorem.*

**Added 25 December, afternoon.** The same field with *two* companions was counted once under a new registration, [PAIRS1](../preregistrations/PAIRS1.md): no pass ([verdict](../reviews/REVIEW_PAIRS1.md)). 19 single companions serve 97% of the loops that need a pair; [why](../../results/PAIRS1/blocks/READING.md). The fail above stays as it is.
