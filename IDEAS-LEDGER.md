# Ideas ledger (owner's ideas, verbatim, with readings and tests; append only)

Credit rule: "your idea led to X" only when an entry shows a direct line from the words to X and X survived
independent review.

## I-1: zoom in, compare regions by distance, simulate a fake one: 2026-12-18
Context: answers to four questions sent after the Vagalinski line stalled. Q1: when you look at a problem in more
detail, does anything about the best solution stay the same? Q2: if something changes with detail, does it change
by the same rule in every problem? Q3: which two unrelated problems are solved the same way, for a reason in the
problems? Q4: what must a second problem share with the first for a trick to transfer?

Words:
1. "well depends, for example if you zoom fine into a circle ud see the curve look like a stretched parabola or wtv
   and you can probably make it out but theres also some shapes that change and arent symmetric or uniform, maybe
   expliring different areas at the zoom level in correlation to their distance between each other, their
   difference, and like simulating a fake one. to see how well it matches with reality then improving that idk"
2. "depends on the detail tho might b realted to my answer fo 1."
3. "lowk how HRLR works"
4. "lowk related to my anser for 1."
Plus: "these are my opinions tho you can ask yourself these questions too and do and try both versions mien and urs"

Readings:
- **(a) Scaling limit ("circle looks like a parabola").** As the problem is described more finely, the best
  reasoning, rescaled, converges to one limit object. That limit is what stays the same. For F010 the candidate
  limit is the manuscript's continuum reader. Its skip threshold is sharp: c = 8y/(1+8y), which is 3/13 for
  (n,K) = (4,2) and 1/5 for (3,2).
- **(b) Structure function ("explore areas … in correlation to their distance … their difference").** Measure how
  much the best decision differs between two situations as a function of their distance, and use the shape of
  that curve (its exponent) as the invariant. Problems with the same exponent would be "solved the same way".
- **(c) Analysis by synthesis ("simulate a fake one, see how it matches reality, improve").** Fit a cheap model of
  the best reasoning at coarse detail, use it to predict the fine-detail optimum, measure the miss, refine. The
  invariant is whatever the coarse model gets right at every scale.
- **(d) Universality** (my extension of a + b, tying in Q3 and Q4). Two unrelated problems "work the same way" if
  their zoom limits coincide, as different physical systems share critical exponents. Then a trick transfers (Q4)
  when the two problems agree at the zoom level where the trick operates. This is my reading, not the owner's
  words.

Tests:
- (a) Resolution series of the discretised F010 (F022), both query grids. Prediction: the discrete optimal
  threshold converges to 3/13 for (4,2) and to 1/5 for (3,2), within one grid step at g = 32 (p .55). The two query
  grids converge to the same threshold (p .7). Kill: thresholds that wander, or limits that differ between the two
  grids.
- (b) After (a): the distance-difference curve of optimal policies in F010 versus a second domain. Untested.
- (c) After (a): from g = 4 and 8 alone, predict the g = 16 and 32 thresholds and values. Untested.
- (d) Needs a second domain with an independent continuum limit. Untested.

Outcome: reading (a) **passed its first test on F010, not reviewed** ([F022 reading](results/F022/READING.md)): the discrete optimum's cutoff converges to the continuum value (the exact rounding law first reported was withdrawn after review; it settles near c, within a step or two). Reviewed (REVIEW_F022_F023): established with caveats. Outcome so far: **opened a direction** (validated zoom procedure). Not a result about cross-domain structure. It validates the zoom procedure for reading (d), which needs a second domain. Readings (b) and (c) untested. Reading (d), first try (F023, not reviewed): shortest paths with independent weights show no adaptive gain at all, so the zoom comparison had nothing to compare. A gain appears only with a conservation coupling. The live lead is which couplings create adaptive value ([F023 reading](results/F023/READING.md)).

### My own answers to the same questions (asked to try both versions)
1. What survived refinement in F021 was the "enough is known, move on" cutoff, not the mechanism shares.
2. Measure how quantities converge with detail: rates and exponents, not raw values.
3. Problems whose zoom limits coincide (the universality reading, d).
4. A trick transfers when the two problems share the coarse structure the trick uses. This converges with the
   owner's answer 4.

