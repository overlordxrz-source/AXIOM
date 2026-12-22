# Independent review of the reassessment of 22 December 2026

**Reviewed file:** [2026-12-22_REASSESSMENT.md](../assessments/2026-12-22_REASSESSMENT.md), SHA-256 `00b8b503…ffd282ee`. "Line n" below means line n of that file.
**Reviewer:** a fresh agent with no shared context, of the same model family as the author. **Date:** 22 December 2026.
**Method:** I read the sources and recomputed the small checks with my own code in a scratch folder. Nothing under `results/X16/net` or `results/X16/gate2` was opened. No literature was checked.
**Disclosure:** after the numbers in findings 2 to 6 were fixed, I saw that the author had committed an "own check" ([own_check.txt](../../results/ASSESS/own_check.txt), commits 90aed3a and 6bb482b). It agrees with my findings 3, 5 and 6. That may not be independent support: it says it followed "an outside reading", and I used an automated advisor that read my transcript and suggested several checks (the listing learner, the information floor, the shares in C2, the three-weight and the switched-off examples). All code and numbers here are my own runs. The reviewed document does not yet contain those corrections.

## The result in one paragraph
The diagnosis is mostly right: HRLR as the brief describes it was not built, no experiment ran the whole loop, and "progressively cheaper" was not shown. The copied numbers are mostly correct. **The constructive half is not established.** The central sentence of section 6 is refuted by simple counting and by the document's own checks C5 and C6. The proposed first experiment has a second gate that a well-informed baseline leaves no room to pass, or that a learner storing one number can pass. Several "never" statements are false, and the most important one is contradicted by the review it cites.

## Verdict by section

|section|verdict|main reason|
|---|---|---|
|0. How far to trust this|**established**|honest and useful; two limits are missing (findings 9 and 14)|
|1. Answer in brief|**established with caveats**|rows 1, 2 and 6 hold in substance; "AXIOM has never tested it" (row 4) is **wrong**; "Three are real barriers" (row 5) is **not established**|
|2. Strongest criticisms|**established with caveats**|criticism 1 holds in its main point; 2, 3 and 4 each contain a false general sentence|
|3. Asked and tested|**established with caveats**|the drift is real; the table omits H2, E001 to E003 and X1, and "never tested" is too strong for step 9|
|4. What the negatives mean|**established with caveats**|the X2b and AX24/AX25 rows are **wrong**; the others are reasonable readings, not findings|
|5. Experience (question 2)|**established with caveats**|in-house numbers right; literature not checked|
|5. Failures (question 3)|**established with caveats**|the conclusion holds for a single chain; the "0.0%" is not evidence; condition C is not general|
|5. Signals (question 4)|**wrong in one sentence, otherwise with caveats**|"Before" was tested; the result on the output *and its rate of change* holds for two weights only|
|5. Architecture (question 1)|**established with caveats**|the reading of the code is right; the outside evidence was not checked|
|6. "Shrink the step"|central claim **wrong**; the rest **not established**|findings 2 to 4|
|7. Conjecture and odds|**not established**|the first half can be fitted afterwards and does badly on the document's own seven problems; the second half is not yet falsifiable (finding 5b)|
|8. Roadmap|**not established**|Gate 2 cannot test what it says; the architecture is largely the owner's list, uncredited|
|9. Checks and forecasts|**established with caveats**|numbers reproduce; three descriptions of them are wrong|

## Findings, most serious first

### 1. "'Before' was never tested" is false, and the cited review says so
Lines 21 and 110. [REVIEW_ANSWER_GEOMETRY](REVIEW_ANSWER_GEOMETRY.md), section 6 (from line 114), saved 37 checkpoints for each of 40 networks, fitted on 20 and tested on 20, over 50 splits. For the time of the jump, hidden measures explained 0.00 of the variance at every step tried. Output measures reached .16 and .34, and one-move accuracy .30 and .54. A planted signal was found. Its verdict is "not distinguishable (not a clean null …)".

