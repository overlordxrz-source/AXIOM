# Do structurally different problems share the map of cheapest methods? (question C of 25 December 2026)
*Independent evaluation. On paper plus one count; no field tested. Builds on [BORDERS](BORDERS.md) ([reviewed](../reviews/REVIEW_BORDERS_LAWS.md)). **[Reviewed](../reviews/REVIEW_SAME_MAP_STOCKS_LIFT.md): the split in three cases holds with more premises; my conclusion "three winners are enough" is withdrawn.** Old wording struck through. **Section 4 (06:20) is newer than that review: the exact criterion comes from the agent who checked Astra's review, the count of losses from me; neither has been reviewed.***
**Map:** every method costs work, memory and waiting. For each mixture of prices one method is cheapest. The map says which one wins where.

## 1. The question splits in three
|case|do the maps agree?|status|
|---|---|---|
|**Same laws, same goal.** The items differ (numbers, sets, matrices), but methods may only combine items and rely on the same laws, such as (ab)c = a(bc)|**Yes, exactly.** A method is then a fixed recipe. Whether it is right follows from the laws alone, and its three costs can be counted without knowing the items|proved ~~in these two lines, if one combination costs the same in both fields~~ if methods never look at the items, every combination costs the same whatever the items (in all three resources), and only the shared laws are used; joined lists or growing numbers break this. Then trivial. More laws can only add recipes, so they can only lower the cheapest bill|
|**Cheap translation both ways.** Each problem can be turned into the other with little extra work, memory and waiting|~~**Yes, up to the cost of translating**~~ **The cheapest bills agree** up to the cost of translating; the map agrees only where the winner leads by more than both translations (review, with a counterexample)|proved the same way; the standard use of reductions, not ours|
|**Neither is known**|**Open.** Only here would agreement be a discovery: it would point to a translation nobody has written down|the real question C|

So "different fields share the map" is true for a dull reason in the first two cases. A test must first show that its two problems are not one of them. A shared map without shared laws would support the Vagalinski Conjecture; a shared map with shared laws would not.

## 2. How much would agreement mean? Correction of my own bar
BORDERS compared only the *shape* (who borders on whom) and needed about six winning methods. That bar is too high if the *numbers* are compared. Changes of unit and costs common to all methods must not count. What remains of the cost table with k winners is 3(k-2) numbers *(the map itself shows fewer if its borders fall into separate pieces: with three winners 2 instead of 3 in about 4 of 10 cases, review)*: for each resource, how far the middle methods lie between the cheapest and the dearest.

Chance that two unrelated random cost tables agree, methods and resources renamed freely ([program](../../experiments/borders_exact.py), [output](../../results/BORDERS/exact/); 20,000 pairs for three winners, 4,000 for four; exploratory):
|agreement asked|three winners|four winners|
|---|---|---|
|shape only (BORDERS)|28%|not needed|
|all numbers within .1|.6% to 3.4%|.05% to .9%|
|all numbers within .05|**.1% to 1.0%**|0 to .08%|
|costs known only as powers of the size (0, 1/2, 1, 3/2, 2), same table|.1%|0 of 4,000|

