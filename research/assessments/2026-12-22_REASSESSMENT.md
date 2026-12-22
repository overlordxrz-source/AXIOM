# Independent reassessment of AXIOM (22 December 2026)

Asked for in the owner's [messages of 22 December](../directives/2026-12-22_REASSESSMENT.md). Written before X16 gate 2 was evaluated and before the two new files in Downloads were opened. **Not yet independently reviewed. Recommendations only: no registered experiment, hypothesis or roadmap is changed by this file.**

## 0. How far to trust this
- **I am not an outsider.** This is the same session that ran X8 to X16, working from summaries of itself, now on a newer model of the same family. Several criticisms below are of my own work. A reader from outside would be worth more.
- I had already seen the topic list of the second message (pair witnesses, decision conflicts, hidden signals, complementary failures) and earlier material from ChatGPT and Astra. My choice of themes is not free of them.
- The founding brief is written in the third person and may have been drafted with another assistant. I treat it as the owner's because they sent it.
- **Reading.** Read in the parts that matter: Nanda 2023, VGRS, the ARC Prize analysis. Partly read, by a helper that quoted or summarised: leap complexity, parity curricula, lifelong representations, recursive models, diffusion stitching, entropy collapse, GEB-Bench. Everything marked (s) is a search summary only.
- My small checks are toys, made in an evening. About half of the forecasts in them missed (section 9).
- I left out one line of discussion about hidden signals that an earlier safety stop had closed. Question 4 is therefore about ordinary learning experiments only.

## 1. The answer in brief
**AXIOM has become very good at refusing false claims, and has not yet run the experiment it was founded for.** The founding brief describes one loop: infer relations, find a transferable structure, map it to a new domain, choose an operation, solve, translate back, check, reuse, and get cheaper. No experiment has run that loop. Since 15 December the work has tested single ingredients, and since X9 almost all of it has tested one ingredient, seeing the same items through different surfaces, on items that contain hardly any relations.

|question|my verdict|confidence|
|---|---|---|
|1. Does the current HRLR architecture capture the vision?|**No.** What the code calls HRLR has no memory, no mapping step, no checking, no relations between relations and no discovery while reasoning|.95|
|2. Can experience improve how unfamiliar problems are represented?|**Yes in theory and, narrowly, in AXIOM. "Progressively" has not been shown**: the curves went flat, on testbeds that left little to gain|.85|
|3. Can failed reasoning paths be combined into a success?|**Yes, but from their steps and not from their final answers in general**, and only under conditions that can be written down (section 5)|.9|
|4. Do useful internal signals come before visible improvement?|**Yes for some known tasks. That they forecast better than a careful look at the outputs is open**, and AXIOM has never tested it|.8|
|5. Are the negatives fundamental?|**Almost none is.** Most are limits of testbed or design. Three are real barriers, and they are useful ones|.8|
|6. Have we drifted to easier questions?|**Yes**, and the reports said so each time without the programme changing course|.95|
|7. What would I do differently?|Build one small complete loop on a world where starting from scratch *fails*, and make the thing that is accumulated **ways of testing part of an answer**, not answers|–|

## 2. My strongest criticisms

**1. HRLR was never built.** [The model](../../axiom/hrlr/models.py) is an encoder, ten slots and one block applied once per operation, where the operations are handed to it. Its ledger has five rows, the last from 15 December. It was last trained on 17 December, on single-bit tasks (AX24, AX25). Every X report states "not HRLR". H3-E1 and H3-E2 do contain real negatives, but narrow ones: slots carried over to a new kind of object far worse than a single vector (.028 against .638, five seeds), the extra prediction loss did harm, and H3-E2 never fitted its training data (34%), so it says nothing about generalisation. **None of this tests relational learning as the brief describes it**, because the parts that would make it relational were not there.

**2. The main testbed has almost no relations in it.** In X9 to X16 an item is three hidden numbers and a rule is a ranking key. Given the true numbers, the same simple learner answers 92.1% where the network's description gives 61.4% ([X14](../../results/X14/READING.md)). So nearly all of the difficulty is *naming*: finding out which reading means what. When names are arbitrary, no amount of experience can supply them. We moved to this testbed from one with far more structure: an order-48 table takes about 12,868 bits to write out and about 199 bits to name, so 98% of it is structure that experience could in principle carry. There, a remembered composition did cut search 13 to 33 times ([X6](../experiment_reports/X6_reuse.md)). **We left the testbed that had room.** (The 13 to 33 is for the *same* structure renamed; pieces did not transfer.)

