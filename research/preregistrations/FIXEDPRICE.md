# FIXEDPRICE · no rewriting at all: when does the best way to ask depend on the price? Statements fixed 1 January 2027, before any Lean proof
**Question (VC, first half):** where exactly does PRICERULE stop? With every renaming allowed one idea wins at every price. Here nothing may be renamed.

**Nearest tried:** [PRICERULE](PRICERULE.md), different now: no representation may be chosen, and the two statements mark the border by number of things. Also near: VIEWPRICE (xor views, counted, not proved; change first at five things); LEANVIEWS (average price, every renaming); LEANALIKE (one idea, every renaming); ONEIDEA (fixed representation, unequal prices of things, average only); BESTVIEWS (xor views, average price); MINIMAL_VIEW (what a view must keep); LEANBALANCE (weights and closed walks); CHART (a domain requirement); INTERACT (groups of questions); FORETELL (prices from the look); ONEVIEW (two questions, one view); METHODS (one fixed price); FREETHOUGHT (the price of thinking); PRICING (closed: translations between problems; none here); PROPERTY_IN_MADE_WORLDS, OWNPROP (closed: a learner; none here); FINDMAP (closed: a translation; none here); SEVERAL_FORMS (closed: inside a network); LOST1, HOLE1 (closed: language models; none here); WINNER (papers); WIPE_TEST (closed: nothing is erased); F010_PAPER (no).

## The two statements ([FixedSpec.lean](../../formal/VC/views/FixedSpec.lean))
1. **PriceMattersAtFour:** there is a yes/no question on four yes/no things and two strictly rising prices with no best way in common.
2. **OneWayUpToThree:** for every question on three things or fewer, one way is best for every rising price.

**Seen beforehand** (count, [look.py](../../experiments/FIXEDPRICE/look.py)): n = 3: 0 of 256 questions without a way for all prices; n = 4: 7,920 of 65,536. The example is the question that is true in the worlds 2, 3, 5 and 8.
**Held as proved only if** the checker of formal/VC accepts both with the three standard axioms, the replay agrees, and wrong versions are refused ("three" replaced by "four" in 2; only one price in 1). If only one is proved, only that one is claimed.
**Forecasts:** 1 proved .95, 2 proved .8.
**Not claimed:** novelty; anything about shared structure, other numbers of things, or how much is lost.

**Outcome (1 January 2027):** both proved, [reviewed](../reviews/REVIEW_FIXEDPRICE.md), stands with caveats; the effect is small. [Result](../../formal/VC/README.md).
