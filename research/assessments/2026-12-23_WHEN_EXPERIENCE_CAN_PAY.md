# Two worlds down, and what they have in common (23 December 2026, late evening)
*Exploratory; not independently reviewed. Follows [the design](../designs/CONSTRUCTING_KINDS.md) and its [review](../reviews/REVIEW_NEVER_AND_KINDS.md).*

**In short.** Both worlds considered for your capabilities 3 and 4 fail for the same reason: *asking the problem itself is cheap, so experience has little left to say.* Capability 3 **without** experience works well in one of them. Whether experience can add to it has to be tested where asking is dear.

## 1. Small machines: the problem gives its description away (gate K0: stop)
**Method, no memory, no named kind:** two stretches of tape count as the same if the machine *reacts* to them alike: entered in any state, it leaves in the same state, and what it leaves behind is again alike, down to a small depth. One representative per class gives a finite description; the unchanged checker then says whether it proves anything. Code `react.cpp`, `k0.py`; figures [k0](../../results/NEVER/k0.txt), [k0b](../../results/NEVER/k0b.txt).

|on the 342 leftovers|proved|
|---|---|
|opened by repeated blocks, not by windows (110)|**81** (stop rule fixed before: 55; my forecast for that: 40%)|
|opened by neither human kind (32)|15|
|all|250. Together with both human kinds 325; 17 remain|
|sample of 2,500 ordinary hard machines (4 to 7 classes)|99.6%, mean 5,907 moves|

Checks: 0 of 172 stopping machines wrongly proved; a second checker, written differently, accepts all 75 proofs tried; none of the 15 stops within 20 million steps. Descriptions have up to 198 classes, so *no size limit was hit that search could have reached*. Failures cost more than for blocks (mean 96,638 against 39,550 moves on the 110).

**Read carefully:**
- This *is* a system constructing a description it was not given, on problems where plain search fails, with all costs charged. In that sense capability 3 is met **without experience**. The language (automata) and the rule "same reaction, same class" are supplied. The rule is an old idea (Myhill and Nerode; bisimulation; from memory, not looked up), so nothing here is claimed as new.
- It leaves experience almost nothing to add. **This world is dropped for capability 3 as well.**

## 2. Laws of one operation: ruled out by published figures (gates K1, K2: stop, nothing computed)
From the [project's report](https://arxiv.org/abs/2512.07087), read through a reader agent: one automatic prover settles every true case; tables of size 2 to 4 refute over 96% of the false ones; about two dozen refutations needed constructions of their own; the report names roughly ten families of construction. We need at least 30 kinds. Also: a plain network guessed the answers with 99.7% accuracy from labelled pairs, so labels leak heavily between laws.

## 3. The pattern
|case|what the problem itself said cheaply|what experience added|
|---|---|---|
|D003|two laws checked directly|–|
|LIVE1, LIVE2|the statement's own words|no lead over a second word order (but different problems solved)|
|small machines, choice of block|the machine's own run|.95 [.83, 1.07], not shown|
|small machines, the kind itself|the machine's reactions|not tested; little room left|

**Proposal (a yardstick, partly true by definition):** what experience can save is bounded by what it says about the decisive choice *beyond what cheap questions to the problem already say* ([bound](../ideas/WILL_MEMORY_HELP.md), section 1). F010 is about the other side of the same scale: the price of questions. **It makes a prediction that can fail:** raise only the price of asking, leave everything else alone, and the value of the same experience must rise from about nothing. If it does not, the yardstick is wrong or the experience was empty.

## 4. What theory has already settled
**Baxter (2000), read in the source** ([paper](https://arxiv.org/abs/1106.0245), introduction and section 3): if tasks come from one common source, the examples needed per task fall like a + b/n with the number n of tasks learnt together, down to what someone would need who was told the right features; and features that suit enough tasks also suit new ones from the same source.
- So "experience with other problems can make a new one cheaper through a better representation" is **an established theorem, counted in examples, for problems from one source.** It is not open.
- **What it does not cover:** computing cost; problems from *another* source; finding the *next* representation faster than the last.
- **If the problems have nothing in common, no gain is possible.** "Genuinely unfamiliar" therefore has to mean: new at one level, related at a deeper one. How far that reaches is the real question.

## 5. A contradiction in my own requirements
I asked for natural problems *and* at least 30 kinds. Natural fields seem to have few kinds (three or four; about ten). A made-up world can have as many as we like, but if we build the common source in, a success partly repeats Baxter. So no single world can carry the whole claim. It has to be split:
|part|question|where|
|---|---|---|
|**possible for a real learner?**|does the *total* cost, computing included, of finding the next kind fall with experience, and how fast does that vanish as problems move away from the common source?|made-up world with two dials: price of asking, distance from the source|
|**true of nature?**|how much do the kinds of description used in different natural fields share?|a list drawn up by others, no learner; no such list known to me yet|

Only both together would speak for your founding idea. The first alone must be reported as "possible in a world built to allow it".

## 6. Next
The first part, smallest version: hidden rules that can only be learnt by paid questions, several levels of common structure, the dials above, and the rival "ask the problem more" at the same total budget. **Before building:** a design with its ceiling calculated for every setting of the dials, so that we know beforehand what the best possible learner would gain, and an attack on that design by a fresh reviewer.