Ranges: three cost models. Control: the same table in other units, with common costs added and names changed, is recognised in 100%. *Both forecasts missed:* I expected under .5% within .1, and over 1% for powers.
~~**Consequence: three winning methods are enough, if costs are exact counts.** With 30% noise on every cost the same table is recognised in only 8%, so measured running times will not do.~~
**Withdrawn after review.** Three winners are not shown to be enough. With the rule "within .05" unrelated pairs pass in .9% to 4.7% (three cost models, resources renamed; .2% to 1.3% with names fixed), and in up to **15% when costs grow with different powers of the size**. There the rule is too coarse: the middle methods slide to one end of the scale. First fix the measure of agreement, on a scale that keeps small costs apart, then compute the chance for the cost model at hand. Costs must be known to about 1% to 2%.
With two winners nothing is left to compare: any two such maps agree after a change of units and names. *(The rule and forecasts of this section entered git together with the result, so "missed" rests on the prediction ledger, #215 and #216, not on git.)*

## 3. What a fair test needs
1. Two problems without shared laws and without a known cheap translation, argued beforehand.
2. At least three winners in each, over all three prices, found by the same search with the same budget.
3. Costs counted exactly, for several sizes.
4. ~~Rule: all numbers within .05 *on a scale that keeps small costs apart, with the chance computed beforehand for these cost models*.~~ *Replaced, see section 4.* Rival: any pair of random tables from the same language, because one language can press its own shape on both problems.

**We cannot run it today.** For our own world of search strategies the map over three prices was never computed, and among 50 settings only 3 families win. No second problem with three winners is ready.
**Odds I would bet:** agreement within .05 for a pair that passes point 1: 3%, ~~that is hardly more than chance~~ *a guess, not derived; about equal to the corrected chance*. *Reason:* a map is made of the costs of particular recipes, and nothing we know forces those to agree without a translation.
**Next cheap step:** compute the map over three prices for the present world. If fewer than three methods win there, this line rests until a richer language exists.


## 4. My rule compared the wrong thing (Astra's counterexample, 25 December; [checked](../reviews/CHECK_ASTRA_25DEC.md))
Two questions were mixed. (i) *Does the same method win at every mixture of prices?* (ii) *Are the costs themselves in the same proportions?* Question C asks (i); my rule "all numbers within .05" tests (ii).
**Example** (costs in work, memory, waiting). Field I: A (0,4,4), B (1,2,3), C (5,0,5). Field II: A (0,8,8), B (3,2,5), C (7,0,7). With u = price of work + price of waiting and v = price of memory + price of waiting, B - A is u - 2v in the first field and 3(u - 2v) in the second; C - B is 4u - 2v in both. Signs, and so winners and ties, agree at every price. My rule finds a gap of at least .167 under any renaming and rejects the pair. *Proved twice, by me and by the checker.* The factor 3 is the "hidden number" that our own reviewer named the same morning in general form, independently (Astra's ZIP did not hold that review); I had taken over the count of numbers but not the consequence for the rule.
**Exact criterion** (proved by the checker; every method wins somewhere): two maps are the same exactly when the pairs of methods that share a border correspond, and for each such pair the cost difference agrees up to a positive factor. *Status: ~~proof by its proposer, not reviewed~~ proved again by Astra and by a second [agent](../reviews/CHECK_ASTRA_25DEC_V2.md) (07:24), with sharper premises:* every method wins **alone on an open region in both tables**, and a border is a **common stretch**, not a point. Without that the short form fails: Astra's (1,1,1), (1,2,2) against (1,1,1), (2,1,2) has no border in either table, yet the maps differ. Astra's version by the corners of each region needs no such premise. Units and names must be fixed beforehand, or the chance must be computed with the same freedom.
**Degree, two ways.** Share of the price triangle with another winner (checker: Astra's pair 0; under .05 in 1 of 120 unrelated pairs, units fixed). Or by use, which is what the Vagalinski Conjecture is about: let the map of field II choose the methods in field I and take the **largest extra cost over 231 mixtures of prices** ([program](../../experiments/astra_25dec/carry_map.py), exploratory; all names tried, units fitted by a grid search that can miss a slightly better fit). Astra's pair: loss 0. Unrelated random fields ([output](../../results/ASTRA_25DEC_own/carry_map.txt), [five methods, second model](../../results/ASTRA_25DEC_own/carry_map_trade5.txt); not reviewed):
|winning methods|unrelated pairs|loss at most 5% everywhere|at most 10%|typical largest loss|
|---|---|---|---|---|
|3|650, three cost models|.5% to 6.8%|2.5% to 15%|35% to 229%|
|4|150, one model|0|1.3%|55%|
|5|180, two models|0|0 to .8%|62% to 154%|

*Reading:* none of 150 pairs with four and none of 180 with five winning methods stayed within 5%. That only says the chance is below about 2% (for the second model with five methods, 0 of 60, below about 5%). With three methods up to 7% pass by chance, so agreement there is weak evidence. **A trap this shows:** in 94 to 100% of these unrelated pairs (on the grid; 77 to 100% at every price) the borrowed map still beats the best single method, only because names and units were fitted. "Better than one fixed method" is therefore no sign of shared structure. *Forecasts:* over 10% of pairs within 5% loss at three winners (.6) no; under 2% at five (.55) yes.

### Correction, 25 December, 07:24: the table above holds on 231 prices only
Astra built two tables whose winners agree at all 231 prices, while the borrowed method costs 100 times the cheapest one when only work is charged. *Right, computed three times.* The largest loss of a borrowed map always sits in a corner of one of its regions, so it can be computed exactly, for every price (proved by Astra and the second agent, for positive costs).
**All 980 pairs again, exactly** (same pairs, same names; [outputs](../../results/ASTRA_25DEC2/), program `exact_loss.py`: its functions were checked on 400 random pairs, the recount itself was not repeated by anyone):
|winning methods|loss at most 5%: 231 prices, as published|every price, same units|every price, units fitted again|typical largest loss: published|every price, fitted again|
|---|---|---|---|---|---|
|3 (650 pairs, three cost models)|.5% to 6.8%|0 to .4%|0 to 1.6%|35% to 229%|62% to 359%|
|4 (150, one model)|0|0|0|55%|99%|
|5 (180, two models)|0|0|0|62% to 154%|124% to 198%|

The fit searches locally and keeps the names of the first fit, so its shares are lower bounds.
**How bad can the grid be?** Agreement at all 231 prices guarantees almost nothing: the second agent built a pair that agrees at all of them (W = 8), where the borrowed method costs 8.7 million times the cheapest *inside* the price range. The proved limit is e^(2W), 8.9 million. That pair is built, not typical: for ordinary random tables that agree on the grid, the largest extra cost in the range is 2 to 3% in the median and up to 29%.
**Withdrawn:** my first check said Astra's example loses nothing inside the range of the 231 prices. I had tested a smaller range (prices up to e^(W/2) apart, the grid reaches e^W). In the true range it loses .004%, .22% and 11.5% for W = 8, 12, 16.
**For later:** never compare maps on a grid; use the corners.