### I-1 follow-up (2026-12-18): the "which couplings create value" lead → F024 saddle test (not reviewed)
A saddle (one hardest input beats every fixed plan) explains all observed zero-gain cases. Breaking it is necessary
but not sufficient: the blind test was 2 of 4 (PAIR missed). See [F024 reading](results/F024/READING.md). Outcome for
I-1 overall: **opened a direction** (zoom procedure, coupling question). No cross-domain invariant yet.

### I-1 readings (b) + (c) tested (2026-12-19; not reviewed): F025 (full-shuffle fake) and F026 (local-shuffle sweep)
- **(c) the fake as null model.** It removed a candidate: "A = M" in F010 is mostly carried by its observation
  geometry (F025).
- **(b) + (c) local shuffles.** These locate where the gain lives. In F010 and CAP it lives in coarse structure
  (fine shuffles change nothing); in SUM it is fragile. A shared carrying scale across domains is closed (W6 missed).
- **New post hoc hypothesis H-robust** (A = M goes with robustness to fine scrambling) awaits a blind test.
- Outcome: **opened a direction**; nothing established.

**Ledger note (2026-12-19).** H-robust (F026/F027, withdrawn) was my post hoc pattern, not the owner's idea. Its
withdrawal does not count against I-1. What I-1's readings actually produced: (a) a validated zoom procedure; (c) a
null model that removed a candidate; (b) + (c) a way to locate where a gain lives.

## I-2: complementarity of imperfect reasoning pathways: 2026-12-20
Context: sent after X16 gate 0 was scored, with I-3, as "two additional hypotheses that I believe connect directly to our north stars". Instruction: record, relate to AXIOM findings and literature, assess suitability; do not modify registered experiments.

Words (verbatim):
"Suppose there exist multiple optimal and near-optimal reasoning pathways toward a solution. Their differences in performance may arise from differences in the underlying structural relationships their representations capture or omit.
A pathway with 99.9% efficiency may lack a structural component present in one with 80% efficiency, and vice versa.
My hypothesis is that the marginal intellectual value of a reasoning pathway depends partly on its structural complementarity with existing knowledge, independently of its standalone performance.
Investigate whether a system can autonomously:
* Identify which structural components different pathways capture and omit.
* Extract useful information from incorrect answers and failed reasoning.
* Predict the marginal usefulness of a pathway before incorporating it.
* Combine individually inferior mechanisms into a superior mechanism without being given that superior mechanism as a training target.
* Progressively improve its internal representations through this process.
Distinguish selecting the best existing pathway from constructing a genuinely improved one. Include strong ensemble, mixture-of-experts, algorithm-selection and conventional composition baselines. Where possible, test whether the constructed mechanism solves instances on which every individual source fails."

Readings and tests: [assessment](research/ideas/I2_I3_ASSESSMENT.md). Outcome: open.

## I-3: multiple interpretations and decision-relevant uncertainty: 2026-12-20
Words (verbatim):
"Inspired by X16, investigate whether retaining several competing interpretations of a representation, weighted by calibrated confidence, can outperform committing prematurely to a single interpretation.
An intelligence may not need to determine the uniquely correct interpretation if several plausible interpretations permit the same optimal action.
Investigate whether it can acquire additional information selectively when competing interpretations disagree about which actions are optimal.
Connect this to F010, our findings concerning sets of optimal trajectories, and the mathematical limitations of canonical representations."
Shared with I-2 (verbatim): "Investigate whether these mechanisms could operate recursively, allowing the system to improve its own ability to discover, evaluate and integrate complementary knowledge. [...] The overarching intuition is that intelligence may improve through discovering the relationships between imperfect pathways themselves, including the information contained in their disagreements and complementary failures."

Readings and tests: [assessment](research/ideas/I2_I3_ASSESSMENT.md). Outcome: open.

## I-2 and I-3 extended, and the link between them: 2026-12-20 (evening)
Context: sent after the assessment and the gate 0 corrections; full message in [the directive](research/directives/2026-12-20_I2_I3_extension.md). I-2 is to be kept as an X17 candidate; selective questioning is to move to rule transfer or an F010-type decision problem; the link is a longer-term direction; recursion stays deferred.

**I-2, sharpened: structural synthesis from complementary failures.** Words (verbatim): "mechanisms that all fail individually, whose majority vote also fails, but whose internal partial solutions collectively contain sufficient information to construct the correct solution. Can a system autonomously identify and recombine those components without access to the correct target answer, construct a superior mechanism, and subsequently reuse it on unfamiliar problems?" Questions: what makes reconstruction identifiable; when it is mathematically impossible; whether complementarity can be predicted before paying for the combination; whether the result solves instances every source fails. Controls named: equal compute, random recombination, conventional ensembles, boosting where applicable, oracle selection among the individual mechanisms.

