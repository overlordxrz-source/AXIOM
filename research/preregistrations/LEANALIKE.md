# LEANALIKE · in Lean: all cheapest representations are one idea, if every renaming counts. Statement fixed 1 January 2027, before any proof
**Question (VC, first half: any problem has N best ways to be represented):** the open question LEAN_BEST_VIEWS_ALIKE. [Theorem 2](BESTVIEWS.md) says D = 1; the [review](../reviews/REVIEW_BESTVIEWS.md) found that this needs "same idea" to allow every renaming of the worlds that keeps the question, and the proof on paper is three lines.

**Nearest tried:** [LEANVIEWS](../../formal/VC/README.md), different now: it proved the *price*, not that the cheapest representations are alike. **Also near:** [BESTVIEWS](BESTVIEWS.md) (paper proof and counts; with xor views only, there often are several ideas). INTERACT, MINIMAL_VIEW, FORETELL, METHODS, EXIST_PAY (prices of groups of questions, least information in a view: other statements). FINDMAP, PRICING (closed: finding or pricing a translation between problems; nothing is searched or priced here). PROPERTY_IN_MADE_WORLDS, OWNPROP2, SEVERAL_FORMS, HOLE1, WIPE_TEST (closed: learners and networks; there is none here). CHART (another theorem, same checker habits). [ONEIDEA](../foundations/H1/ONE_IDEA.md) (best ways to ask when the questions are fixed; here the representation is chosen).

**Statements:** [AlikeSpec.lean](../../formal/VC/views/AlikeSpec.lean), on top of the frozen [Spec.lean](../../formal/VC/views/Spec.lean).
- **AllBestAlike:** two cheapest representations of a question always differ only by a turn (order of the things, yes and no of single things swapped) and a renaming of the worlds that keeps every answer. Stricter than the note: swapping the *whole* answer is not allowed.
- **AlikeIsBest:** what is the same idea as a cheapest one is a cheapest one.
- **BestExists, NotAllAlike:** guards. A cheapest one always exists; some other representation is not alike.

**Counts as done:** all four proved from these very statements, only Lean's three standard axioms, replay by Lean's separate checker, wrong versions refused, fresh review. If a statement turns out false or badly put, that is said and the old one stays visible.
**Forecasts:** proved tonight .8; a statement must be changed .1.
**Not claimed:** nothing about xor views (there D is often above 1), about finding the best representation, or about structure shared by fields. With every renaming allowed the theorem says that the question's structure does *not* matter: it is a boundary of VC's first half, not support for the second.
