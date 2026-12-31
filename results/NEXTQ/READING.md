# NEXTQ: is "what to ask next" decided by the same thing in every field? (31 December 2026)
**Status:** registered run finished and [reviewed](../../research/reviews/REVIEW_NEXTQ.md): numbers and registered verdicts stand, the reading was corrected (old words struck through). [Registration](../../research/preregistrations/NEXTQ.md) (fc9d277e), [output](test.log), all single problems in test.json. The follow-up below is [exploratory](lead.log).
**Answers:** a part of the second half of the Vagalinski Conjecture, for one kind of problem: finding something out by yes/no questions, average number counted, best way known exactly.

## Result by the rules fixed beforehand
|claim|came out|verdict|
|---|---|---|
|C1: one short measure (how often the answer decides + how much uncertainty it takes away) gets at least .80 of the avoidable, in at least 8 of 10 new fields|9 of 10 (.89 to 1.00; diagnosis .74)|**holds**|
|C2: a chooser trained on seven *other* fields beats the best simple measure in at least 8 of 10, mean extra at most 2/3 of it|9 of 10; .40|**holds**|
|C3: it reaches at least .75 of what training on the field itself gains|.71|**fails**|
|C4: how much of its gain comes from training on *no field* (rules by lot)|.745 (the log rounds to .75)|**both** (.75 or more would have been "general law")|

Mean extra price over the best way, ten fields: asking by lot 39.8%, a list made at the start, with questions that decide nothing in the present state put last, 10.8% (a truly fixed order: 18.0%), best simple measure of each field 1.17%, chooser from no field .65%, from far fields .47%, from the field itself .18%. Control (losses dealt by lot): 145%, as it should be. Sum taken from 30 worlds drawn afresh in every state: 4.1% (20 problems a field; the full sum on the same ones 1.3%).
**A rule without learning** (ask what is cheapest if one goes on by the sum) **has .13% on the same problems, less than the chooser trained on the field itself (.18%).** Found by the review; a known method (rollout). Here it costs as much computing as the exact answer.
**How sure:** with fields and problems redrawn, C2 holds in 72%, C3 in 42%; C4 runs from below 0 to above 1. Without diagnosis C3 would be .87. Information gain alone meets C1 in 10 of 10. Draws with nearly always the same result were thrown away, which was not registered.
**So the registered pattern for "support for VC's second half" is not met** (C3 failed, C4 is not at most .25). Neither is the one for "a general law only".

## Follow-up, exploratory (new problems, three training seeds; forecast in the [program](../../experiments/NEXTQ/lead.py) before it ran)
- **C3 fails whatever the seed:** .68, .62, .62. Most of the gap is one field, *diagnosis* (3.1% against .6%), where only a few combinations of answers can occur.
- C4 by seed: .66, .75, .79.
- **Which shared property makes the difference?** In four new fields (board, percolation, machine, jobs) ~~one more yes can never hurt~~ **each question pulls one way only** (yes always helps or always hurts; the traits cannot tell which). There, a chooser trained on rules by lot *with only that property*, from no field, has .13% extra; far fields .17%, rules by lot without it .46%, the field itself .11%, best simple measure .24%. In the six others it is worse than plain rules by lot (1.19% against .81%). ~~Both forecasts came true.~~ Two of three forecasts came true (65%, 80%); the third, that C3 crosses .75 with the seed (50%), did not. Mixing both kinds of rules half and half does not give both benefits (.42% and .87%).

- **Control by the review:** the same groups by lot, but with questions pulling both ways, give .34% on the four fields against .10% for one way, in each of the four. On *fresh one-way rules from no field* there is no benefit.

## My reading, corrected
1. In this kind of problem the best next question is *nearly* decided by one short description that is the same in every field tried. ~~It needs no knowledge of the field.~~ It needs the full table of the problem, but no experience with the field. Information gain, the classic measure, does as well as our sum. This was half known: asking the most influential question first is a studied method with known bad cases.
2. ~~The rest splits: about three quarters is a general law of asking; a part hangs on structure that some fields share; a part belongs to the field.~~ How the rest splits between a general law and shared structure cannot be said from ten fields: the share .745 is an average of fields where training on no field does as well as training on far fields, and fields where it does worse than the simple measures. No learning is needed to get nearer to the best than any of our choosers.
3. ~~It is not the field that matters but this property.~~ For four fields we can name a shared property that decides which training helps: each question pulls one way. The property alone is not enough (see the control). Training only on it harms where it is absent. A second property, worlds that cannot occur, probably matters for diagnosis.
4. **Small sums:** all this happens within 1 or 2% of the price. The big step, from 40% to about 1%, needs no learning.
*Supplied by us:* the common table for every field, the nine traits, the fields. The traits are computed from the full table, which costs far more than it saves; two of the nine look two questions ahead. **Nothing here finds the common form by itself; that is the hard part of the conjecture, and it is untouched.** The pattern for support is not met; there is a small, real sign (about .2% of the price), found by us and not by a system.

## Could a system find the property itself? Stopped at the check for room (31 December, exploratory, not reviewed)
Before registering such a test: does it help if we simply *tell* the chooser the property? Same net, one extra number per problem, all 17 fields seen so far, each held out in turn, 20 new problems a field, two training seeds. [Program](../../experiments/NEXTQ/room2.py), [output](room2.log), [differences](room2_read.log). No forecast was committed for it; the rule to stop unless telling clearly beats telling nothing, a longer trained net and a random number was set before the numbers were read, but only in the working notes.

|held-out fields|told nothing|same, wider and longer|told: share of questions pulling one way|told also: possible worlds, number of results|random number|
|---|---|---|---|---|---|
|all 17|.432%|.408%|.436%|.463%|.455%|
|9 whose questions always pull one way|.147|.132|.101|.113|.156|
|8 others|.754|.719|.814|.856|.791|

- **No room on average:** told minus nothing +.004 points (95% from -.045 to +.051, fields redrawn). A system that found the property perfectly by itself would gain nothing measurable here, so a test of finding it could not succeed or fail for the right reason. **Not registered, not run.**
- Where the property holds, telling it helps a little (-.046 points, -.101 to -.008), mostly in two fields (machine, jobs); where it does not hold, it seems to harm (+.060, -.009 to +.124). This split was looked at after the result.
- **What this does not say:** nothing on whether a system can find such a property. Only one way of telling was tried (an extra input). The reason is the kind of problem: one unlearned measure already comes within 1 or 2% of the best way, so little is left for any structure to decide.
- **What a fair test needs:** problems where the best way in one hidden class is a bad way in another, by a large factor, and where telling the class demonstrably closes that gap. Check that first.

## Forecasts
C1 75%: yes. C2 70%: yes. C3 75%: **no**. C4 between: 40%, came so. Worst field for the sum signposts or automaton 50%: no, diagnosis. Means (30, 2.5, .9, .6, 1.1): came 39.8, 1.4, .47, .18, .65.

## Known before (from the review; abstracts only)
Greedy asking by influence, bounds and bad cases, better for one-way rules ([Blanc, Lange, Tan](https://arxiv.org/abs/1911.07375)); near-best greedy asking ([Golovin, Krause](https://arxiv.org/abs/1003.3967)); a net trained on good trees of many data sets that carries over ([MetaTree](https://arxiv.org/abs/2402.03774)).
