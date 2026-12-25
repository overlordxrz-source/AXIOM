# Same map of borders? (Vagalinski line, on paper, 25 December 2026)
*Reviewed by a fresh agent on 25 December ([review](../reviews/REVIEW_BORDERS_LAWS.md)): numbers and stop confirmed, wording corrected below.*
*My conjecture of 24 December ([assessment](../assessments/2026-12-24_SMALLEST_SUFFICIENT_STRUCTURE.md)): different problems share not the best strategy but the map that says which strategy is cheapest at which prices. Before comparing two problems: **how much would agreement mean?***

## 1. Setting
k strategies, each with three costs (work, memory, waiting). Bill = the three costs times their prices. The map is the triangle of all price mixtures, divided into the regions in which each strategy is cheapest. Strategies that never win are left out.
Two ways to say "same map":
- **Same shape:** after renaming strategies and resources, the same regions touch each other and the same strategies win along each side of the triangle.
- **Same map exactly:** after a change of units (price of each resource multiplied by a constant), the borders lie on each other.

## 2. How much does "same shape" mean? (rule fixed before the run)
Random cost tables without anything in common (logarithms of costs normally distributed, independent). How often do two of them have the same shape, given the same number of winning strategies?
**Stop rule:** our made world has three winners *(across problem sizes when only work is priced; its map over three prices was not computed)*. If two unrelated tables with three winners agree in shape in 5% of pairs or more, ~~agreement in shape is no evidence there~~ *agreement is weak evidence there: it can raise the odds at most about 3.6 times (review)*, and no comparison of two problems by shape is made with three winners.
**Forecasts:** stop (.9); with six winners below 1% (.6).

**Result: stop** ([output](../../results/BORDERS/shape.txt), both forecasts met, controls passed, ~~not reviewed~~ *reviewed*). With three winners two unrelated tables agree in shape in 28% of pairs, with two always. Six winners bring it to .9%, seven to .2%. ~~*Holds for independent, normally spread logarithms of costs; other spreads were not tried.*~~ *Review: three winners allow only four shapes, so chance agreement is at least 25% for any spread (proved); six winners give .5% to 3.3% over eight cost models. With the names of the resources kept fixed, three winners still agree in 9% to 19% and about five winners would do. "Same map exactly" was not tested.* So shape can only count as evidence with about six or more winning strategies; we have three. *Added 25 December, 04:55: this bar holds for shape only. ~~If the numbers are compared, three winners are enough~~ (withdrawn after review: unrelated maps still pass in .2% to 15% of pairs, [SAME_MAP](SAME_MAP.md)).*