**I-3, sharpened: minimum necessary information.** Words (verbatim): "distinguish between: Uncertainty that prevents identifying the correct interpretation. Uncertainty that prevents identifying an optimal action. Uncertainty that can safely remain unresolved. Can a system learn to ask the minimum number of sufficiently informative questions needed to act optimally, while maintaining multiple compatible interpretations?" Also: lower bounds on the information required; compare learned questioning with random selection, strong active-learning methods and an optimal oracle; "Treat the current evidence for missing information as a hypothesis requiring further discrimination from estimator and architectural limitations." The "four pairs give 70% of 32" figure it starts from is under review (it uses the same fitted turn maps that the gate 0 review found do not identify turns).

**Link (longer-term direction):** "whether multiple imperfect interpretations could contain complementary information that, when combined, reduces the need for external information altogether. Can the system recognise when to combine existing knowledge, when to acquire additional information, and when enough information already exists to act?"

Readings and tests: [theory note](research/ideas/I2_I3_THEORY.md) (in progress). Outcome: open.

## I-4: which of several equally optimal strategies is worth keeping: 2026-12-22
**Owner, verbatim:** "When several reasoning strategies are equally optimal for the current problem, can their future usefulness across unfamiliar problems differ predictably? Can an intelligence autonomously learn which solutions, relationships or representations are worth retaining? Do not assume the observed three-way split is itself an invariant." (Follows a three-way split found by ChatGPT: every, some or no optimal strategy transfers.)
**Reading.** (a) Given two problems: exact conditions for all, some, none. (b) Given a stream of problems: is there a rule for choosing among ties, and does it need experience?
**Tests:** [theory and forecasts, stamped before the second package was opened](research/ideas/WHICH_OPTIMA_TRANSFER.md), [assessment](research/assessments/2026-12-22_TRANSFER_CORRECTION.md), T1 to T4 in `experiments/transfer/`.
**Outcome so far (toy, exploratory):** yes, predictably; partly without memory (slack), more with experience in a stable world, and misleadingly after a reversal. The split is not an invariant. For fresh problems from a stable world the best record across problems beats the present winners from about three earlier problems on, and it is simply the strategy fitted to the world's average weights; for variants of the present problem it is about equal to the winner with most slack. (Corrected after review, 23 December.) Whether a learner can do this when strategies must be *found* is open.

## I-5: will accumulated relationships help or hurt, seen before paying: 2026-12-23
**Owner, verbatim:** "I particularly want to investigate whether the system can autonomously recognize when accumulated relationships will help or hurt future discovery, before paying the cost of using them." (in the [work order](research/directives/2026-12-23_RANDOM_READS_AND_HELP_OR_HURT.md))
**Tests:** [theory](research/ideas/WILL_MEMORY_HELP.md), [X18](results/X18/READING.md), [OWN4](experiments/loop3/OWN4.md) to [OWN7](experiments/loop3/OWN7.md).
**Outcome so far:** a *damaged* memory is recognisable beforehand; whether memory helps on *one* problem was not. A fixed share for memory beat no memory in a registered replay (reviewed; half of the gain owed to a weak rival, +53 [6, 103] beside a better one). A learner choosing its own share from earlier proofs also beat no memory, **but no better than choosing at random in two of three fields** ([OWN8](experiments/loop3/OWN8.md)), so foresight by share is not shown. With problems in random order, nearness of the nearest remembered problem does tell beforehand where memory helps and where not, on average over groups ([OWN12](experiments/loop3/OWN12.md)); acting on it does not beat a fixed quarter ([OWN13](experiments/loop3/OWN13.md)). Exploratory.
**Live outcome (23 December, stamped before, reviewed after): no, no, no.** Nearness tells where memory beats plain resemblance; not shown to be about memory; withholding it saves nothing. The reviewer's lead for fresh data: how concentrated the votes are. **Tested in [LIVE2](experiments/loop3/LIVE2.md):** it does not tell when to prefer memory to cosine. What was asked: [FORESEE](experiments/loop3/FORESEE.md) asks three things of LIVE1's real outcomes: is the help visible beforehand, does withholding memory save anything, and where is a *second try* with memory worth its price.

