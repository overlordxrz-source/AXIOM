# Draft: a first, coarse look for a LARGE gain (about 75 sets)
*26 December 2026, 00:10. A draft, not registered, not reviewed, nothing may be run from it. It stands beside the five tests of the [assessment](ASSESSMENT.md) and changes none of them.*

**Question.** Does a far relative, handed over, help a solver *a lot*, by about 20 of 100 problems? T1 asks the same for 5 to 7 and needs about 630 to 1,150 sets, which nobody has. "A lot" is my reading of the owner's picture of HRLR (a problem seen in the form in which it is easiest); the owner has never named a size.

**Rule.** Arms and *pass* word for word as in T1. One problem per kind, four answers per problem and arm. Added: **large gain ruled out** = neither pass nor open pass, and for each of package, far relative and dictionary the upper end of its lead over the best of nothing, random and false (highest mean in the run) lies below 15. Everything else: undecided.

**What it can do** ([program](../../../results/HRLR_MATERIAL/sets/large/ruled_out.py), [output](../../../results/HRLR_MATERIAL/sets/large/ruled_out.txt); 75 sets, solver alone solves 45 of 100; range over the three worlds of the [checker](../../reviews/REVIEW_T1_SETS.md)):
|true lead of the package|passes|"15 or more is ruled out"|
|---|---|---|
|0|.2%|96 to 99%|
|5|3 to 4%|78 to 87%|
|7|7 to 10%|62 to 72%|
|10|19 to 29%|35 to 40%|
|15|52 to 67%|5% (wrongly)|
|20|81 to 91%|.3%|

So it can say yes *and* no about a large gain. It cannot say no about a small one: "ruled out" is not T1's stop.
**Assumed, not measured:** every text has its own luck with single problems; the control package, the far relative alone and the dictionary keep .4 of the lead; the near relative is worth 5 more than the package, at least 10; leads differ between kinds by 10 points, or by half the lead if that is more; random and false examples are worth nothing.

**Not T1's first step.** T1 begins with 60 kinds and reads only the *width* there, never the lead. This look reads the lead. So its sets may not be used again in T1, or a stricter limit for both must be fixed before the first one.
**Odds for a true lead of 20:** .07; .12 for problems the solver rarely solves alone (to be picked by a separate trial). That would be more than the best *near* result found: 15.7 points over random examples for a very small model, 8.1 for a large one. In another study good examples made the solver worse (43.3 to 37.7) until it was trained to use them ([assessment](ASSESSMENT.md), "Why the near relative is a must").
**Missing:** the sets, a solver good enough to use examples, the owner's yes to run one, a fresh check of this rule.

**Added 26 December, 07:14.** (1) About ~~94~~ 91 different sourced links can be had, range 74 to 110, most of them exact only under an idealisation, which each set must state ([KNOWN1](../../preregistrations/KNOWN1.md)), so 75 sets are within reach. (2) The one bare problem tried was solved without help in 10 of 10 ([BARE1](../../preregistrations/BARE1.md)); the 45 of 100 assumed here must first be made true, problem by problem. (3) The links were named from memory by Claude agents; a Claude solver probably knows them. Before registration this needs an answer: a solver that does not, or an arm that measures it.
**07:49:** (3) is measured: Haiku names 40% of the partners itself ([RECALL1](../../preregistrations/RECALL1.md)); at most about 57 links can be new to it. With these links this draft can only ask whether a *reminder* helps. Making problems larger did not give the wanted difficulty ([HARD1](../../preregistrations/HARD1.md)).