**3. The best positive was dropped.** In [H3-E1](../experiment_reports/H3E1.md) a plain vector pushed repeatedly through a learned operation reached .990 on unseen pairs of operations and .951 on three-step chains, where a transformer that fitted the training data equally well reached .000 and .010. The slot version without its extra loss also gained from repetition (.827 and .640). Partly exploratory, and the cutting into operations was supplied. But it is the clearest sign in the repository of *reasoning by repeated operations* generalising, and nothing after it used iteration. The reason seems to be that the arm called HRLR lost, so the result was filed as a negative.

**4. Experience was never priced.** Reports give points gained over a network without practice. The useful question is what the practice is *worth*. I computed it for X14 ([check](../../results/ASSESS/c1.txt)): 256 rules on 16 kinds of surface, 16,000 steps, buy as much matching as **8.1 labelled pairs** (seeds 7.4 to 9.1) given to an ordinary kernel regression that never practised, and **4.9 pairs** on changed populations. With 32 pairs the regression reaches 96, the network 78. That does not make X14 wrong, since its question was matching without labels. It shows how small the prize was.

**5. "Related" was measured by the wrong thing.** We measured how often two problems have the same answer. Two problems can agree on exactly half of all cases, that is not at all, and still be one step apart. In my check, networks that had learned parities of 2, 3, …, 7 bits learned the 8-bit one in 50 steps, while from scratch two of three seeds needed 1,450 and 2,150 steps and one failed in 3,000 ([check](../../results/ASSESS/c3.log)). Each pair of those problems agrees at chance level. What counts is **how much is left to find, given what is already known**.

**6. Care went into the wrong place.** The repository holds 105 protocol files and 101 review files. That care is why I can trust the record. But it was applied evenly to questions of very unequal value, and no rule asked whether a result, *if positive*, would move the north stars. By that measure X13, X15 and much of F020 to F028 should have been stopped at the design stage.

### Where I would challenge the owner
- **"99.9% and 80% paths complement each other."** The marginal value of a path is what it solves where the others fail. That is a definition. The part that can be false is whether a system can *find and use* it more cheaply than solving afresh.
- **"Different problems share one underlying structure."** Often true, and often not the expensive part. Knowing the exact formula but not which new variable plays which role made learning only 2 to 5 times faster in most of my runs ([check](../../results/ASSESS/c6.txt)). Recognition is not the bottleneck; **binding** is.
- **"Internal signals come before the visible jump."** A hidden direction that never influences any output cannot matter, and one that does influence it leaves a trace in how the outputs *change*. So the hidden state's advantage is a clearer signal, not secret access. That is a smaller claim, and a testable one.
- **Self-improvement and recursion.** I would keep them switched off until one non-recursive loop pays for itself once.

## 3. What was asked and what was tested
The nine steps are those of section 9 of the [founding brief](../directives/2026-12-14_FOUNDING_BRIEF.md).

|step of the core experiment|closest test so far|what was supplied by us|status|
|---|---|---|---|
|1. infer the relevant relationships|X6 finder, X8 search|the language they are written in|partly|
|2. identify a transferable structure|X3b, X4b: short trials pick the right mechanism, 48 of 48|the list of mechanisms|partly|
|3. construct a mapping to a new domain|X12, X14: matching +10.8 and +13.1 points; X5 symbols|that a mapping exists, and its kind|partly; practised population only|
|4. select an operator|X5: 26 of 32 cases|the operators and the three places they may act|partly|
|5. solve through the other representation|X5, X7 solvers|–|yes, with supplied parts|
|6. translate back|by construction|all of it|not a test|
|7. verify|X5 gate; it accepted a table with 8 wrong entries in 2,304|the threshold|weak|
|8. **reuse in later unfamiliar tasks**|X6 (same structure, renamed); X8 (made search dearer); X9 (level with taking logarithms)|–|**no positive for new structure**|
|9. **get cheaper by reorganising**|none|–|**never tested**|
|all of them in one system|none|–|**never tested**|