The same section specifies the deciding design: modular addition, about 40 runs, 20 and 20, stop below .05, against "the margin, right-answer probability and loss on the same unseen questions". `ROADMAP.md` line 32 repeats the design. So line 179 is not new, and line 155 ("mine for this project") overclaims. Only the *history* of those outputs is an addition.

**Correction, line 110:** "'Before' was tested once, in a toy that could not decide it (40 networks, 37 checkpoints). Hidden measures did not forecast the jump and visible ones did, weakly. That review also specified the deciding design. My addition is the recent history of the output measures as a rival." **Line 21:** replace "and AXIOM has never tested it" with "and AXIOM's one test could not decide it".

### 2. "Better order saves a factor; a smaller step changes the exponent" is false
Line 122. This sentence carries the whole of section 6.

- **By counting.** Take k unknowns with 30 options each, and let only the complete guess be checked, so the step is k throughout. Let experience teach only how *frequent* each option is (Zipf, power 1.5). My exact enumeration of the mean number of tries:

|k|no knowledge|frequencies known|saving|
|---|---|---|---|
|2|451|47.6|9.5|
|3|13,500|645|21|
|4|405,000|9,128|44|
|5|12,150,000|131,910|92|

  The saving multiplies with each unknown, so the exponent fell (from 3.80 to 2.68 at k = 4) while the step did not move.
- **By the document's own C5.** Only the final answer is checked, so by line 139 the step is 6. Memory changes only the order of trying. My code gives 22.9 checks in blind order and 1.0 when ordered by who is right on which kind of step (theirs: 25.1 and 1.0).
- **By the document's own source.** COST_OF_EXPERIENCE, Result 1 (line 12), has mean tries falling from 501 to 1 through order alone. Line 64 calls that theory sound.

**Correction:** "Both kinds of knowledge can change the exponent. Knowing which options are likely lowers the cost *per unknown*, and the costs still multiply. A test of one part makes the costs *add* instead of multiply. Which of the two experience supplies more cheaply is open." Line 143, "A library of solutions is the wrong store", loses its argument and must be marked as a guess.

### 3. The table of "four learners" confuses knowledge with method, and examples with computation
Lines 124 to 133. I gave a learner exactly what row 2 has (it is a parity of 6 of 30 bits, names unknown) and let it list all 593,775 sets. No partial test and no equations were used. **On average 20.3 random examples left one set, at most 25 in 20 problems**, with about 1.2 million candidate tests and .03 seconds per problem.

So knowing the formula *can* save a factor of about 14,000 to 18,000 in examples. What "saved a factor of 1 to 5" was one network trained by gradient steps. The other two rows also use the known formula, and the algebra row tests no part at a time: it solves for everything together.

Smaller points:
- By seed, the savings at size 6 are .82, 2.57 and 4.5. One seed was *slower*, so the range is .8 to 4.5, not "1 to 5".
- The informed network had the best of six settings and the other had one fixed setting. That favours the informed one.
- "About 10,000" is 7,964 to 10,240 for network against algebra, and 2,276 to 9,671 for informed network against algebra. Against 31 questions it is 11,561 to 14,865, and that row was not run.
- Line 42 ("2 to 5 times faster in most of my runs") is right: 17 of 21 runs. Its conclusion, "Recognition is not the bottleneck; binding is", does not follow. Binding cost 20 to 25 examples here. It was the bottleneck *for gradient descent*.

**Correction, line 133:** "Being told the formula saved this network a factor of .8 to 4.5. The same knowledge used by listing all sets needs about 25 examples and a million cheap tests. So the table compares *methods*. It does not show that partial tests are worth more than knowledge." Add that row to the table.

### 4. The step does not predict cost in the document's own data
Lines 122, 161 and 166. C6 holds seven problems. By `c6_binding.py` the two staircases have step 1. Mean steps of the ordinary network: parities 2 to 6 took 67, 217, 217, 617 and 833; staircases 4 and 6 took 250 and 350.

|rank correlation with cost|step|size|
|---|---|---|
|ordinary network|.44|.91|
|informed network|.45|.93|

