# Where AXIOM stands, what survives, what comes next (23 December 2026, evening)
*[Independently reviewed](../reviews/REVIEW_NEVER_AND_KINDS.md) the same evening: numbers upheld, several sentences too strong; corrected in place, old wording struck through. Asked for in the [directive](../directives/2026-12-23_ACCOUNT_MIGRATION_AND_REPRESENTATION_DISCOVERY.md) and the [handoff](../directives/2026-12-23_ACCOUNT_HANDOFF.txt) before any substantial new experiment. My own judgement. Counts on small machines are exploratory.*

## 1. The state, by your four capabilities
|capability|shown in AXIOM|not shown|
|---|---|---|
|1. Retrieve something that exists|yes. LIVE1: own proofs beat plain resemblance by 1.6 in 100. Small machines: 2,079 stored descriptions prove 99.7 / 92.5 / 65% of other machines that need 5 / 6 / 7 classes, and the share grows with experience (7 classes: 22, 45, 65% from 50, 200, 487 branches). ~~97 / 75 / 43%~~ was for a smaller store|that memory beats a second good order without memory (+0.24 [−0.86, 1.09])|
|2. Learn a better search order|on easy cases only (four-state machines: 91% of the possible saving)|where nothing stored fits: two learned tables for choices *inside* a level saved nothing (1.03, 1.04). **But the order of levels and sides does matter:** both sides in step costs .76 [.66, .86] with no experience at all, levels picked on training branches .53 to .65 of our fixed order. A better fixed rule may do as well|
|3. Construct a description that was not available|without experience: D001/D002 found new coordinates, at 14 times the price of a direct check (D003)|that experience helps. X9 to X16 tested it for descriptions made *in one pass* by a trained network: help on practised kinds only, none or under a point on new ones. For a description *searched for* on the new problem there is **one small test, negative**: products of stored parts proved 38% of new machines, products of blind parts 60 and 70% (`results/NEVER/new1.txt`; cost not counted). ~~Never tested~~|
|4. Get better at constructing|nothing|**never tested**|

**LIVE2 is finished and [reviewed](../reviews/REVIEW_LIVE2_RESULT.md): dropped.** "1 in 100" was the size fixed beforehand as worth having, not an estimate. The estimate is +0.11 [−0.53, 0.74]. But memory and cosine solve *different* problems (157 and 150 by one only), and the two together solve more than the best two word orders together: +0.87 in 100 [0.38, 1.35], strict filter +0.58 [0.10, 1.00]. Found after the verdict; the fields are used up. It is ordinary diversification, not synthesis. My first wording ("memory gives nothing that comparing statements does not give") was wrong and is withdrawn.

**Small machines that never stop** ([notes](../ideas/2026-12-23_NEXT_EXPERIMENT_NOTES.md), `results/NEVER/`). Question: does a tiny program run for ever? Proof: a description of its tape in a few classes that its moves never leave.
- Knowing the right description is worth a factor of thousands: 61 moves against 383,817 at 7 classes.
- Ordering the search by experience saved nothing where nothing stored fits. This refutes two hand-made tables in one search procedure, not ordering in general.
- **A rival that had been left out:** remembering only the last few symbols, with no experience at all, proves 71% of those "new" machines, and cuts their average cost to a quarter. The population used so far was too easy.
- Left after stored descriptions *and* that rival: 342 held-out machines in 132 branches. For 204 of them no description with up to 7 classes exists (searched completely; the right half of the tape is kept exactly).
- The two "refused" cases were searches that ran out of budget, not failed proofs. Copies between branches: 10 of 306; they could only have flattered memory, so they do not explain the null.

## 2. The strongest surviving hypothesis
**Experience with constructing descriptions makes constructing the next one cheaper, for problems whose description is neither stored nor readable from the problem itself.** It survives because it has hardly been tested here (one small test, negative, above), not because something supports it. ~~Nobody here has tested it.~~ A hint I first saw all but vanished when counted fairly (`results/NEVER/near8.txt`): of the 34 leftover machines that need 6 classes, 53% need a description one change away from a stored one, against 46% for equally many random descriptions; within two changes 100% against 86%. ~~34 of 38 within two changes, against 7 of 38~~ (that count included entries no machine asks for).

**The strongest competing explanation: the problem itself says more about how to describe it than other problems do.** Three results lean that way: the last-few-symbols rival, the second word order in LIVE1, and the direct check in D003.

My odds that the hypothesis wins in the world below: about 1 in 5 for capability 3, below 1 in 10 for capability 4.

## 3. What I would do next
**The smallest fair test, on the machines that survive every cheap method.** Same total budget for all, every failed attempt and all earlier learning charged:
|arm|what it can show|
|---|---|
|stored descriptions only|1|
|same experience, used only to order a fixed search|2|
|full system: builds new descriptions from parts and changes learned earlier|3, if it beats both arms above and the best method without memory|
|the same with its *store wiped*, only its way of building kept|4, if it still wins and its cost falls with experience|
|its way of building reset, store kept; experience shuffled; parts drawn blindly|causes|
|the best method without memory (last symbols, then search, best mixture)|the rival to beat|

