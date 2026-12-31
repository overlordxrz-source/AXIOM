# ONEVIEW: can two questions share one best representation, and does being built alike help? (31 December 2026)
**Asks:** Vagalinski Conjecture, both halves, for one small world: two questions about the *same* things; "shared structure decides which ways are best" is tested as "do two questions of the same build share a best view?". Also question 4 of 28 December (questions that become easier together) as far as the choice of representation goes. Not HRLR.
Nearest tried: [BESTVIEWS](../foundations/H1/BEST_VIEWS.md), different now: one question at a time there, two here. [SHARED_WORK](../foundations/H1/SHARED_WORK.md), INTERACT, DETOUR: how much *asking* two questions share when what can be asked is fixed; here the view is chosen and the sharing is of the view, prices are added, no work is shared. [SAME_MAP, METHODS](../foundations/H1/FACTS_AND_METHODS.md): twins under a known renaming cost the same.
**Published nearby:** not searched beyond BESTVIEWS; the lemma is a standard averaging argument, no priority claimed.

## Setting
Views, prices, best views, kinds: as in BESTVIEWS (a view = n independent xors; kinds = questions equal up to an affine map of the worlds, f and not-f together). N(f) = number of best views of f, V = number of views. **Twin** of f: f after an affine map. **Extra price of sharing** = least price(f) + price(g) in one view for both, minus the two least prices, as a share of these.

## Proved beforehand
**Lemma 1 (build alone says nothing on average).** Fix f and a kind K. Over all g in K the mean number of best views common to f and g is exactly N(f)·N(K)/V, whether K is the kind of f or not.
*Proof.* Take g = h∘S, h fixed in K, S an affine map by lot: every g in K comes equally often. The best views of g are those of h carried over by the linear part of S. The linear maps reach every view from every view equally often, so a given best view of h lands on a best view of f with chance N(f)/V. Add over the N(K) best views of h. ∎
**Remark 2 (what kinship does give).** If the map S between twins is *known*, the best view of one is had from the other by S, without any search. So same build is worth something through the translation, not through a view in common.
The lemma is about the mean *number*; whether *at least one* is common can still differ. That is counted.

## Count
[Program](../../experiments/ONEVIEW/share.py). **n = 4:** all pairs, exact. **n = 5:** 300 questions f by lot; for each a twin by lot, a *control* (among 1,200 further questions by lot, one that differs from f in best price, N or price table, with N nearest to that of f), and a question by lot. Intervals: 4,000 redraws of the 300.
Seen before this registration: n = 3 in full (.986 of pairs share a best view). Nothing for 4 or 5.

## Rules, fixed now (n = 5)
- **"One view usually serves both"** holds if more than half of the pairs by lot have a best view in common.
- **"Same build helps"** holds if twins have one in common at least .10 more often than controls, 95% interval above 0. **"Same build does not help"** if the whole interval lies within ±.10. Otherwise undecided.
- If Lemma 1 fails in any pair of kinds for n = 4, nothing counts until the fault is named.

## Forecasts
|what|forecast|
|---|---|
|pairs by lot with a common best view, n = 5|.30; rule holds 20%|
|twins minus controls, n = 5|+.02; helps 7%, does not help 75%|
|extra price of sharing, by lot, n = 5|.02|
|all pairs, n = 4: common best view|.85|
|Lemma 1 holds in the program for all pairs of kinds, n = 4|97%|