Both staircases (step 1) cost more than parities 3 and 4 (steps 3 and 4). From k = 2 to 6 the cost grew 12.5 times, while 30⁴ is 810,000. AX25 already has the same warning: Q1 has leap 1 and HRLR learned it in 0 of 5 seeds ("Leap is not sufficient", line 35). This is seven problems, three seeds and a coarse grid, so it refutes nothing in general. It is, however, failure (i) of line 145 occurring in the only data shown, and the document does not mention it.

Further problems with the definition:
- **It is not well formed.** The step depends on what counts as one "unknown thing". Call the whole answer one unknown with 593,775 options and the step is 1.
- **It is leap complexity with "inputs" renamed.** Line 118 credits the literature but calls the unification "my part". `c2_leap.py` computes leap complexity itself.
- **It needs the solution.** In C2 it is read off the target's own spectrum. Line 145 (iii) calls this the most serious risk, and then the conjecture is built on it with no procedure offered.
- **"A jump is what a large step looks like from outside" (line 140) fails on the document's own C4.** With output a·b there is a slope from the first moment, so the step is 1, and it still jumps: from a start at .001 and .001, 84% of the wait is spent below 10% of the final output.

The after-the-fact account, finding by finding:

|finding|is the account right?|
|---|---|
|X6, whole pattern|compatible, but the memory is "close to being told the answer" (X6, line 43); any theory predicts a saving|
|X6, piece with the wrong value|says nothing about steps: a wrong value helps under no theory|
|X8|**not supported.** Plain search also judged only complete programs, so the missing partial score cannot explain why memory was *worse*. More branches explain it|
|X9|fair: the attributes were visible|
|X10 to X16, "already have step 1"|true only once the readings are named and labels exist. Without labels the learner sees no answer and the step is undefined. It also conflicts with line 30, which says that nearly all the difficulty is naming|
|complementary failures|right as a restatement of m·k against m^k|

**Correction:** say in section 6 that step ordered C6's seven problems worse than size did, give the table above, and lower the .4 of line 166 or explain why it stays.

### 5. Gate 2 of "Names and steps" cannot show what it is meant to show
Line 193. The names are re-dealt at random, so nothing about *which* reading matters can be learned. What remains is how the general rule is set up, and both choices fail:

- **The general rule knows the concept and the number of new readings, and chooses well.** Then almost nothing is left to save. The floor is 8.8 questions for two hidden places and 12.0 for three. A Bayes rule that picks the best of eight random questions and stops at 99% certainty needs 8.8 and 11.9 in my runs. The author's own C8 finds "room" of 0 to 1%. Against such a rule a 25% saving is impossible, at least for the parity-type relation that both of us simulated.
- **The general rule does not know the number.** Then **one stored number can pass the gate, depending on the starting guess.** I gave a learner only the *count* of relevant readings from earlier domains, with twelve problems per domain. It starts by allowing 1 to 5 readings, which was my choice. For two places its questions fell from 14.6 to 9.8, 9.1 and 8.8 over four domains: 33, 38 and 39% saved, growing from domain to domain, which passes. For three places the saving was 25, 23 and 25%, which is right at the bar and does not grow. With a more cautious starting guess the savings were 14 to 22% and 9 to 14%, which fails. No relation, mapping or test was learned in any of these runs.

The cost measure is also wrong for the idea. Evidence grows like the logarithm of the possibilities, not like n to the power of the step (finding 3). So "cost depends on the number of unnamed roles" (line 194) is predicted equally by plain counting.

By the document's own standard this is a substitute question. Re-dealt names of one generator are "several surfaces of the same item" (line 62), and re-dealt names are what line 30 calls impossible to learn. It is called "one small complete loop" (line 177), yet it has no choice of operator, no translation back, no verification of a transferred result and no reorganising.

**Correction:** withdraw Gate 2 as written. A replacement needs (a) a world where domains share a *relation* that is not a count or a frequency, (b) an arm that stores only counts and frequencies, (c) an arm that chooses questions optimally given the true generator, with a measured gap of at least 40% between (b) and (c) before anything is trained, and (d) total cost, computation included. The .35 on line 194 should be withdrawn with the gate. Line 177 ("gate 1 or 2 fails: stop") also contradicts the "one rescue attempt" of line 184.