## I-6: four capabilities, and levels of what is stored: 2026-12-23
**Owner, verbatim:** "1. Retrieving an existing solution. 2. Learning a better order in which to search existing possibilities. 3. Autonomously constructing a previously unavailable representation that makes a problem easier. 4. Progressively improving the mechanism responsible for discovering such representations. All four are scientifically interesting, but the third and fourth are particularly central to my founding vision."
**Where it stands:** 1 shown, 2 on easy cases only, 3 once without memory and at a loss (D001 to D003), 4 never tested. [Reconciliation](research/assessments/2026-12-23_RECONCILIATION.md), [design](research/designs/CONSTRUCTING_KINDS.md): fetching a *kind* of description is constructing a description one level below, so capability 4 is capability 3 one level up, and its units are kinds, not problems (my proposal, not reviewed). ~~Fetching a kind is constructing~~ (withdrawn after [review](research/reviews/REVIEW_NEVER_AND_KINDS.md): only if the system formed the rule itself). "4 never tested" holds for AXIOM only: it is claimed and disputed in print (Hyperagents; Surina and others 2026).
**Added the same night:** a [ceiling for capability 4](research/foundations/H3/CARRIED_OVER.md): a way of discovering of ℓ bits saves at most ℓ bits of surprise in a whole new field, but up to 2^ℓ in computing; ~~it is found cheaply only by stairs of small, separately rewarded steps~~ by blind guessing it is found cheaply only by small, separately rewarded steps; asking and calculating is a second road. The limit is on information, not on tries. [Reviewed](research/reviews/REVIEW_CARRIED_OVER.md). A large gain needs such steps where the system learned and none where it is tested.

## I-2, a data point from LIVE2: 2026-12-23
Two ways with equal success (4.0 and 3.9 in 100) solve largely different problems (157 and 150 by one only). Running both beats two similar ways by .87 per 100 [0.38, 1.35]. This is diversification: no part of a failed attempt was used. Synthesis from failures stays untested.
**First small count of synthesis, same night, exploratory:** two descriptions that both fail on 228 machines, combined, prove 25; with a *blind* partner of the same size 29 to 33. No synthesis shown for this pair and this way of combining ([reading](results/NEVER/READING_RUNGS.md)).

## I-2, three forms kept apart: 2026-12-24
**Owner, verbatim** ([message](research/directives/2026-12-24_THREE_FORMS_OF_COMPLEMENTARITY.md)): "1. Different pathways independently solve different problems. 2. Different pathways contain complementary partial information that can be combined to solve problems neither solves individually. 3. Combining those partial structures produces a reusable representation or reasoning mechanism that subsequently improves discovery on unfamiliar problems."
|form|state on 24 December|what would test it|
|---|---|---|
|1|**exploratory evidence** from LIVE2: memory with cosine closes .87 more per 100 [0.38, 1.35] than the best two word orders (strict filter .58 [0.10, 1.00]). Seen after the verdict, on fields now used up. That *memory* is needed is not shown: no order without memory was as strong as cosine and as different from it. LIVE2's registered verdict on its own question (dropped) is unchanged|[outline of a confirmation](research/designs/COMPLEMENTARITY_CONFIRMATION.md)|
|2|**not shown** (~~negative for one implementation~~: the control was more than twice as large, corrected after review). At equal size two failing descriptions combined beat blind partners clearly on machines not selected against them (+23.4 per 100 [12.9, 31.8]), undecided on the hard ones (+1.5 [−2.1, 5.2]). ~~But asking more of *one* source does at least as well (125 against 93, 71 against 62 at equal size), so the combination is not needed there.~~ (Withdrawn 24 December: the single source was larger; at similar size 11 against 20 exclusive, undecided, [check](research/assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md).) An older count, products of stored descriptions against random ones of equal size, stays negative (−32 per 100 [−45, −21]; machines chosen as those no stored one proves) ([reading](results/NEVER/READING_RUNGS.md), section 2)|combination against a blind partner *of equal size* and against more of either source, pairs fixed beforehand; same outline|
|3|**open,** never tested|only after 2 is shown somewhere|

