# VIEWPRICE · when rewritings are limited, when does the price change the best way? Registered 1 January 2027, before the count for five things
**Question (VC, first half: a definite number of best ways; and what decides them):** the open question PRICE_IN_LIMITED_VIEWS. With every renaming allowed one idea wins for all prices (PRICERULE, in Lean). With xor views only, the reviewer found questions on five things where it does not. How common is that, and does the question's build decide it, or only how many worlds say yes?

**Nearest tried:** [PRICERULE](PRICERULE.md), different now: limited views, and an exact count instead of 38 sampled kinds and six prices.

Also near: BESTVIEWS (same views and kinds, average price only); LEANALIKE (every renaming allowed); LEANVIEWS (average price, every renaming); ONEVIEW (two questions sharing a view; here one question, two prices); ONEIDEA (fixed representation); MINIMAL_VIEW (what a view must keep); FORETELL (prices from the look); INTERACT (groups of questions); METHODS (one fixed price); PRICING (closed: translations between problems; none here); PROPERTY_IN_MADE_WORLDS (closed: a learner; none here); OWNPROP (closed: a learner; none here); WINNER (papers; not here); HOLE1 (closed: language models; none here); FINDMAP (closed: finding a translation; no twin question and nothing is searched here).

## Set-up, frozen in this commit ([count.py](../../experiments/VIEWPRICE/count.py))
- The 188 kinds of question on five yes/no things that need all five in every view; all 83,328 xor views of each. Exact, no sampling.
- A rising price adds up the worlds still undecided after each number of questions, with weights of 0 or more. **Champion:** one way in one view has the fewest undecided after *every* number of questions; then it is best for every rising price. Decided exactly. **Clash:** no view is best for all of 17 strict prices; that proves that the best view changes with the price (a clash the 17 miss is possible, so the number is a lower bound).

|| claim | needed |
|---|---|---|
|V1|one best way for all prices is the usual case|champion in more than half of the 188 kinds|
|V2|but the price really matters now and then|clash in at least 5% of them|
|V3|the build decides, not only the number of yes worlds|among the numbers of yes worlds with at least 5 kinds, more than half have kinds with and kinds without a champion|

**Checks:** least average price equal to BESTVIEWS for every kind (else stop). A kind with a champion may not show a clash.
**Seen:** n = 3 and 4: champion in all 5 and 17 kinds. Reviewer of PRICERULE: 4 clashes in 38 sampled kinds of n = 5, 6 more in which the best sets differ. 180 of the 188 stay above the comb's price, so PRICERULE's proof covers only 8.
**Forecasts:** V1 .7 (about 130 of 188), V2 .8, V3 .85.
**Also shown, no rule:** the same weighted by how common a kind is among questions by lot; champions against the gap to the comb.

## Limits known beforehand
Five things, xor views, all worlds equal, the answer yes or no. "The build decides" here only means: more than the number of yes worlds; *which* build is not named. Nothing about shared structure between fields.