### 5b. The conjecture in section 7 is not yet falsifiable
Lines 161 to 166.
- **"The best reasoning" is generally unknown,** so its cost ordering is too. Name a fixed set of solvers and use the cheapest of them.
- **The step depends on how unknowns are bundled and on the allowed operations.** Unless both are written down by someone who has not seen the costs, the first half can be made to fit afterwards. Line 163 ("can be false on a list of ten problems") holds only under that condition, which is not stated.
- **"Below solving it directly" needs a named rival:** the strongest method that never practised, with computation charged.
- **The second half must say that the operation was not supplied.** E001b and X1 already show large total savings through another representation with supplied operations, so without that clause it has been met.
- **A saving would not show that the step shrank.** By finding 2, better order alone can lower the total cost. The step has to be measured separately before and after.
- **The second half is close to an existence claim** ("a learner … can find"). One failure never refutes it. State the families, the budget and the number of tries in advance.

**Correction, replacement wording:** "Fix in advance a list of problem families, a set of allowed operations, a rule for counting unknowns, and a set of solvers. *First:* the step, computed from the problem statement by someone who has not seen the costs, orders the cost of the cheapest solver better than size and search-space size do. *Second:* a learner that has met some families finds on a new one an operation it was not given, that operation lowers the step so computed, and the total cost, finding included, is below that of the best solver that never practised."

### 6. "Most random ones make things worse" is false
Line 141. My own enumeration confirms 83,328 descriptions and 8 that bring all seven functions to leap 1. But **the sum of the seven leaps, 17 as presented, is lower in 74.5% of the descriptions and higher in 14.1%** (mean 15.0). The largest leap, 5 as presented, is lower in 90.3%. (It cannot be higher, since 5 is the maximum for five bits.) D and G improve in 88.5%, F in 96.8% and E in 48.4% (19.4% worse). Apart from E, only the functions that were already easy ever get worse: I in 83.9%, A in 93.5%, C in 14.1%.

The 8 good descriptions all contain the three pure parities I, E and F as coordinates. For those three, "a good re-description" means that the answer is one of the new inputs.

**Correction:** "Most random re-descriptions make D, G and F easier and I and A harder; E improves in about half of them, and C rarely changes. Only 8 make all seven easy at once, and those contain three of the answers as coordinates."

### 7. The AX24/AX25 row invents a "real barrier"
Line 78, and "Three are real barriers" on line 22. In AX24 the pure three-input parity (cell E) **was learned** by the transformer in 3 of 5 seeds, in 2,300 to 3,200 steps. D and G are not three-bit parities, and D reached 1 of 5 in both models. AX24's limits say that accuracy "was still rising in some D, E and G runs". The document's own C6 network learned a three-bit parity among 30 bits in 200 to 250 steps, and its C3 learned an eight-bit one from scratch in 2 of 3 seeds. Line 67 reserves "fundamental" for proofs, and none is given.

**Correction:** "AX24, AX25: some functions with leap 3 or 5 were not learned within 4,000 steps, and one three-input parity was learned by the transformer in 3 of 5 seeds: optimisation, budget and architecture." Line 22 becomes "Two are real barriers".

### 8. Question 4: the output-history result is narrower than stated
Lines 43, 111, 112 and 218.
- **Two weights: confirmed.** With an independent integrator the formula from the output and its rate is exact to 4 parts in 10¹².
- **Three weights: it fails.** With output a·b·c, runs that share the output (.02) *and* its rate (.098) reach one half at times from .77 to 1.68, a factor of 2.2. The rate settles the matter only because two weights leave one free number. A longer history might recover the second one; I did not test that. The next example defeats any history.
- **"One that does influence it leaves a trace in how the outputs change" (line 43) is false.** Take an output that switches on only when a hidden weight falls below 1, with weight decay. The output and the data loss stay *exactly* constant while the weight travels from 5 to 1 (time 16.1), and the output then reaches one half within .05. Only the hidden weight forecasts the moment.
- **The path bound (line 112)** is correct for plain gradient flow on the *full* objective, weight penalty included. In the example above the hidden path is 4.0 and the fall in data loss is 0. The proposed modular-addition runs would normally use weight decay, minibatches and an adaptive optimiser, so the bound does not cover them.
- **Line 218, "snapshot insufficient, history sufficient", hides C4b.** There, with fitting, the snapshot reached .84, the history .83 and the hidden state .88. History did not beat the snapshot. That is the form Before the Ding would use.

