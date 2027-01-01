# PROPOSE2: reading, corrected after [review](../../research/reviews/REVIEW_PROPOSE2.md) (31 December 2026)
**Gate not passed; the full test is not run.** Question: learning to discover (H2). Registration: [PROPOSE2.md](../../research/preregistrations/PROPOSE2.md). Raw: [check.log](check.log), `check.npy`.

**In one line:** on 120 fresh worlds a network trained on 1,200 other worlds, training and thinking free, cost 1.02 [1.00, 1.05] of an untrained rule; at most .85 was asked.

|summed bill to 95%, fresh worlds 1000-1119|of S|
|---|---|
|**S**, the best of about 250 untrained rules tried in the second hunt|1|
|**T**, trained learner|**1.021** [.996, 1.046]|
|rule 1, the plainly simple one|1.058 [1.031, 1.094]|
|the earlier S (first hunt)|1.340 [1.271, 1.427]|
|random order within a length|3.77 [3.41, 4.21]|
|S without the terms that turned out useless (hindsight)|.661 [.624, .695]|

T costs .964 [.927, .996] of rule 1. ~~In the typical world T is a little cheaper than S.~~ In the typical world no difference shows (.976 [.93, 1.03]; cheaper in 66 of 120).

**The untrained rule in words** ([note](rules/NOTE3.md)): always take the term with the highest *success of its sort so far x what a law about it could still explain / what it still costs to work out*. A three-letter term waits until some other term agrees with it whenever two of its letters are put equal. S adds finer sorts and a dry-spell clause, with three constants set by hand.

**What it says (interpretation)**
- ~~Here a well-fed learner found nothing worth having beyond a rule that can be written down.~~ This learner, which did not see three things the rule uses, came out level with the rule. Given them, a further-trained copy cost **.961 [.935, .989]** of the rule on practice worlds (review; one training, not confirmed on fresh worlds): something, but far from the 15% asked.
- ~~So a test of learning to propose in these worlds would show little, whichever way it came out.~~ We do not run the full test: the gain we could show with this kind of learner is likely to be small.
- Hand-found traits and training add up: together they beat either alone (review, practice). If this is taken up again, that is what to register, on fresh worlds, with an expected gain of about 4%.
- The rival decided it. Against the simple rule of the first hunt the same learner reached .762 [.710, .807] and would have passed.
- The learner found the room first; drawing level took a second hunt of 247 trials with its logs in hand, so it was of use as a pointer. That is an observation about how we worked, not a tested claim.
- S learns a little inside each world: it counts successes. Without the counts rule 1 costs 1.037 [1.023, 1.051], S 1.082 [1.056, 1.111] ([counts.log](counts.log), practice worlds, after the gate).

**What it does not say.** Not that nothing is left: a third of S's bill goes to terms that prove useless, and nobody has shown whether they can be told beforehand. Not that a larger or otherwise trained network finds nothing: this is one network, one training run. Nothing about links between topics, or about worlds where structure recurs from one world to the next.

**Faults of mine on the way:** the drawers charged two-letter terms too much; the first learner was denied a trait the rule used, **and so was the final one: when S was replaced, T was not given S's new traits** (sign, still open, full work left); the second had a trait divided by the true number of connections (replaced; .773 became .770 on practice). S is longer than the two sentences the gate allowed; with rule 1 as S the gate fails as well. The floor promised in the registration (told the best laws) was not computed for the check worlds. Three-letter terms are still charged m³ for their parts without z, and slightly too little when settled early; with both mended T/S is 1.006 [.978, 1.038] on practice, so the verdict stays.

**Added 1 January 2027** ([FREETHOUGHT](../../experiments/FREETHOUGHT/NOTE.md)): "thinking free" was not taken at its word here. Reading the three tables costs about .011 of S's bill~~, and everything else follows by thinking~~; that gives knowledge, not checked connections: with everything known the bill is still at least .151 of S, and .602 with the best order found ([review](../../research/reviews/REVIEW_FREETHOUGHT.md)). Choosers were not allowed to read values here. T is therefore no upper limit for a learner with free thought.
