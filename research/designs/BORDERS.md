# Same map of borders? (Vagalinski line, on paper, 25 December 2026)
*My conjecture of 24 December ([assessment](../assessments/2026-12-24_SMALLEST_SUFFICIENT_STRUCTURE.md)): different problems share not the best strategy but the map that says which strategy is cheapest at which prices. Before comparing two problems: **how much would agreement mean?***

## 1. Setting
k strategies, each with three costs (work, memory, waiting). Bill = the three costs times their prices. The map is the triangle of all price mixtures, divided into the regions in which each strategy is cheapest. Strategies that never win are left out.
Two ways to say "same map":
- **Same shape:** after renaming strategies and resources, the same regions touch each other and the same strategies win along each side of the triangle.
- **Same map exactly:** after a change of units (price of each resource multiplied by a constant), the borders lie on each other.

## 2. How much does "same shape" mean? (rule fixed before the run)
Random cost tables without anything in common (logarithms of costs normally distributed, independent). How often do two of them have the same shape, given the same number of winning strategies?
**Stop rule:** our made world has three winners. If two unrelated tables with three winners agree in shape in 5% of pairs or more, agreement in shape is no evidence there, and no comparison of two problems by shape is made with three winners.
**Forecasts:** stop (.9); with six winners below 1% (.6).

**Result: stop** ([output](../../results/BORDERS/shape.txt), both forecasts met, controls passed, not reviewed). With three winners two unrelated tables agree in shape in 28% of pairs, with two always. Six winners bring it to .9%, seven to .2%. *Holds for independent, normally spread logarithms of costs; other spreads were not tried.* So shape can only count as evidence with about six or more winning strategies; we have three.
