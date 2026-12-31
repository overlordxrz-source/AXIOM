# NEXTQ: is "what to ask next" decided by the same thing in every field? (31 December 2026)
**Status:** registered run finished, **before review**. [Registration](../../research/preregistrations/NEXTQ.md) (fc9d277e), [output](test.log), all single problems in test.json. The follow-up below is [exploratory](lead.log).
**Answers:** a part of the second half of the Vagalinski Conjecture, for one kind of problem: finding something out by yes/no questions, average number counted, best way known exactly.

## Result by the rules fixed beforehand
|claim|came out|verdict|
|---|---|---|
|C1: one short measure (how often the answer decides + how much uncertainty it takes away) gets at least .80 of the avoidable, in at least 8 of 10 new fields|9 of 10 (.89 to 1.00; diagnosis .74)|**holds**|
|C2: a chooser trained on seven *other* fields beats the best simple measure in at least 8 of 10, mean extra at most 2/3 of it|9 of 10; .40|**holds**|
|C3: it reaches at least .75 of what training on the field itself gains|.71|**fails**|
|C4: how much of its gain comes from training on *no field* (rules by lot)|.74|**both** (.75 or more would have been "general law")|

Mean extra price over the best way, ten fields: asking by lot 39.8%, one list made at the start 10.8%, best simple measure of each field 1.17%, chooser from no field .65%, from far fields .47%, from the field itself .18%. Control (losses dealt by lot): 145%, as it should be. Measure taken from only 30 sampled worlds: 4.1% (20 problems a field).
**So the registered pattern for "support for VC's second half" is not met** (C3 failed, C4 is not at most .25). Neither is the one for "a general law only".

## Follow-up, exploratory (new problems, three training seeds; forecast in the [program](../../experiments/NEXTQ/lead.py) before it ran)
- **C3 fails whatever the seed:** .68, .62, .62. Most of the gap is one field, *diagnosis* (3.1% against .6%), where only a few combinations of answers can occur.
- C4 by seed: .66, .75, .79.
- **Which shared property makes the difference?** In four new fields (board, percolation, machine, jobs) one more yes can never hurt. There, a chooser trained on rules by lot *with only that property*, from no field, has .13% extra; far fields .17%, rules by lot without it .46%, the field itself .11%, best simple measure .24%. In the six others it is worse than plain rules by lot (1.19% against .81%). Both forecasts came true (65%, 80%). Mixing both kinds of rules half and half does not give both benefits (.42% and .87%).

## My reading
1. In this kind of problem the best next question is *nearly* decided by one short description that is the same in every field tried. It needs no knowledge of the field. This was half known: asking the most influential question first is a studied method with known bad cases.
2. The rest splits: about three quarters is a general law of asking that rules from no field teach as well; a part hangs on structure that some fields share and others lack; a part belongs to the field.
3. For the part shared by some fields we can name the structure: "one more yes never hurts". It is not the field that matters but this property, and the wrong property costs.
4. **Small sums:** all this happens within 1 or 2% of the price. The big step, from 40% to about 1%, needs no learning.
*Supplied by us:* the common table for every field, the nine traits, the fields. The traits are computed from the full table, which costs far more than it saves. **Nothing here finds the common form by itself; that is the hard part of the conjecture, and it is untouched.**

## Forecasts
C1 75%: yes. C2 70%: yes. C3 75%: **no**. C4 between: 40%, came so. Worst field for the sum signposts or automaton 50%: no, diagnosis. Means (30, 2.5, .9, .6, 1.1): came 39.8, 1.4, .47, .18, .65.