Two substitutions did most of the damage. *Relational* became *several surfaces of the same item*. *Progressively cheaper* became *one test after one training*. And one request of the owner was recorded twice (17 December) and never run: whether a change of representation can **lower the size of the leap** a learner must make. It turned out to be the most useful idea in the record (section 6).

In fairness: X17's draft and its [cost theory](../foundations/H3/COST_OF_EXPERIENCE.md) already aim at steps 8 and 9 and are sound. I would build on them.

## 4. What the negatives mean
Categories of charter 5a. "Fundamental" is used only where there is a proof, and then with its scope.

|negative|what it is|what would tell|
|---|---|---|
|H3-E1: slots carry over to new objects worse than a vector|architecture, for this network: the slot version without the extra loss did fit (.999) and still failed|the same task with a step that searches for the match, instead of shared operation names|
|H3-E2: slots failed on the harder task|optimisation or exposure: 34% training fit, so generalisation was not measured|fit first, then ask|
|X8: stored fragments made search dearer|**design**: programs were judged only when complete, so each fragment widened the search and none narrowed it. Also two faulty link types|give partial programs a score; run memory beside no memory|
|X9: gains flat, level with logarithms|testbed: the best hand-made description was already near the ceiling|a world without a ready-made good description|
|X10, X11: more kinds of surface add 0 to .4 points|probably **information**: arbitrary surfaces share little that can be carried over. Not measured, so not claimed|compute the shared information first|
|X12, X14: gain fades on changed populations|open; this is what X16 gate 2 decides|section 8|
|X2b: a frozen network needs over 40% of a table where an exact solver told the class needs 5%|optimisation: search over names by gradient|discrete search over names, checked entry by entry|
|AX24, AX25: three-bit parities not learned at this budget|**a real barrier for this kind of learner** (gradient steps on random examples), not for others|ask questions, or use algebra|
|H1 strong form: every problem has a cheap representation that can be found|**impossible as stated** (undecidable problems; P against NP in the polynomial version)|closed, rightly|
|Vote over wrong final answers, no labels, no structure|**impossible in general**: nothing says which part is right|give parts, coverage and a check (section 5)|
|F028: carrying a policy across was at least 2.4 times dearer than solving|design and scale: the problems were small enough to solve outright|problems too large to solve outright|

The pattern: **negatives came mostly from worlds where starting from scratch was already cheap, or where there was nothing to carry over.** Neither can show the effect we are after.

## 5. The four scientific questions

