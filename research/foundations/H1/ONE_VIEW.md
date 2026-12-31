# Can two questions share one best representation, and does being built alike help? (31 December 2026)
**Status:** counted by the rules of the [registration](../../preregistrations/ONEVIEW.md) (27395546). Not yet reviewed. [Program](../../../experiments/ONEVIEW/share.py), outputs [four](../../../results/ONEVIEW/four.log), [five](../../../results/ONEVIEW/five.log).
**Answers:** a small piece of both halves of VC, for yes/no questions about the same n yes/no things and views made of n independent xors ([BEST_VIEWS](BEST_VIEWS.md)). Not HRLR.

**Lemma 1** (proof in the registration): over all questions g of one build, the mean number of best views g has in common with f is N(f)·N(g)/V, the same for f's own build as for any other with equally many best views. **Remark 2:** if the map between two twins is known, the best view of one gives that of the other without search.

## Result by the rules (n = 5, 300 questions by lot)
|pair|a best view in common|extra price of sharing one view|
|---|---|---|
|two questions by lot|**.287** [.237, .337]|2.3%|
|twins (same build, placed by lot)|.310 [.260, .363]|2.5%|
|controls (other build, about as many best views)|.270 [.220, .320]|2.6%|

- **"One view usually serves both": fails** (.287, more than .5 needed).
- **"Same build does not help": holds.** Twins minus controls +.040 [−.013, +.093], inside ±.10.
- n = 4, all pairs, exact: .737 have a best view in common, extra price 1.6%. Lemma 1 holds in all 289 pairs of kinds. Single kinds go both ways: for 33598 twins always share (nearest other kind .933), for 33086 they do so less often (.752 against .933).

## Reading
1. The best representation belongs to the single question, not to the things it is about: two questions about the same five things mostly want different ones. Settling for one costs little here, though, 2 to 3% more questions.
2. Being built alike is not worth anything by itself for *sharing* a view. Its worth is in the translation: whoever knows how one question maps to the other gets the best view for nothing. In the terms of VC's second half: the same structure fixes the same best way only *up to translation*, and finding the translation is the work that is left.
3. That kinds have the same best price and the same number of best views is built in by how we define them; it is no evidence for VC.

## Forecasts
By lot .30, came .287. Rule 1 to hold 20%: no. Twins minus controls +.02, came +.04; "does not help" 75%: yes. Extra price .02, came .023. All pairs n = 4 .85, came .737. Lemma in the program 97%: yes.

*Supplied by us:* the sort of view, equal prices, builds by affine maps. *Not covered:* asking both questions together (shared answers), what finding the translation costs, unequal prices, more things.