**Correction, line 43:** "In some systems a hidden quantity leaves no trace in outputs or data loss until the jump, and in others the history of the output contains everything. Which case holds has to be measured." **Line 218:** give the three C4b numbers.

### 9. H2 is missing, and with it part of the north star
The document never mentions H2, pruning, growth, E001 to E003, X1 or X1c. The owner asked about "my original hypotheses". `NORTH_STAR.md` line 5 includes "reorganises itself to get better".
- **Step 9, "none … never tested" (line 59).** H2-E1 v2 (70 runs, inconclusive), H2-E2 and H2 ceiling tested growing, pruning and reuse. X8 charged cumulative discovery cost at two checkpoints and got an unfavourable answer. "No positive result" is right. "Never tested" is right only for "reorganising makes *later discovery* cheaper".
- **Steps 4 to 7.** E001b solves formulas through another representation with every cost charged, at .0027 of the direct cost for 26 vertices. E002 learned when to choose a route. X1 solved a hidden puzzle at about 1/300 of the best structure-free baseline and found, in an exploratory analysis, that trying and verifying beat detecting the analogy first. X1c measured when detection pays. These are the repository's main results on "solve through the other representation" and "verify", and E001b is its clearest change in how cost *grows*. All used supplied mechanisms.
- **Table details.** X12's +10.8 is answered questions; its matching gain is +13.2 (X12 reading, line 26). X3b chose among nine *copies* of one mechanism. X4b calls its identification "easy" and its three laws "one structure written three ways", yet line 168 lists its 48 of 48 as best evidence.

**Correction:** add one row for H2 and one for E001 to E003 with X1 and X1c. Change line 59 to "tested in small forms (H2-E1, H2-E2, X8), without a positive; never tested as later discovery getting cheaper through reorganising".

### 10. "Nothing after it used iteration" and "dropped" are false
Lines 32 and 157. H3-E1b repeated the vector arm on fresh seeds and got .9824 on unseen pairs and .9414 on three steps (line 28). That is the best support for the author's own point, and it is missing. H2-E1 v2 was built on that iterated vector *because* it generalised best (`preregistrations/H2E1.md`, disclosure 1; `axiom/h2/modvec.py`). H3-E1's report lists it first under "what worked".