### Experience and representation (question 2)
*Established outside.* If tasks truly share one representation and one input distribution, the cost per task falls to that of knowing the representation in advance ([Wang and others 2025](https://arxiv.org/html/2511.01847v1): total examples are a per-task term plus a one-time term). [Tripuraneni and others](https://arxiv.org/abs/2006.11650) (s) need diverse tasks. Program libraries make later search faster in [DreamCoder](https://arxiv.org/pdf/2006.08381) (s) and in one experiment of [OOPS](https://arxiv.org/abs/cs/0207097), a factor of 1,000 (s).
*In AXIOM.* A description learned from seven families beat an untrained one by +4.7 ± .9 points in 16 of 16 seeds, and only tied with taking logarithms (X9). With given correspondences, +10.8 and +13.1 on the practised population.
*The link nobody drew.* Those theorems need the same input distribution for every task. **X12 and X14 broke exactly that condition, and that is where the gain faded.** X16 is thus a test of the theorem's weakest assumption, not a side issue.
*Speculation.* That the gain can keep growing across different fields. Nothing here or in what I read shows it at a fair price.

### Complementary failures (question 3)
*When it is possible.* Let a solution have k steps and let m sources each get some steps right.

|condition|why it is needed|if missing (my [checks](../../results/ASSESS/c5.txt), three reasoners, six steps)|
|---|---|---|
|**A. Parts can be addressed**: we can say "step 3 of source 2"|otherwise only whole answers can be compared|vote on final answers when all fail: 0.0% solved|
|**B. Coverage**: each step is right in at least one source|nothing can be assembled from what is not there|with one operation wrong everywhere, some combination still *gave the right final answer by accident* in 69% of cases ([control](../../results/ASSESS/c5b.txt))|
|**C. Steps can be run again** on another source's state|in a chain, a source is right only up to its first error, so the right written-out states of all sources are nested: the longest right beginning already contains the others|splicing written-out states: 0.0% solved|
|**D. Something tells right from wrong**: a check per step, a check at the end, or three or more independent sources|this makes the answer *identifiable*|majority per step: 13% solved|
|**E. Kinds of step recur** and can be recognised|this makes it *learnable*: success on one problem says whom to trust on the next|with memory 3.1 checks at first and 1.0 at the end; without recognisable kinds 20 against 26 in blind order|

*The price* is what decides: with a check per step at most k·m tries, with only a check at the end up to m^k (here 729). Row B is a warning: **a check of the final answer alone can reward a wrong combination**, when there are more combinations than possible answers.
*My earlier I-2 claim*, that wrong final answers cannot be combined without the target, holds only when the answer has no parts. An answer with several components satisfies A, and then B and D decide. That correction is taken up when the new files are read.
*Outside.* Recombining checked arithmetic steps from failed attempts raised one small model from .733 to .780 on 50 puzzles and tied for another ([VGRS](https://cs224r.stanford.edu/projects/pdfs/Shyam%20Sai%20Bethina%20Sahil%20Koita%20Ananya%20Ganapathi%20submission_416285627/main.pdf), a student project). [Diffusion stitching](https://arxiv.org/html/2602.22871v3) selects steps by a trained judge; ordinary sampling at a larger budget still beat it on MATH500. Combining tours by their separate components is standard in route planning ([partition crossover](https://storre.stir.ac.uk/bitstream/1893/28894/1/Gen_Partitition-crossover-ecj2019.pdf), s). **So the idea is known; doing it with learned step boundaries and no supplied check is not settled.**

### Signals before visible improvement (question 4)
*Established outside.* Learning a parity makes steady progress that loss does not show ([Barak and others](https://arxiv.org/abs/2207.08799), s). In modular addition two hidden measures move before the jump, **but they were built after the learned algorithm had been taken apart**, and [the authors say](https://arxiv.org/pdf/2301.05217) they cannot yet predict when the jump comes. One [2026 preprint](https://arxiv.org/html/2604.13123v2) forecasts it from an entropy measure: ten seeds, each left out in turn from the same ten. I found no held-out loss or margin among its rivals, and in one other architecture the measure collapsed *without* the jump following.
*In AXIOM.* The [Answer Geometry review](../reviews/REVIEW_ANSWER_GEOMETRY.md) found the proposed direction visible in the outputs, yet a trained reader did better from the hidden state: 76.7 against 72.9, gap +3.8 [3.1, 4.5]. That is hidden information *at one moment*. "Before" was never tested; Before the Ding has no protocol, only a paragraph in the roadmap.
*What I worked out.* In the smallest network that jumps (two weights a, b with output a·b), a² − b² never changes and sets the timing. Runs with the **same output now** jump at times differing by a factor of 1.9, so a snapshot is not enough. But the output **and its rate of change** give the time to within .01%, with nothing fitted ([check](../../results/ASSESS/c4c.txt)). **The fair rival for any hidden measure is the recent history of held-out loss and margin, not accuracy.** Most published comparisons I saw use weaker rivals.
*Velocity and oscillation.* Under gradient descent on a loss J, the path travelled in time T is at most √(T·fall in J). So fast internal movement must show up as a fall in the *training* loss. What it need not show up in is held-out loss. The gap between the two is where a hidden signal could earn its place.

### The architecture (question 1)
The vision is a system that discovers and uses relations *while reasoning*. The code maps a problem to slots and applies a given operation. Neither more slots nor more layers turns the one into the other, since binding, testing and keeping are absent. Outside evidence says the same about fashionable shapes: an [independent analysis](https://arcprize.org/blog/hrm-analysis) of a "hierarchical" reasoning model found that a transformer of equal size came within about 5 points, and that repeated refinement during training did most of the work. [For its successor](https://arxiv.org/html/2512.11847v1), 94% of the final score was there after the first pass, and accuracy fell to 0 without the puzzle's identity code. **The loop matters more than the shape.**

## 6. My main idea: experience should shrink the step
Owner's part: "reduce leap complexity and expose intermediate learning signals" (17 December). Literature's part: [leap complexity](https://arxiv.org/abs/2302.11055), Simon's safe whose dials click (1962, s), statistical-query limits. My part: using one measured quantity to tie the project's separate questions together, and the consequence for what HRLR should store. **Novelty unconfirmed. A hypothesis, not a finding.**

**Definition.** The *step* of a problem, for a given learner, is the smallest number of unknown things that must be right **at the same time** before anything the learner can observe changes. A safe whose dials click has step 1. A silent safe with ten dials has step 10.

**Why it matters.** With n options per unknown, cost grows like n to the power of the step. Knowledge that improves the *order* in which guesses are tried saves a factor. **Knowledge that shrinks the step changes the exponent.**

**One example, four learners.** Find 6 hidden bits out of 30 (593,775 possibilities) from their parity ([check](../../results/ASSESS/c6.txt)):

|what the learner has|examples or questions used|
|---|---|
|an ordinary network|358,000 to 461,000|
|the exact formula, but not which bits|102,000 to 435,000 (best of six settings, search over settings not charged)|
|another operation: linear equations|45|
|the right to choose its questions: flip one bit at a time|31 (by argument, not run)|

Being told the structure saved a factor of 1 to 5. Being given a way to test one part at a time saved a factor of about 10,000. *Caution: I had forecast that the second learner would fail outright, and it did not.*

**How it bears on the separate findings** (told after the fact, so this is only a reason to test it):
- X6: a remembered whole pattern fixes many unknowns at once, and search fell 13 to 33 times. A remembered *piece* with the wrong value left the step as it was, and saved nothing.
- X8: fragments with no partial score widened the search and left the step at full size.
- X9 to X16: ranking rules on three numbers already have step 1. Experience had no exponent to save, only a few labels.
- Complementary failures: a check per step is step 1, a check at the end is step k.
- Before the Ding: a jump is what a large step looks like from outside.
- The owner's representation question: over all 83,328 invertible linear re-descriptions of five bits, 8 make all seven AX24 functions step 1 at once, and most random ones make things worse ([check](../../results/ASSESS/c2.txt)). So good re-descriptions exist and are rare. That a learner can find them is not shown. *(AX24's review withdrew step size as the proven cause of the speed difference; AX25 left it as one of several candidates.)*

**What follows for HRLR.** It should accumulate **tests**: questions, partial checks and operations that reveal whether *part* of an answer is right, tied to the kinds of relation where they worked. A library of solutions is the wrong store. In the brief's words, the principles "from which answers can be derived" are, operationally, the things that make a silent dial click.

**How it could fail.** (i) Step size, computed in advance, does not predict cost on unseen problem families better than their size does. (ii) Tests learned in one domain do not transfer to another better than a general method for choosing questions. (iii) The step can only be defined after the solution is known, which would make it empty. I think (iii) is the most serious.

**Nearest known work.** Learned heuristics and value functions, subgoal discovery, lemma libraries, active learning, and program search guided by partly correct programs ([just-in-time learning](https://arxiv.org/pdf/2010.08663), s). A growing lemma library has been reported to bring *no* gain at equal compute (s, second-hand). What I did not find is a charged, longitudinal test of whether accumulated *tests* lower the step in new domains.

### Other ideas, with their owners
|idea|whose|status|
|---|---|---|
|Quote every gain in labels saved against the best method that never practised|mine (standard in spirit)|ready to use|
|Measure relatedness as what is left to find, given what is known|literature (conditional complexity); its use here is mine|ready to use|
|Re-run operations, do not splice results|follows from the prefix rule; known in route planning and offline reinforcement learning|toy only|
|Fair rival for hidden signals is the output's history|mine for this project|ready to use|
|Complementary paths; hidden signals; lower the leap|**the owner's**|open|
|Repeated latent operators|literature and an earlier agent (H3-E1)|positive, dropped|

## 7. The Vagalinski Conjecture and the theory of intelligence
**Strongest form I can defend as coherent, not trivial and falsifiable:**
> For a stated set of problem families from different fields, and a stated set of allowed operations and questions, the cost ordering of the best reasoning is predicted by the sequence of steps (what must be found jointly, given what is already found) better than by size, number of inputs or size of the search space. **And** a learner that has met some of the families can find, on a new one, an operation or question that shrinks the step, at a total cost below solving it directly.

- The first half can be false on a list of ten problems. The second half is the owner's conjecture proper.
- It is relative to the allowed operations. That is not a weakness of wording: parity is hard for one learner and easy for another. An invariant that ignores the learner's operations cannot exist in general.
- It avoids three traps: *identical structure implies identical solution* is true and empty; *every problem has a cheap view* is false; *shared simple scale across domains* was tested and closed (F026).
- **Odds:** first half useful on a fair blind list, about .4. Second half shown in a toy world, about .5; in natural domains within this project's means, about .1. As a universal law, below .02.

**Best arguments against the whole hypothesis.** Averaged over all possible problems nothing transfers. Some structure is there and provably hard to find, which cryptography relies on. Natural problems may share only shallow regularities that a practitioner already has, which is what "level with logarithms" suggests. **Best evidence for it.** Theorems on shared representations; library learning in program search; X6's 13 to 33 times; X4b's 48 of 48; H3-E1's three-step chains.

**On "intelligence".** The brief's idea (finding principles that make later answers cheap) is close to [Chollet's](https://arxiv.org/abs/1911.01547) skill-acquisition efficiency (s), which stresses what we neglected: priors and experience must be charged. I would add one measurable refinement: **the rate at which experience shrinks the step on problems not yet seen.** A system can grow more skilled without that rate being above zero. X6 did.

## 8. What I would do from today
### Order of work
|#|work|cost|first gate|stop if|
|---|---|---|---|---|
|1|**Finish X16 gate 2 unchanged**|running, Mac, no money|registered|as registered|
|2|**"Names and steps": one small complete loop** (below)|about an hour or two on the Mac, no money|gate 1 below|gate 1 or 2 fails|
|3|**Repeated operators, revived**: H3-E1's vector operator without the cutting supplied, chains of 3 to 8|a few hours, Mac|beats a transformer at length 5 by 20 points, 5 seeds|it needs the cutting to be supplied|
|4|**Before the Ding, once and fairly**: 40 modular-addition runs, fit on 20, forecast the other 20; rivals are the history of held-out loss and margin; no measure that needs the solution|a few hours, Mac|pilot on 6 runs: are held-out loss and its slope measurable before the jump?|hidden measures add under .05 explained variance, or the interval includes 0. I expect that they stop there (.6)|
|5|**X17 gate A**, with one more arm: stored *tests*. Needs the owner's yes for one download|an evening|as drafted|links and tests both fail to halve the total tries|
|6|**Combining failures with learned step boundaries**, no supplied check|after 2|solves problems that every source fails, beyond random recombination at equal compute|as in the I-2 assessment|

**Pause:** X13 and X15 (more variety or scale on a testbed whose prize is about 8 labels). **Drop:** X11's robustness runs, further kinds of surface, further generalisations of F010 before its paper is written up. **Keep closed:** X12, X14 and everything registered.
**Restructure.** (a) Every protocol states which of the nine steps it tests and what a *positive* would change; if nothing, it is not run. (b) A testbed is admitted only if starting from scratch fails there at the budget and a told solver succeeds. (c) Every negative gets one rescue attempt aimed at its likeliest cause, then closes. (d) Full review for claims others will build on; a one-page check for the rest.

### The first experiment I would run: "Names and steps"
*A proposal, not a protocol.*
- **World.** 30 yes/no readings. Problems come in sequences of twelve; each is built from one or two earlier concepts and one or two new readings. The last third is beyond the reach of learning from scratch at the budget, checked first.
- **Knowledge arms.** None; the same network trained on; a store of learned concepts; the store with its links re-dealt; told the concepts.
- **Names.** Kept; partly re-dealt; wholly re-dealt.
- **Evidence.** Random examples, or questions the learner may choose, everything charged.
- **Gate 1 (is the instrument working?).** With names kept, the store costs at most a third of scratch over the sequence, scratch fails at least half of the last third, and the re-dealt store does not help. This is a known kind of effect: **passing it is no evidence for HRLR.**
- **Gate 2 (the real question).** With names re-dealt and questions allowed, does a way of asking *learned in earlier domains* find the new names with at least 25% less evidence than a general rule for choosing questions, and does the saving grow from domain to domain? Control: domains that share nothing.
- **Quantitative forecast that can fail.** Cost depends on the number of *unnamed* roles that must be found jointly, not on the size of the concept (p = .6). Gate 1 passes (.8). Gate 2 passes (.35).
- **Limit.** An artificial world, written by us. A pass earns the right to try natural domains, nothing more.

### The architecture I would try
**Proposer, binder, tester, keeper.** A store of small learned operators with named roles, applied repeatedly to a hidden state; a binder that holds *several* assignments of new symbols to roles; a tester that picks the question or fact separating them best; a keeper that stores operators, **tests that worked** and the links between them, discards what does not pay, and always runs beside a search without memory, so that it can never cost more than twice as much. Each part has close relatives in the literature (program libraries, active learning, structure mapping). [GEB-Bench](https://arxiv.org/abs/2608.04111) suggests that binding is where large models slip too: they often name the shared pattern of two items correctly and still fail to match them.

### What each outcome of gate 2 would change
|outcome|for this plan|
|---|---|
|practice is the main cause, and varied practice cures it|the condition "same input distribution" can be relaxed by practice. The binder may be learned across populations. Order unchanged|
|practice is the main cause, variety does not cure it|each world can be learned, the general skill not. The binder must *search at reasoning time*. "Names and steps" becomes more urgent|
|only part, or cannot be learned|this network or its reading of 64 numbers is the limit. Close the testbed|
|a price at home|variety and precision trade off: keep several specialised descriptions and choose, not one|

None of these outcomes would show progressively cheaper discovery.

## 9. My own checks and forecasts
Code in [experiments/assess](../../experiments/assess/), outputs in [results/ASSESS](../../results/ASSESS/). Forecasts were committed before each run. Toys; not registered; not reviewed.

|check|result|forecasts|
|---|---|---|
|C1 worth of X14's practice|8.1 pairs practised, 4.9 changed|3 of 3 hit|
|C2 re-descriptions of five bits|8 of 83,328 bring all seven functions to step 1|all hit|
|C3 ladder of parities|ladder 50 to 100 steps each; scratch fails or needs 1,450 or more at size 8; a store of *unrelated* concepts made it worse than scratch (0 of 3 against 2 of 3)|**missed:** scratch did learn size 6 always and size 8 twice; and a store with only the first rung still got there|
|C4, C4b, C4c hidden state against output|snapshot insufficient, history sufficient|**missed:** the first version leaked history into the snapshot; the fitted versions reached .83 and .88, not .95; the spread was 1.9, not 3|
|C5, C5b combining failures|table in section 5|**missed:** blind order needs 25 checks, not over 50; accidental right answers are far more common than I thought; unrecognisable kinds still help a little (23%, forecast at most 20%)|
|C6 formula known, names unknown|table in section 6|**missed:** the informed learner did solve sizes 5 and 6|

The misses share a direction: **I overrated how hard things are for simple learners at small sizes.** Read my pessimistic forecasts above with that in mind.

## Sources
Read or partly read: [leap complexity](https://arxiv.org/abs/2302.11055) · [curriculum on parities](https://arxiv.org/html/2306.16921v1) · [lifelong representations](https://arxiv.org/html/2511.01847v1) · [ARC Prize analysis](https://arcprize.org/blog/hrm-analysis) · [tiny recursive models](https://arxiv.org/html/2512.11847v1) · [progress measures](https://arxiv.org/pdf/2301.05217) · [entropy collapse](https://arxiv.org/html/2604.13123v2) · [representation and read-out](https://arxiv.org/html/2605.27078) · [diffusion stitching](https://arxiv.org/html/2602.22871v3) · [VGRS](https://cs224r.stanford.edu/projects/pdfs/Shyam%20Sai%20Bethina%20Sahil%20Koita%20Ananya%20Ganapathi%20submission_416285627/main.pdf) · [GEB-Bench](https://arxiv.org/abs/2608.04111)
Search summaries only: [task diversity](https://arxiv.org/abs/2006.11650) · [staircase property](https://arxiv.org/pdf/2108.10573) · [hidden progress](https://arxiv.org/abs/2207.08799) · [OOPS](https://arxiv.org/abs/cs/0207097) · [DreamCoder](https://arxiv.org/pdf/2006.08381) · [measure of intelligence](https://arxiv.org/abs/1911.01547) · [Simon 1962](https://homes.cs.washington.edu/~ztatlock/599z-17sp/papers/complexity-simon-62.pdf) · [partition crossover](https://storre.stir.ac.uk/bitstream/1893/28894/1/Gen_Partitition-crossover-ecj2019.pdf) · [just-in-time synthesis](https://arxiv.org/pdf/2010.08663) · [stitching in offline learning](https://arxiv.org/html/2506.08463v1)
