# What it takes to test capabilities 3 and 4 (23 December 2026, evening)
> **24 December: the small machines are closed for capability 3 too.** At equal cost, descriptions drawn blindly prove as many hard machines as our supplied rule with its room for 200 classes (177 against 173 of 254; with room for 1,000 the rule is somewhat better, 208 against 187, [reading, section 2b](../../results/NEVER/READING_RUNGS.md)). A learner there would be compared with luck that is already nearly good enough; capability 3 stays untested, not refuted. Three requirements are added to section 4:
> 8. **Blind luck must fail.** Count first, at full cost, how often a randomly drawn description of any size works. This count takes minutes and would have saved the evening's other counts.
> 9. **There must be other questions than "is this candidate right?", or computing must be charged.** ~~or the starting language must be unable to write the answer within the size allowed~~ (24 December: never enough by itself, since rivals may define helpers too, [GATES1](../../results/GATES/READING.md)). Otherwise a representation cannot be told from a search order ([why](../foundations/H3/CARRIED_OVER.md), section 5b).
> 10. **Say whether the newcomer is shown solutions** or knows only what it finds itself. The possible advantage of experience differs enormously (same note, section 2b).
> 11. **At least two languages and two ways of bookkeeping, written independently and frozen before training; a gain must hold in each.** In a toy, the same practice helped about 2.5 times or harmed 4 to 14 times depending on either one, on the same maps ([check](../assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md), 4b). It also limits point 8: how often blind luck succeeds is set by the language as much as by the world.
> 12. **Several questions per object, and the break-even number stated first.** A description that must read the whole problem cannot pay on one question that a plain search answers in one reading (same check, 4a).
> 13. **The rival is an editor of stored rules that may change one *word* at a time, at least as fine-grained as the learner under test,** and uses what it has from the first find on. In MAPS1 word frequencies beat an editor that had to redraw whole formulas (.81 to .90) and lost to one that changes single words (1.04 to 1.12) ([check](../assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md), 4d). Add a control in which nothing is worth carrying over, and look at it in *both* directions.
> 14. **Look for worlds where experience can teach *what to ask*, and the problem's answers supply the rest.** Pass only with: the total bill, practice and calculation included; frozen rivals that may define helpers too (blind definer, word-level editor, the same experience used only as an order, a fresh start with the same questions); success gone without the helper and, separately, without the experience; a margin over *every* rival fixed beforehand ([reviewer's toy and argument](../reviews/REVIEW_GATES1.md), sections 3 to 5). And do the count on paper before registering it.
*Status: a design argument with exploratory counts behind it. [Independently reviewed](../reviews/REVIEW_NEVER_AND_KINDS.md), corrections below. Nothing registered, no learner built. Follows the [reconciliation](../assessments/2026-12-23_RECONCILIATION.md).*

**Answer first. The small machines cannot test capability 4: they have only three or four *kinds* of description, and capability 4 needs many. Capability 3 is *untested* there, not refuted.** ~~They are dropped as the main test for 3.~~

> **Corrected the same evening, before the review came back (the review reads commit 3aa607a).**
> 1. *"Dropped for 3" did not follow.* Gate 2 tested the order of 48 settings inside a kind I supplied. That is capability 2. Its result, .94 [.80, 1.10], means "not shown", and there is much room left (told the right setting: 1,915 moves; own run: 10,981). This world also holds the only positive control for a missing kind so far.
> 2. *"Outside the starting language" needs a size.* The search shows that no automaton with **up to 7 classes** exists, in the form used here. Windows and repeated blocks are, by the paper, special types of regular language, so larger automata should exist for the same machines (not checked). Here a kind is therefore a *short way to write large automata*. Read (c) below as "outside the starting language up to a stated size".
> 3. *The medians of gate 2 point the other way:* experience alone 2,052, own run 4,214, of which 2,000 is the fee for running the machine. The means are ruled by few dear machines.
> 4. *Experience was not charged.* Trying everything on everything cost about 143 million moves. Perfect knowledge could save at most about 2.2 million on these 247 machines. Gathered this way it could not have paid back.
> 5. **A cheap gate that could justify dropping it for 3 (K0):** does a general compressor without memory, run on the machine's own tape, come up with "repeated block" by itself? If so, the problem gives the kind away and little is left for experience.