What generalised is "the whole iterated architecture … not iteration alone" (the report's own correction after review). And line 28's "a new kind of object" is wrong: graphs *were* trained, with one operation. The test was two operations on them. Slots and vector also differed in transition and read-out, so the H3-E1 row of section 4 cannot be put down to slots.

**Correction, line 32:** "It was replicated the same day (H3-E1b) and used as the substrate of H2-E1. I found no later experiment asking whether repeated operations generalise further." **Line 28:** "carried composition over to graphs, on which only single operations had been trained, far worse than a single vector".

### 11. "Experience was never priced" is false, and the price is half described
Line 34. X12's reading, line 57: "From 8 examples on, a plain ridge fit with no learned description beats every network." That is C1's result, already on record. X6 (Q8), X9 and F028 also report break-even or full costs.

C1 reproduces in size, with my own pairs and my own regression, on six seeds. The document has 8.1 and 4.9 where I have 7.0 and 4.5; the regression and the pairs differ, and the comparison is that sensitive.

|worth in labelled pairs|practised population|changed population|
|---|---|---|
|network with pair practice|7.0 (6.4 to 8.3)|4.5 (3.6 to 5.3)|
|same training without the pair term|4.3|4.1|
|untrained network|1.6|2.1|

So of the 7 pairs, the *pair practice* contributes 2.7, and .4 on changed populations. That is a stronger criticism than the document's. In the other direction, practice is paid once and the 8 labels are needed for *every new pair of surfaces*, so "how small the prize was" depends on how many pairs will be met. The document should state both.

**Correction:** "Experience was priced in places (X6, X9, X12, F028), but not in one common unit."

### 12. The X2b row uses numbers that its own report says not to use
Line 77. X2b opens with a "Read first" box. With nine initialisations, 9 of 9 fits reach 90% at 40% of the table, and the single-attempt figures must not be cited "as the limit of transfer". X3b reached 97.1% (lowest 94.7%) at **30%**.
**Correction:** "succeeded with 30 to 40% of a table given repeated attempts; the least it needs was not measured".

### 13. Combining failures: the main check could not have come out otherwise
Lines 98 to 102.
- **"Splicing written-out states: 0.0%" is a tautology.** The code takes reasoner s's own state and continues with s's own operations. That replays s's own run, which was selected for being wrong. I reproduce exactly 0 in all six worlds, by construction. It is not evidence and has no control. With a real single switch (s's state, continued by *another* reasoner), some combination is right at every step from the switch on in **49%** of these problems (31 to 75), and reaches the right final answer in 57% if accidents are counted. A final check is still needed to pick it out of up to 30.
- **The prefix rule as worded is not strictly true.** "A source is right only up to its first error" fails when a later state becomes right again by accident. Right states formed a prefix in 96 to 98.5% of problems in this toy, and in 82% when steps are not one-to-one. The *conclusion* needs no such rule: in a single chain every written-out ending is some source's final answer, and all of those are wrong.
- **Condition C is not general.** For (a + b)·(c + d), one source can have the first bracket right and another the second. Only the joining step has to be run. If the answer has separate components, nothing has to be run again, as line 105 itself says.
- **Row D contradicts itself.** Three independent sources is one of its ways to *have* D, yet majority voting among three (13%) is listed under "if missing". Independence alone is also not enough: at each step the right result must be more common than any single wrong one.
- **The 69% is confirmed:** 69.2% (52 to 92) in my worlds. It equals the share of the 97 possible answers that some combination reaches, so it is a matter of counting, as line 104 says.

**Correction, row C:** delete "0.0% solved" and write "in a single chain this is certain, not measured; with one switch and re-execution a fully right continuation exists in 49%, and a check must find it". Add "for a chain" to the condition.

### 14. The architecture and the change of testbed are not credited to the owner
- Line 198 presents "proposer, binder, tester, keeper" as "the architecture I would try". The owner's message of 17 December, 22:55, asks for learned representations with "discrete experimentation with candidate transformations", "verification of discovered correspondences", "reinforcement and consolidation", reuse, and partial transfer. The 04:30 message says "propose these correspondences, test them, reject misleading analogies". What is new is keeping several assignments at once and storing tests.
- "We left the testbed that had room" (line 30) omits that the owner *asked* for this in the same message: "move beyond the 48-symbol arithmetic environment".
- "Drop: … further generalisations of F010 before its paper is written up" (line 183) fits the owner's wish for an F010 paper. It conflicts with one part of the same request (17 December, 01:45), "investigate its remaining open cases". The advice may be good, but the conflict should be stated.
- "It can never cost more than twice as much" (line 198): COST_OF_EXPERIENCE, line 16, adds that this holds in *tries*, with building and reading the memory on top.

### 15. Section 2.2 overstates the case against the testbed
Line 30. X9's items were not seen through surfaces: their attributes were visible (surfaces start at X10). "No amount of experience can supply them" conflicts with the +13.1 and +10.8 on line 53. The 199 bits that remain for an order-48 table are *also* all naming, so naming does not separate the two testbeds. The 12,868 and 199 are right as arithmetic (48² · log₂ 48, and log₂ 48! − 4) but have no source in the repository. The 13 to 33 is against a *random* memory. One of the two cases does not break even by two targets when means and failed sources are charged (X6, line 30).
**Correction:** "When names are drawn afresh at random, experience cannot supply the particular assignment. It can supply ways of finding it, and it did so in part."