**What a pass would not show.** The language of descriptions (finite automata) is supplied. A pass means: builds members of a supplied language that it could not reach before. It does not mean: invents a new *kind* of description. **What the stronger claim needs:** the 204 machines where the supplied small descriptions provably do not exist, a system that must extend its own language to solve them, and a positive control showing that kinds invented by people (repeated blocks, counting) do solve some of them.

**First, two cheap gates, no learner:** do human-made kinds open a fair part of the leftovers? Does past experience say anything about the needed description beyond what the machine's own run says? If either fails, this world is dropped for capabilities 3 and 4.

## 4. Where I disagree
- **With your four-way split, in one point.** In a fixed language, "constructing" can always be re-described as "searching in a better order". The split becomes real only with a test: not stored, not reached by the best method without memory at the same budget, and, for the strong form, provably not in the language.
- **With the picture that a better representation beats the problem's difficulty.** Translating, solving and translating back is itself a method for the original problem. So with all costs charged it can never beat the best method, where one exists; it can *be* that method. (True by definition.) The open question is only how cheaply it is *found*.
- **With ChatGPT's handoff:** nothing factual is wrong. Its question about wins by one method only was the useful one and changed our reading of LIVE2.
- **With my predecessor:** the leftovers were called new although the cheapest rival had not been charged.

## 5. Three programmes, each with its own way to fail
|programme|its claim|what would count against it|now|
|---|---|---|---|
|Vagalinski Conjecture (H1)|structurally different problems share discoverable invariants that fix optimal reasoning|a natural set of different problems where no shared description lowers total cost, though supplied ones do|open; F010 is a theorem about the price of information inside it, not evidence for it|
|Structural intelligence (H2)|building, keeping and pruning connections is what makes reasoning cheaper|equal experience without that organisation does as well|open; small negatives only|
|HRLR (H3)|a workspace of relations of relations makes further discovery cheaper|the complete loop loses to the same loop with a part removed|never built, so not tested|

**Do they meet?** One candidate, unproven: what a system carries with it is worth exactly what it says about the *decisive choice* that the problem does not say cheaply. F010, LIVE1/2 and the small machines can all be read that way. Part of this is true by definition (the value of information), so it is a common yardstick, not yet a discovery. It would become one if the measured quantity predicted savings in a world it was not fitted to.

## 6. Your formulations, sorted
|formulation|status|
|---|---|
|every finite, fully specified problem with a stated cost has a best path|true by definition, and empty for a single question: the best program just prints the answer|
|*every* problem has a best method|**false for problems with infinitely many inputs:** some have no fastest program, each can be beaten on almost all inputs (Blum 1967). Says nothing about one finite problem|
|a change of description can turn hopeless into easy|established for examples, here and in the literature|
|it can do so for every problem|**false:** some solvable problems are provably costly for every method (time hierarchy theorem), so for any translation too. ~~Because translation is charged~~: that alone proves no problem hard|
|experience always makes discovery cheaper|false: impossible if past problems say nothing about new ones|
|experience makes discovery cheaper on repeats|where searching is dear; where it is cheap, looking through a store costs more (5 classes: 9,934 against 5,785 moves, 7 classes: 33,728 against 200,049). Capability 1|
|experience makes *constructing descriptions* cheaper on new structures|testable, open, the target|
|wrong answers contain usable information|true in some systems, false when only "wrong" is reported; whether a system can use it *causally* is open|
|intelligence is the capacity to discover such transformations|a definition, not testable as it stands|
|one principle lies behind all of it|too vague today; see the yardstick above|
The original conjecture stays on file unchanged; none of these rows replaces it.

## Added the same evening: both gates of section 3 are done, and the recommendation changes
*Exploratory; under independent review. Details: [design](../designs/CONSTRUCTING_KINDS.md).*
1. **Do kinds invented by people open the leftovers? Yes.** Windows on both sides of the head: 200 of 342. Repeated blocks: 110 of the other 142.
2. **Does experience say more than the machine's own run? Not shown,** and only asked for the choice *within* a supplied kind: .94 [.80, 1.10] of the cost of the own run. That is capability 2.
3. **What changes:** this world has three or four kinds, so it can never test capability 4. Capability 3 stays untested there; one more cheap gate (K0) decides whether it is worth building for. The test in section 3 is not to be built as written.
4. **Next:** a world with at least 30 independent kinds. First to be counted: laws of one operation.
5. **"No description with up to 7 classes exists"** holds for that size and form only, and for 251 machines, not 204 (more budget settled the open cases). Larger ones do exist: the reviewer built one for each of the 310 machines the two kinds open, and with **8** classes plain search already solves a third of the 251 (83 in my count, 84 in the review). A kind is a quicker way to larger automata, not a way out of the language.