> **Gates (23 December, late evening).** *K0: stop.* A supplied rule without memory builds the description from the machine's own reactions (81 of 110); small machines are dropped for capability 4 and for "better than this rule". ~~And for capability 3.~~ A system that finds such a rule *itself* has not been tested; the supplied rule is then the told arm. *K1: passes* on published figures (at least 309 laws left, threshold 200). *K2: undecided*, 30 kinds unlikely; the laws of one operation are parked. ~~K1 and K2: stop.~~ Why, and what follows: [when experience can pay](../assessments/2026-12-23_WHEN_EXPERIENCE_CAN_PAY.md).
>
> **After the review (23 December, late evening).** All 310 proofs confirmed by a second checker; numbers upheld. What changes:
> 1. **"Kind" and "level" are relative to a language and a budget,** not facts about the world. "Repeated blocks" is a new kind if the language stops at 7 classes, and plain search if it stops at 12. 251 machines have nothing up to 7 classes, a third of them yield at 8.
> 2. ~~Fetching at one level is constructing at the level below; capabilities 1 and 3 are the same act.~~ Use instead: *applying a stored rule constructs a description; it counts as capability 3 only if the system formed that rule.*
> 3. **Definitions.** (b) needs a named, frozen list of rivals. (c) needs a size at which plain search costs more than the whole budget. (d) needs a test: take the formed kind away and the success must vanish. For capability 4: check that the kept part does not carry kinds along.
> 4. **20 to 31 kinds is a floor:** it holds only when the same kind is measured with and without experience; for separate groups it is 39 to 63 each, kinds used for learning come on top, and one learning sequence is one unit.
> 5. **K2 could not be decided as written,** because nothing said when two kinds differ. Rule from now on: *two kinds differ if neither solves the other's problems at ten times the budget.* The odds "1 in 6" are withdrawn until the gates are fixed.
> 6. Gate 2: no gain shown for any of five mixtures; "above 20% excluded" holds for one of them, averaged over splits (.95 [.83, 1.07]).
> 7. For capability 3 this world is nearly empty: methods without memory open 310 of 342; 32 machines in 28 branches remain.

## 1. What the last gates showed (exploratory)
|step on the 342 leftover machines|result|
|---|---|
|a kind invented by people, windows of cells on both sides ([gate 1](../../results/NEVER/gate1.txt))|proves 200|
|a second kind, repeated blocks, on the other 142 ([gate 1b](../../results/NEVER/gate1b.txt))|proves 110; among them 83 of the 101 machines for which no automaton with up to 7 classes exists|
|*within* that second kind: which block to try first? ([gate 2](../../results/NEVER/gate2.txt), [2b](../../results/NEVER/gate2b.txt))|the machine's own run: 10,981 moves. Experience with other machines alone: 16,563. Both together: 10,349, that is .94 [.80, 1.10] of the own run|

