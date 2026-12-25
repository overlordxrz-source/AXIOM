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