## I-6, a first toy test of "keep the builder, wipe what it built": 2026-12-24
Rules for simplifying maps, a builder that keeps only word frequencies. Practice on dead ends made one *spelling* of the corridor rule 5.7 times as frequent [3.6, 10.2] (in a repeat with both spellings counted, the rule itself 2.5 times [1.9, 3.6]); in a language where the two no longer share a word, .14 times [.07, .21]. ~~So the gain was notation, not insight~~ (withdrawn after review: the builder's bookkeeping flips the sign too). Taken apart in three languages: the part about *actions* helps about 1.4 times in each, the part about *conditions* helps by accident for one rule in one language (1.8) and harms elsewhere. Exploratory, one toy, practice mostly not earned back ([section 4b](research/assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md)). Outcome: **opened a direction:** can a system tell which part of its experience to carry over? (My wording; close to the owner's I-4 and I-5.)

## I-6, second toy test, "which part of its experience should it carry over?" (MAPS1): 2026-12-24
Registered before the run, reviewed by a fresh agent with own code. Ten kinds of map rule per life, rules wiped after each, practice charged. **Experience pays:** .29 to .34 of the draws of a fresh start, in three languages. **Telling parts apart: no** (.97 to 1.03 against one strength for everything), dropped, not tuned. **Nothing beyond stored rules plus editing:** an editor that changes single words does better than the learner in all five cells (1.04 to 1.12); my registered rival was weaker than it should have been. Where nothing is shared, the learner does harm and does not notice (3 to 4 times a fresh start). The map toy is closed. [Section 4d](research/assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md), [review](research/reviews/REVIEW_MAPS1.md).

## I-6, where to look next: experience that teaches what to ask: 2026-12-24
Logic formulas with self-made helpers dropped (12 kinds to try, [GATES1](results/GATES/READING.md)). My claim that *no* world can separate a new representation from a better search order by counting tries was refuted by a reviewer's toy: where most questions are useless and the useful ones stay the same, experience finds the questions and the problem supplies the answer (26,332 tests against 205,000, practice charged). Together with ChatGPT's [exploration result](research/assessments/2026-12-24_FOLLOWUP_CHECK.md) and gate K0 this is the most promising lead for capability 3; a natural world of this kind is not yet known. Links I-3 (ask only what can change the decision) to I-6.

## C001 and I-6: learning what to ask, three abilities: 2026-12-24
Words (verbatim): "1. Learning which existing questions are useful. 2. Autonomously constructing previously unavailable informative questions. 3. Learning how to construct increasingly informative questions across unfamiliar domains. Investigate whether the second and third could provide an operational foundation for HRLR and representation discovery. Include strong alternatives with identical questioning capabilities and equal total budgets." ([message](research/directives/2026-12-24_LEARNING_WHAT_TO_ASK.md))

Readings and tests: [design](research/designs/WHAT_TO_ASK.md), [toy](results/ASK/READING.md), two reviews. Outcome: 1 pays only where the useful question recurs; 2 shown in a toy inside a supplied language; 3 untested; as a foundation for HRLR **open**: it gives a way to score proposing, testing and rejecting a correspondence, no transfer between kinds of domain shown.
Same day, a second kind of domain (section 6 of the design): on paper old rules pay even when neither the rule nor the matching of names is given, if the right link can be written down at all; no natural test yet (the one collection counted is too small). Outcome unchanged: **open**.

## Can a system extend its own language? 2026-12-24 (from ChatGPT's question, passed on by the owner)
Made world, registered, reviewed: [result](research/assessments/2026-12-24_LANGUAGE_EXPANSION_RESULT.md). **Forms a useful abstraction itself: yes**, ahead of all rivals that search forwards (17.33 of 20 against 16.62). **Worth more than using the old words better: no**, search from both ends without a new word solves 18.97. **Notices a common structure outside its language:** 54 of 60 at half noise, 32 of 60 at 7 of 10 (limit missed). **"Too long" against "no rule" for one single problem:** looks the same. **A better discoverer: not tested.** Open lead: on top of the better search the helper still halves the failures (1.03 to 0.56).

*Corrected the same day after EXTEND2 and its [review](research/reviews/REVIEW_EXTEND2.md):* on 200 fresh fields the gain on top of the better search is +0.61 of 80 over the strongest registered rival; 51 to 91% of it is order; an expanded searcher that keeps its by-products beats the helper; with nothing to find the helper loses 3.5 functions.

## Can a system find its own search strategy, and get better at finding? 2026-12-24 (owner's question)
[STRAT1](results/STRAT/READING.md), registered, [reviewed](research/reviews/REVIEW_STRAT1.md). **Finds search from both ends by listing: yes, 10 of 10,** in a language that already holds a table that can invert and a look-up that can join. **Uses the find to find faster: withdrawn.** **Learns the strategy from experience: not tested.**