Both kinds are published and use no memory ([Busy Beaver paper](https://arxiv.org/abs/2509.12337), section 4). There, windows settle 6,005,142 machines, repeated blocks 6,577, automata found one by one 40, and 13 needed their own proofs. No false proof in our controls (79 and 172 stopping machines).

**Limits.** The leftovers are chosen as what other methods fail on. Gate 2 covers 247 machines in 107 branches and only the machines some block description proves. Two simple learners were tried, so "experience adds nothing" is not shown for every learner; a saving above 20% is excluded for this one.

## 2. The point behind it: four levels
|level|what is stored|in the small machines|independent units there|
|---|---|---|---|
|1|a solution|one machine's proof|thousands|
|2|a description|one automaton, one block|hundreds|
|3|a **kind** of description: a rule that makes descriptions|windows, repeated blocks, counting|**about three or four**|
|4|a way of finding kinds|–|–|

- **Fetching at one level is constructing at the level below.** Whoever has the kind "repeated blocks" makes a new description for a machine never seen. So your capabilities 1 and 3 are the same act at different levels, and capability 4 is capability 3 one level up.
- **What helped across machines here was the kind, not the particular description.** *Caution:* I supplied the kind from the literature. This shows what a kind is worth, not that a system can find one.
- **Each level has far fewer units than the one below.** That is why capability 4 is so hard to test: to show that the cost of finding a kind halves with experience takes roughly 20 to 31 independent kinds (80% power; assuming the cost of single kinds scatters by a factor of 3 to 4, which nobody has measured). A world with three kinds can never show it, however many machines it has.

## 3. Sharper definitions
- **Capability 3:** the system solves a problem through a description that is (a) not stored, (b) not reached by the best method without memory at the same total budget, (c) outside the starting language up to a stated size, shown by exhaustion, and (d) made by a kind the system formed itself.
- **Capability 4:** with everything on levels 1 to 3 wiped and only level 4 kept, the next kind costs less to find than for a fresh start, and less again after more experience.
- **Still supplied in any test:** some language in which kinds can be written. "Invents from nothing" is not testable; "forms a kind that was in no list it was given" is.

## 4. What the world must have
1. At least 30 independent kinds, counted before a learner is built. 2. Problems not made by us. 3. An exact, cheap check. 4. Strong methods without memory leave a real remainder. 5. For part of the remainder the starting language *provably* fails. 6. The problem alone does not give the kind away. 7. Runs on this Mac.

**First candidate to count: laws of one operation.** Example: xy = yx, or x(yx) = y. There are 4,694 such laws with at most four operations, and the question is whether one law forces another. Every law is a small world of its own. A new description would be, for example, coordinates in which the strange operation becomes ordinary addition and multiplication. That is what D001 found once: xy + x + y became plain multiplication. One good description of a law answers thousands of questions at once, so the price of finding it can be paid back within a single law.
- *Known:* all 22,028,942 questions were settled by a public project ([report](https://arxiv.org/abs/2512.07087)), mostly with older automatic methods. So there is an answer key, no hope of new theorems, and a danger that I bring in the known kinds.
- *Against it:* small tables may settle nearly everything, as small automata did here. Then it is dropped the same way.

**Gates, all without a learner, in this order**
|gate|question|stop if|
|---|---|---|
|K0 (small machines, for capability 3 only)|does a general compressor on the machine's own tape give the kind away?|it opens at least half of what repeated blocks open (55 of 110)|
|K1|what is left after small tables and simple rewriting, and how many laws does it touch?|fewer than 200 laws|
|K2|how many different kinds are needed for the remainder?|fewer than 30|
|K3|does the law itself tell which kind it needs, without experience?|it closes 60% of the gap between blind order and being told|

My odds that this world passes all three: about 1 in 6. K2 is the likeliest to fail.

## 5. The experiment, if a world passes
Equal total budget, all learning and failures charged. Arms: stored descriptions only (1); same experience as search order only (2); full system (3); **levels 1 to 3 wiped, level 4 kept (4)**; level 4 reset; experience shuffled, unrelated, or misleading; kinds drawn blindly; best method without memory; kinds supplied by people (positive control and upper limit).
**Passes 3** if the full system beats arms 1, 2 and the best method without memory on problems that meet (a) to (d). **Passes 4** if the wiped arm still beats a fresh start and its cost falls over the sequence of kinds. **Fails** if either interval includes no gain at the planned size. Which margin counts is fixed before the run.

## 6. Nearest published work
|work|what it shows|what it leaves open|
|---|---|---|
|Code2Inv ([2018](https://proceedings.neurips.cc/paper/2018/hash/65b1e92c585fd4c2159d5f33b5030ff2-Abstract.html), section 5.3, read)|a pre-trained searcher needs fewer checks on "new" programs|those are the *same* programs with irrelevant variables added; the grammar is supplied; I found no charge for pre-training|
|DreamCoder, STEVIE, TheoryCoder-2 (from [raw notes](../literature/raw_2026-12-23/notes.md), **not rechecked**)|systems that build named abstractions and reuse them, once across domains, once with learning charged|whether forming the *next* abstraction gets cheaper|
|automata proofs for small machines (Busy Beaver paper, section 4 read through a reader agent)|people invented the kinds; per-machine settings by grid search|no learning mentioned in what was read|
Only a handful of searches so far. "Nobody has tested capability 4" is my impression, not a finding.
