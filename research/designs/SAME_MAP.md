# Do structurally different problems share the map of cheapest methods? (question C of 25 December 2026)
*Independent evaluation. On paper plus one count; no field tested. Builds on [BORDERS](BORDERS.md) ([reviewed](../reviews/REVIEW_BORDERS_LAWS.md)). This file is not reviewed.*
**Map:** every method costs work, memory and waiting. For each mixture of prices one method is cheapest. The map says which one wins where.

## 1. The question splits in three
|case|do the maps agree?|status|
|---|---|---|
|**Same laws, same goal.** The items differ (numbers, sets, matrices), but methods may only combine items and rely on the same laws, such as (ab)c = a(bc)|**Yes, exactly.** A method is then a fixed recipe. Whether it is right follows from the laws alone, and its three costs can be counted without knowing the items|proved in these two lines, if one combination costs the same in both fields, and trivial. More laws can only add recipes, so they can only lower the cheapest bill|
|**Cheap translation both ways.** Each problem can be turned into the other with little extra work, memory and waiting|**Yes, up to the cost of translating**|proved the same way; the standard use of reductions, not ours|
|**Neither is known**|**Open.** Only here would agreement be a discovery: it would point to a translation nobody has written down|the real question C|

So "different fields share the map" is true for a dull reason in the first two cases. A test must first show that its two problems are not one of them. A shared map without shared laws would support the Vagalinski Conjecture; a shared map with shared laws would not.

## 2. How much would agreement mean? Correction of my own bar
BORDERS compared only the *shape* (who borders on whom) and needed about six winning methods. That bar is too high if the *numbers* are compared. Changes of unit and costs common to all methods must not count. What remains with k winners is 3(k-2) numbers: for each resource, how far the middle methods lie between the cheapest and the dearest.

Chance that two unrelated random cost tables agree, methods and resources renamed freely ([program](../../experiments/borders_exact.py), [output](../../results/BORDERS/exact/); 20,000 pairs for three winners, 4,000 for four; exploratory):
|agreement asked|three winners|four winners|
|---|---|---|
|shape only (BORDERS)|28%|not needed|
|all numbers within .1|.6% to 3.4%|.05% to .9%|
|all numbers within .05|**.1% to 1.0%**|0 to .08%|
|costs known only as powers of the size (0, 1/2, 1, 3/2, 2), same table|.1%|0 of 4,000|

Ranges: three cost models. Control: the same table in other units, with common costs added and names changed, is recognised in 100%. *Both forecasts missed:* I expected under .5% within .1, and over 1% for powers.
**Consequence: three winning methods are enough, if costs are exact counts.** With 30% noise on every cost the same table is recognised in only 8%, so measured running times will not do.
With two winners nothing is left to compare: any two such maps agree after a change of units and names.

## 3. What a fair test needs
1. Two problems without shared laws and without a known cheap translation, argued beforehand.
2. At least three winners in each, over all three prices, found by the same search with the same budget.
3. Costs counted exactly, for several sizes.
4. Rule: all numbers within .05. Rival: any pair of random tables from the same language, because one language can press its own shape on both problems.

**We cannot run it today.** For our own world of search strategies the map over three prices was never computed, and among 50 settings only 3 families win. No second problem with three winners is ready.
**Odds I would bet:** agreement within .05 for a pair that passes point 1: 3%. That is hardly more than chance. *Reason:* a map is made of the costs of particular recipes, and nothing we know forces those to agree without a translation.
**Next cheap step:** compute the map over three prices for the present world. If fewer than three methods win there, this line rests until a richer language exists.