## Tiny nudges and steering one's own learning: 2026-12-24 (owner and Astra)
Words (verbatim, Astra, passed on by the owner): "Perhaps there's a sensitive period during learning when extremely small changes can determine which internal representations subsequently develop. If that holds, could we deliberately influence those early trajectories to make efficient representations emerge more reliably?" Outcome ([six answers](research/assessments/2026-12-24_STEERING_QUESTIONS.md), [ORIGIN1](results/DING2/READING.md), reviewed): the sensitivity is real, its cause ordinary (optimiser memory after jolts); no single sensitive period seen; ordinary tuning beats nudges, repairs and restarts. **Learning to steer oneself: not tested.**

## Does an extra loop add reasoning, or only recover the order? 2026-12-24 (Astra, passed on by the owner)
[Answer](results/DING2/depth/READING.md), registered (DEPTH1) and reviewed. Order-blind ceiling is .1637, not .0417, and one loop does use order. **Steps in a row are cheaper than width, not necessary.** Learning histories: "practice chooses the wave" is a renaming symmetry; **"interchangeable pictures" withdrawn** (an untrained smooth curve passes the same test better).

## Do learning histories leave different methods for the same task? 2026-12-24 (owner's question)
[Answer](results/DING2/METHOD.md), registered (METHOD1) and reviewed. **Yes for the joining order of four symbols:** practice with the middle pair gives middle-first networks in 8 of 9, left practice in 0 of 7, equal accuracy, not forced by symmetry. After a change of practice all 6 networks with a clear route kept it (exploratory, weak pressure). Not shown: a price in steps, better transfer, a system choosing its own method.

## Different inner forms of one solution: interchangeable, better for new tasks? 2026-12-25 (owner's question)
[Answer](results/DING2/BLOCKS.md), BLOCK1 registered and reviewed. Form 4 learns a question that fits it far faster than form 3 (p = .00002). **"Learned at all" withdrawn** (a gentler step brings form 3 there too). Rival that wins: a plain table behind the answer. Lesson, second time after ORIGIN1: *before writing "never learns", tune the step size for the losing side.*

## Holding several forms of a solution and picking one. 2026-12-25
[PICK](results/DING2/PICK.md): beats a table with few examples, but **one form with a curved reader beats it**. Closed for this bench. Reopen only with a form that loses information another form keeps.

## The wipe test: does a better way of finding survive when everything found is erased? 2026-12-25 (owner's idea, 24 December)
[Design, failed device, review, count](research/designs/WIPE.md). **Untested**, not answered. A gain after a wipe can be hidden leftovers, habits about names, knowledge of the world's shape, or better searching; my four-way device could not separate a mixed system (dropped after two versions). "Flat world as pass mark" withdrawn: a better discoverer of abstractions gains nothing there. Our strategy language gave only 3 different winners in 50 settings (programs up to size 16, not reviewed); at least 20 are needed.

## Same map of borders as shared invariant (my conjecture of 24 December). 2026-12-25
[Count](research/designs/BORDERS.md): with three winning strategies two unrelated cost tables have the same shape of map in 28% of pairs, with two always, with six .9%. No comparison by shape below about six winners. Not refuted, not testable with what we have.

*Wipe test, added 25 December, afternoon:* the one count the owner allowed (loops that need two extra values) gives **no pass**: 19 stored single values serve all but 52 of 1,708 loops; 100 had to be left ([verdict](research/reviews/REVIEW_PAIRS1.md)). Astra's warning about one shared helper found the flaw before the count. Still untested.
*Wipe test, added 25 December, morning:* two more fields counted, neither passed its gate ([table](research/designs/WIPE.md), section 7, [review](research/reviews/REVIEW_SAME_MAP_STOCKS_LIFT.md)): loops over lists 13 / 1 / 19, methods for differential equations 17. My sentence "small languages hold few kinds" is **withdrawn**: a wide loop family, outside my rule, holds at least 31. Whether that field is reopened is the owner's decision. Outcome unchanged: **untested**.
*Same map of borders, added 25 December, morning:* reviewed twice. Same laws and same goal give the same map for a trivial reason. Comparing the numbers of two maps says more than their shape, but unrelated maps still pass "within .05" in .2% to 15% of pairs with three winners ([evaluation](research/designs/SAME_MAP.md)). Outcome unchanged: **not testable yet**.

