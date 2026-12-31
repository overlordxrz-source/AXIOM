# Can two questions share one best representation, and does being built alike help? (31 December 2026)
**Status:** counted by the rules of the [registration](../../preregistrations/ONEVIEW.md) (27395546). [Reviewed](../../reviews/REVIEW_ONEVIEW.md): counts and both rule outcomes stand, three places of the reading corrected (old words struck through). [Program](../../../experiments/ONEVIEW/share.py), outputs [four](../../../results/ONEVIEW/four.log), [five](../../../results/ONEVIEW/five.log).
**Answers:** ~~a small piece of both halves of VC~~ a small piece of the first half of VC; for the second half only an illustration, since "same build" is our definition; for yes/no questions about the same n yes/no things and views made of n independent xors ([BEST_VIEWS](BEST_VIEWS.md)). Not HRLR.

**Lemma 1** (proof in the registration): over all questions g of one build, the mean number of best views g has in common with f is N(f)·N(g)/V, the same for f's own build as for any other with equally many best views. So the chance of *at least one* is at most N(f)·N(g)/V (review); with fewer than 100 best views each (19% of questions) that is below .12. **Remark 2:** if the map between two twins is known, the best view of one gives that of the other without search.

## Result by the rules (n = 5, 300 questions by lot)
|pair|a best view in common|extra price of sharing one view|
|---|---|---|
|two questions by lot|**.287** [.237, .337]|2.3%|
|twins (same build, placed by lot)|.310 [.260, .363]|2.5%|
|controls (other build, about as many best views)|.270 [.220, .320]|2.6%|

- Larger recount by the review (all 205 kinds weighted by size, 6,000 placings): by lot .254, twins .291, controls .283; **twins minus controls +.008**.
- **"One view usually serves both": fails** (.287, more than .5 needed).
- **"Same build does not help": holds.** Twins minus controls +.040 [−.013, +.093], inside ±.10.
- n = 4, all pairs, exact: .737 have a best view in common, extra price 1.6%. Lemma 1 holds in all 289 pairs of kinds. ~~Single kinds go both ways: for 33598 twins always share (nearest other kind .933), for 33086 they do so less often (.752 against .933).~~ (Hung on the order of ties.) Single kinds go both ways; on average twins share *less* there (.710 against .765 for controls with nearest N). For n = 5 the gap is above +.10 for about 7% of questions and below −.10 for about 3% (review).

## Reading
1. ~~The best representation belongs to the single question, not to the things it is about: two questions about the same five things mostly want different ones. Settling for one costs little here, though, 2 to 3% more questions.~~ With five things two questions usually have no best view in common (about one pair in four does; with four things three in four). Sharing one costs 2 to 3% more on average, the two questions asked separately.
2. ~~Being built alike is not worth anything by itself for *sharing* a view. Its worth is in the translation: whoever knows how one question maps to the other gets the best view for nothing. In the terms of VC's second half: the same structure fixes the same best way only *up to translation*, and finding the translation is the work that is left.~~ On average being built alike adds almost nothing to the chance of a common best view beyond what the numbers of best views give; single kinds differ both ways. If the map *and* one question's best view are known, the other's follows without search. This holds by our definition of build and is no evidence for VC's second half. What finding the map costs was not measured.
3. That kinds have the same best price and the same number of best views is built in by how we define them; it is no evidence for VC, nor is the carrying over of best views.

## Forecasts
By lot .30, came .287. Rule 1 to hold 20%: no. Twins minus controls +.02, came +.04; "does not help" 75%: yes. Extra price .02, came .023. All pairs n = 4 .85, came .737, missed. Lemma in the program 97%: yes.

*Supplied by us:* the sort of view, equal prices, builds by affine maps. *Not covered:* asking both questions together (shared answers), what finding the translation costs, unequal prices, more things.
