# Is there a stock of at least 20 different methods, made by others? (Gate K3, 25 December 2026, rule fixed before the count)
*Why: five fields made or listed by us held fewer than 20 different methods ([WIPE, section 7](WIPE.md)). A stock collected by others over decades need not be small. The floor of 20 for the wipe test stays as it is.*
**Stock:** the methods for solving ordinary differential equations in the algebra package SymPy 1.14, already installed here (no download). An equation asks for an unknown function y(x), for example y' = x y. SymPy names 30 methods; most of them change variables until a simpler known type appears. Its test file holds about 300 example equations, written by its authors for their own tests, not for us.
**Prior art here:** none for differential equations; SymPy was used only to check formulas.

**Rule.** For every example SymPy says which methods fit (`classify_ode`).
1. Left out: the three power-series methods (no exact solution) and `lie_group` (listed for every equation of first order, so "fits" says nothing there).
2. The three variants for homogeneous equations are one method. Variants ending in `_Integral` count as the method itself.
3. **N = size of the largest set of methods in which each has an example that no other method of the set fits.** Exact maximum over all sets.
4. An example that takes longer than 20 seconds is skipped and counted.

**Pass:** N at least 20. Then, and only then, a design for the wipe test in this field is written; the next question would be whether a search can build such methods from smaller parts. **Fail:** the stock is dropped. **Controls:** (a) a copy of one method under another name must not raise N; (b) an invented method with an example of its own must raise N by 1.
**Forecast:** N at least 20 (.3). I expect about 17.
*If it fails,* one more stock may be counted by the same rule, the integration rules of the same package. After that this way of looking is closed.

**Result, 05:00: fail, N = 17** ([matrix](../../results/STOCKS/ode_matrix.txt), [count](../../results/STOCKS/ode_count.txt); both controls right, 315 examples, none skipped; [reviewed](../reviews/REVIEW_SAME_MAP_STOCKS_LIFT.md): number and stop confirmed, wording corrected). 24 methods remain after merging. ~~Seven more fall away because every example they fit is also covered by others.~~ Seven more do not fit into one set: three never do, the others exclude each other. *Forecast: N at least 20 (.3) did not come true; "about 17" was right.*
**The stock is dropped and the floor stays at 20,** although 17 is close ~~and is the most any field has given us~~.
**The second stock is not counted.** 42 of 54 integration rules in SymPy are table entries, ~~that name a new function~~ 13 of them name a special function ("the integral of e^(-x²) is called erf"). They would probably pass 20, but they are products, not ways of finding, so a pass would say nothing about the owner's question. *Decided after the first count and without counting; by the same reason three methods would fall here too (N = 14). Only 12 rules are not table entries, so 20 ways are out of reach there (review).* This way of looking is closed.
*What it says beyond the rule:* ~~even a collection made by others over a long time shrinks to 17 methods once every method must have a problem of its own.~~ on these 315 examples 17 methods remain; two more ordinary equations give 19, all 24 tried by the reviewer still 19. ("Fits" is SymPy's own first check, not a finished solution. More examples could raise N.)
