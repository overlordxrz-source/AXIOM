# Two worlds examined, and what follows (23 December 2026, late evening)
*Exploratory. [Independently reviewed](../reviews/REVIEW_CARRIED_OVER.md) the same night, corrections in place. Follows [the design](../designs/CONSTRUCTING_KINDS.md) and its [review](../reviews/REVIEW_NEVER_AND_KINDS.md).*

**In short.** On the small machines a rule *we supplied*, using only the machine's own behaviour and no experience, builds most of the descriptions that plain search misses. ~~So experience has little room to add anything there.~~ (In machines opened, little room; in cost, much. And nobody has tested a system that *finds* such a rule itself.) The laws of one operation are *parked*, for a different reason: probably too few kinds, which nobody has counted.

> **Corrected the same night, four errors of mine.** (1) ~~Capability 3 is met without experience.~~ No: we supplied the rule, and by our own definition that does not count. (2) ~~K1 stops.~~ On the published figures K1 *passes*; K2 is undecided. (3) ~~Both worlds fail for the same reason.~~ They do not. (4) ~~No size limit was hit.~~ 85 of the 92 failures hit it. Baxter's theorem was also stated too broadly (section 4).

> **24 December: the small machines are closed for capabilities 3 and 4.** At equal cost random descriptions prove as many hard machines as the reaction rule with room for 200 classes (177 against 173 of 254; with room for 1,000 classes 187 against 208, [reading, section 2b](../../results/NEVER/READING_RUNGS.md)). Five of the 342 leftovers do stop; none was ever proved.

## 1. Small machines: the problem gives its description away (gate K0: stop)
**Method, no memory, no named kind:** two stretches of tape count as the same if the machine *reacts* to them alike: entered in any state, it leaves in the same state, and what it leaves behind is again alike, down to a small depth. One representative per class gives a finite description; the unchanged checker then says whether it proves anything. Code `react.cpp`, `k0.py`; figures [k0](../../results/NEVER/k0.txt), [k0b](../../results/NEVER/k0b.txt).

|on the 342 leftovers|proved|
|---|---|
|opened by repeated blocks, not by windows (110)|**81** (stop rule fixed before: 55; my forecast for that: 40%)|
|opened by neither human kind (32)|15|
|all|250. Together with both human kinds 325; 17 remain|
|sample of 2,500 ordinary hard machines (4 to 7 classes)|99.6%, mean 5,907 moves|