## Can a system find a cheap arrangement by itself? 2026-12-25 (Astra's question B, passed on by the owner)
[ARRANGE1](results/ARRANGE/READING.md), registered, [reviewed](research/reviews/REVIEW_ARRANGE1.md). **Finds how to read a list in pieces: 18 of 22 textbook loops,** 7 of them only with an extra value the search makes up; 12 rounds instead of 4,096 steps in a row, for more total work. The frame was supplied, the choice of pairs forced by my list. **Learns to do this better: not tested.**
*Same map of borders, added 25 December, 06:20 (Astra):* a counterexample shows that my comparison of cost tables rejects maps that are the same at every price; rule withdrawn, exact criterion in [section 4](research/designs/SAME_MAP.md). *Search in ARRANGE1:* listing companions only when needed (Astra) saves 36.3% of the bill, nothing where a companion is needed.

## Do networks with different joining routes learn new tasks at different speed? 2026-12-25 (Astra's question A, passed on by the owner)
[ROUTE1](results/DING2/ROUTE.md), registered, [reviewed](research/reviews/REVIEW_ROUTE1.md). **Yes for the order of practice** (8 of 8 pairs, p = .0039), with start, amount of practice, accuracy and building block equal; mostly through the twins that practised the middle pair first. **That the first join itself does it: open.** "Old routes persist" **withdrawn**: untrained networks show the same sign. Rival that wins: asking the network its own short question twice.

## HRLR in the owner's own picture: 2026-12-25 (owner, correcting me)
Words: "hrlr is like a latent space but for topics, which is basically an llm architecture VC but for llms on top or below their latent space just for words, it connects topics so data and structure like how VC is about can be found interconnected answer from a soup of various different areas of science and logic yk(llm is jut an example in reality it can be about anyth)"
Readings: (a) *A map of structures:* problems from different fields get a place by how they are built, not by their words; neighbours share a method. (b) *A layer in a model:* a second space beside the word space that reads from it and writes back to it, learned, and really used for the answer. (c) *A meeting place:* the answer needs pieces from several fields, found by their links in that space.
What went wrong: the roadmap line had shrunk HRLR to "later finds get cheaper". That is a consequence and an easier question. The project's own definition ([HYPOTHESES, H3](HYPOTHESES.md)) was closer to the owner's words all along.
Test: none chosen. Nothing is trained before the owner has the findings on Astra's review and the count. Outcome: untested. *Added the same day, 16:10:* five tests on paper, with rivals and odds: [assessment](research/assessments/hrlr/ASSESSMENT.md).

## The Vagalinski Conjecture, restated by the owner: 2026-12-25, 12:43
Words: "VC is the idea that any problem or question you might have in the universe has an optimal N number, the most optimal and efficient ways to find an answer. Any problem, any question." On seeing a problem in another structural area or dimension: "is kind of the what HRLR is trying to do but for LLMs or for just for anything". The pictures that go with it (pen, atoms, strings; child and adult) are in the message. "the other things like HRLR, FO 10 is just different manifestations or representations of it in different systems". On the numbers for the Riemann proof: "a very rough estimate and not really what I mean" ([message](research/directives/2026-12-25_VC_AND_HRLR_RESTATED.md)).
Readings: (1) *N best ways exist* for one fixed question. (2) *N best ways exist* for a whole family of questions. (3) *What unrelated problems share decides which ways are best* (the owner's words of 17 December).
What became of them: (1) true under stated conditions for every single question that has a valid route; not true for every way of charging, and empty if a bare stored answer counts ([HYPOTHESES, H1](HYPOTHESES.md), corrected after [review](research/reviews/REVIEW_VC_HRLR_TEXTS_AND_BLOCKS.md)). (2) depends on the bill: some families have no best method if its length is not charged (known theorem). Which families have one, how low the bill is and how many different ideas reach it are real questions. (3) **untested**.
What went wrong: my short texts of that morning kept only (3); [AXIOM-FOUNDER-INTENT.md](AXIOM-FOUNDER-INTENT.md) (Astra) keeps only (1). Both halves now stand in CLAUDE.md, ROADMAP and HYPOTHESES.
Outcome: untested in (3). F010 is a proved result about limits in one system; that it is an example of VC is the owner's view, not shown.