### 16. Smaller errors
- Line 28, "Every X report states 'not HRLR'": the X1c, X6 (reuse), X8, X9, X10, X11, X12, X14 and X16 gate 0 reports do not contain the word HRLR.
- Line 74: X9 was not "near the ceiling". At 16 labels the best possible vote scores 94.0, twelve hand-made features 88.2 and logarithms 85.2. The reading blames underfitting and the training budget.
- Line 75 omits X11's endless arm: +1.02 over one kind, 6 of 6 seeds, 5 of 5 kinds (a post hoc contrast).
- Line 38: X13 and X15 are unbuilt drafts, so they *did* stop at the design stage. The 101 review files include 8 packets sent to reviewers. The 105 protocol files include drafts and addenda.
- Line 23, "without the programme changing course": the roadmap of 20 December already says "neither has been shown" and "nothing yet tests progress that accumulates", and it moves X17 to second place.
- Line 165: F026 closed the shared scale for five cells on one grid, not in general.
- Lines 166 and 194: showing the *whole* second half in some toy world gets .5, while Gate 2, a weaker demand in one chosen toy world, gets .35. The two may be compatible, but the document should reconcile them.

## What I confirmed
- **H3-E1 and H3-E2:** .028 against .638; .990 and .951 against .000 and .010; .827 and .640; .999; 34%. Five seeds. The vector and the transformer fitted equally well (.993 and .990). HRLR was last trained on 17 December (AX25), and its ledger has five rows, the last from 15 December.
- **X-series:** X14 92.1, 61.4 and +13.1; X9 +4.7 ± .9 in 16 of 16 seeds; X10 and X11 0 to .4; X6 13 to 33 times; X5 26 of 32, and 8 wrong entries in 2,304; F028 at least 2.4 times.
- **Counts and quotations:** Answer Geometry 76.7, 72.9 and +3.8 [3.1, 4.5]; 105 and 101 files.
- **The leap request** was made twice on 17 December (01:45 and 04:30) and was not run as asked. AX17, AX20 and AX22 trained with *supplied* re-descriptions and should be cited; none lets the learner find one.
- **Forecasts** were committed before the outputs, for the commits I checked.

## Does it answer the owner's seven points?

|point|answered?|
|---|---|
|1. HRLR and the vision|yes, and well, apart from the credit in finding 14|
|2. Experience improving representation|yes; the verdict "narrowly yes, progressively not shown" is fair|
|3. Combining failures|yes in substance; the evidence needs repair (finding 13)|
|4. Internal signals, Answer Geometry, Before the Ding|**partly**: it misreports the one test that exists|
|5. Negatives|yes, with two wrong rows; H2's negatives are missing|
|6. Drift|yes, but without H2, E001 to E003 and X1 the picture is incomplete|
|7. What to do instead|given, but the leading proposal does not work as designed|

## The strongest version that survives
"Guessing several unknowns jointly multiplies their costs, and testing them one at a time adds them. Experience can help by saying which options are likely or by supplying tests. AXIOM has measured neither at a full price on structurally different problems." This is sound, mostly known, and points to X17 with a stored-tests arm (row 5 of the roadmap) sooner than to "Names and steps".

## What I could not check
- **Literature.** No paper was opened. Every statement about published work is unchecked, including the figures quoted from it. I judged only internal consistency and overclaiming.
- **X16 gate 2.** Not opened, as instructed. The table of outcomes (lines 201 to 206) was read for sense only.
- **C3** was read, not rerun. For **C6** I recomputed the ratios and added the listing learner, but did not retrain the networks.
- **C1** uses the saved X14 networks and the project's own item generator, so an error in that generator would affect both computations.
- **My simulations of Gate 2** assume noiseless answers and a parity-type relation. The proposal does not fix either, so the percentages would change with the design. The two horns of finding 5 would not.
- **My scripts** are in a temporary folder (`/var/folders/_p/fbqbbk0x7sbf8l4wjwzrz4d80000gn/T/tmp.vrTJcmquRB`) that may be wiped. They have not been reviewed, and I did not write forecasts before running them.