Checks: 0 of 172 stopping machines wrongly proved; a second checker, written differently, accepts all 75 proofs tried; none of the 15 stops within 20 million steps. ~~Descriptions have up to 198 classes, so no size limit was hit that search could have reached.~~ **The room for 200 classes did limit it:** in 85 of the 92 failures at least one description was too large ([k0c](../../results/NEVER/k0c.txt)), so 250 is a lower bound for this rule. The gate was announced as "a general compressor on the tape"; I ran this rule instead, as the forecast (#35) says. ~~Failures cost more than for blocks (mean 96,638 against 39,550 moves on the 110).~~ Wrong: the second figure left out the blocks' failures. On the same 142 machines the reactions cost 111,820 moves and prove 96, the blocks 242,177 and prove 110. **With more room** (checked with a second program, [k0d](../../results/NEVER/k0d.txt)): 258 of 342 with 255 classes, 288 with 1,000, **294** with 4,000 (of the 110: 84, 93, **96**); with both human kinds 13 remain. The recorded run was the first; no other settings were tried before it.

**Read carefully:**
- ~~This is a system constructing a description it was not given; capability 3 is met without experience.~~ The program builds descriptions nobody gave it, where plain search fails, with all costs charged. **But we supplied the rule** ("same reaction, same class") and the language (automata). By [definition (d)](../designs/CONSTRUCTING_KINDS.md) that is not capability 3. It plays two parts. For "does it beat known methods?" it is a strong **rival** without memory. For "did the system form such a rule itself?" it is the **told arm**, the comparison with being handed the answer. (Not an upper limit: on the 142 machines windows leave, blocks prove 110, this rule 96.) The rule is an old idea (Myhill and Nerode; bisimulation; from memory, not looked up), so nothing here is claimed as new.
- With both human kinds it leaves 17 machines (13 with more room). ~~This world is dropped for capability 3 as well, because too little is left.~~ **That counts machines, not cost.** On the 250 the whole ladder costs 27,058 moves on average, checking a description one is handed 108. And the rule was ours: a system that *forms such a rule itself* is not beaten by it. For such a system it is the told arm. So the small machines are dropped only as a test of "better than this rule".

## 2. Laws of one operation: parked (K1 passes, K2 undecided; nothing computed)
From the [project's report](https://arxiv.org/abs/2512.07087), read through a reader agent: one automatic prover settles every true case; tables of size 2 to 4 refute 96 to 99% of the false ones (its totals disagree with each other).
- **K1 passes.** What the tables leave touches at least 309, 473 or 715 laws, depending on which of its totals is right (n laws make n(n−1) pairs). The threshold was 200.
- **K2 is undecided.** The report does not say how many kinds there are. It names roughly ten families and speaks of about two dozen refutations with constructions of their own. By our rule for "different kinds" nobody has counted. Reaching 30 looks unlikely to me. *30 kinds is a requirement for capability 4 only.* For capability 3 the parking is a choice of how to spend time, not a finding.
- A plain network guessed the answers with 99.7% accuracy from labelled pairs. So labelled experience says a great deal *there*. It may only have learnt that implications chain together; the authors name this, and the control was not run.

## 3. The pattern
|case|what the problem itself said cheaply|what experience added|
|---|---|---|
|D003|two laws checked directly|–|
|LIVE1, LIVE2|the statement's own words|no lead over a second word order (but different problems solved)|
|small machines, choice of block|the machine's own run|.95 [.83, 1.07], not shown|
|small machines, the kind itself|the machine's reactions|not tested; few machines left, much cost left|
|laws of one operation|small tables|**much, it seems** (labelled pairs, 99.7%), cause open|

**Proposal (a yardstick, partly true by definition):** what experience can save is bounded by what it says about the decisive choice *beyond what cheap questions to the problem already say* ([bound](../ideas/WILL_MEMORY_HELP.md), section 1). F010 is about the other side of the same scale: the price of questions. ~~It makes a prediction that can fail: raise the price of asking, and the value of experience must rise.~~ Nearly automatic, and "or the experience was empty" removed the last way to fail. The price of asking is only a check that the set-up works, **not the question.**

## 4. What theory has already settled
**Baxter (2000), read in the source** ([paper](https://arxiv.org/abs/1106.0245), introduction and section 3): if tasks come from one common source, the examples needed per task fall like a + b/n with the number n of tasks learnt together, down to what someone would need who was told the right features; and features that suit enough tasks also suit new ones from the same source.
- So "experience with other problems can make a new one need fewer *examples*" is established for problems from one source, **when the learner chooses among representations it was supplied with.** (a + b/n is an upper bound for particular classes of features.)
- **What it does not cover:** *constructing* a representation outside the supplied family (your capability 3); computing cost; problems from *another* source; finding the *next* representation faster than the last.
- **If the problems have nothing in common, no gain is possible.** "Genuinely unfamiliar" therefore has to mean: new at one level, related at a deeper one. How far that reaches is the real question.

## 5. A contradiction in my own requirements
I asked for natural problems *and* at least 30 kinds. Natural fields seem to have few kinds (three or four; about ten). A made-up world can have as many as we like, but if we build the common source in, a success partly repeats Baxter. So no single world can carry the whole claim. It has to be split:
|part|question|where|
|---|---|---|
|**possible for a real learner?**|does the *total* cost, computing included, of finding the next kind fall with experience, and how fast does that vanish as problems move away from the common source?|made-up world with two dials: price of asking, distance from the source|
|**true of nature?**|how much do the kinds of description used in different natural fields share?|a list drawn up by others, no learner; no such list known to me yet|

Only both together would speak for your founding idea. The first alone must be reported as "possible in a world built to allow it".

## 6. Next
**The question is capability 4:** total cost, computing included, of forming the k-th kind, with the stored kinds wiped and only the way of forming them kept, against a fresh start. One whole learning sequence is one unit. A learner told the generator's family is only the upper limit, since choosing from a supplied family is Baxter again. Main rival: "ask the problem more" at the same total budget. **Before building:** earlier work here and in print, then the ceiling with a stop rule, then a fresh reviewer's attack. *Done the same night:* [ceiling and earlier work](../foundations/H3/CARRIED_OVER.md). ~~It changes section 5: the made-up world can only be the positive control.~~ Corrected after review: a made-up world decides whether a learner can do this at all, not whether nature is like that. Section 5 stands.
