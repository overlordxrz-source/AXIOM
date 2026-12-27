# AXIOM and the Vagalinski Conjecture
**Private research plan for Dimitar Vagalinski · 27 December 2026**
Keep this note separate from both manuscripts and submission archives. The mathematical arguments in Appendices A–D received independent AI checks. The research proposals remain untested.

## The next month

**Can a solver work out which two unfinished problems belong together, certify the connection, and solve both for less than the best way of finishing one first?** It should do this across different subjects, refuse a convincing false connection, and pay for every step. That gives the conjecture a mathematical target and gives HRLR a job with a measurable value.

Imagine two instruments. One tells you its own calibration and a reading distorted by the second instrument. The other does the reverse. Either record alone leaves a missing number. Together they give both answers. The difficult part in practice is knowing that instrument B really is the one that distorted A, and knowing how accurately its calibration has carried over.

Three numbers fix the scale. In the shared recovery paper’s exact example with r = 3, two independent solutions cost **14** readings. Finishing the first and reusing all its information costs **10**. Planning both from the beginning costs **8**. The first saving of four comes from reuse. The last two come from exchanging information before either answer is finished. **Those two are the budget for any extra search and verification** if the sequential rival gets its connection free. At a cost of two we tie. The saving relative to that rival stays at r − 1 as the batch grows, so a scaling argument needs a different family or many independent opportunities.

There is a sharp limit. If the calibration mismatch is at most 0.01 and each answer may be off by 0.01, eight readings work. Require error at most 0.009 and fourteen are necessary in the same worst-case model. See Appendix B. This is why a good representation should say *when a connection is safe to use*, including its accuracy and its cost.

**The deeper bet.** An intelligence should be able to predict what each possible next question would let it do. On an unfamiliar problem the useful memory may be a relation between two unfinished searches. For the first milestone, require the system to pick a cheaper action and give a reason we can check.

**Where to start reading.** Appendix D gives the strongest example. Appendix C proves why it works. Appendix B tests how precisely two problems must match. Appendix A states what information any deterministic method selector has to preserve.

## What the grand claim has to explain

1. **Existence.** For any question, is there a least expensive valid route? Fix what counts as an answer, the information already held, the permissible operations, precision and the cost being minimized. One attainable cost and finitely many distinct costs below it suffice. A decreasing list of attainable costs 1 + 1/n with no other choices has no minimum. The unrestricted claim still needs a reason why real admissible routes avoid this obstruction.
2. **Multiplicity.** How many genuinely different routes reach that minimum? First count labelled purchases, then identify routes differing only by a specified symmetry that preserves the observations, target and prices. In the two-task example there are two optimal purchase sets and one class after swapping the tasks. A randomized policy, an adaptive decision tree and a fixed set are different counting problems. An infinite collection is possible without a restriction on routes.
3. **Structure.** What is the smallest description that still lets us choose an optimal or nearly optimal method? The useful description may discard most of the problem. It must preserve the distinctions that change the decision. Appendix A gives an exact way to score a candidate description, including ties.
4. **Discovery.** Can a learner find that description early enough for it to be worth using? Record the cost of representation, search, translation, execution and verification. Quote both the cost given current knowledge and the total cost of acquiring that knowledge and applying it over many questions. Keep energy, time and information as separate budgets until a conversion is specified.

The most ambitious version ranges over representations themselves. For a first tractable version, fix a small language of legal transformations, charge for writing and applying each transformation, and require a way to translate the answer back and verify it. Prove a lower bound over *all compositions in that language*. Enlarge the language and measure which optima survive. That is how I would approach the pen-and-paper intuition without pretending one abstract query measures physical effort.

**A first answer about structure.** Two puzzles have six possible yes/no questions each. Every single question has the same chance of a yes in both. The rule, the number of possible answers and all four structural tests in the corrected LOOK2 analysis also agree. In one puzzle the best pair of questions can be written down in advance. In the other you must hear the first reply to know which question to ask second if you want to finish in two. The deciding feature is whether two questions divide the possibilities along different lines. Appendices C and D give the rule, the proof and both examples.

## Order of work

| Priority | Deliverable | Reason to move on |
|---|---|---|
| First week | A proof of what to measure when the match is uncertain, plus one explicit case where the match is too expensive | A matching lower bound and a policy that attains it |
| Remainder of the month | A comparison on independently sourced problems in different fields | Enough variation in the winning methods and a saving left after charging for the description |
| Following stage | A test inside an open model using those same decisions | Removing and restoring the proposed relation changes the chosen action and the verified cost |
| Long term | A theory of how the solver learns to find routes, retains useful structure and checks answers | A separately reviewed study supports each claim |

Progress depends on the evidence at each stage.

### 1. Prove what evidence is worth buying

**First task for the theory work.** Start with the price of recognizing a useful split in Appendix D. Then make the correspondence between problems uncertain. Let two or more explanations fit all individual records but disagree on which tasks share an offset. Specify the cheap observations that can distinguish explanations. Find the minimum worst-case cost of a correct joint policy, with a matching indistinguishability proof. Start with two possible partners, one wrong partner, and a case with no partner. Include the option to give up and solve separately.

Ask for the least-cost evidence that selects *some* sound route, even when it leaves the exact explanation unknown. For small finite cases with known nonnegative additive prices, finitely many observations and a feasible fallback, retain every world consistent with the observations. Stop when every world permits the same answer within tolerance. Otherwise try each remaining measurement and price its worst possible continuation. This gives a reference optimum and a way to expose which observations the solver wasted.

**Decision.** If the best possible joint policy cannot beat the strongest sequential policy once both pay their costs, explain the bound and change the family before training anything. If it can, save the winning policies and the losing counterexamples. Publishable mathematics here would be a characterization of the minimum price of discovering a useful relation, or a family where that price erases every apparent gain.

### 2. Test whether structure predicts the route across fields

Start with three independently sourced kinds of problems. Candidate sources are instrument calibration, clock synchronization and survey adjustment. Treat the choice as provisional. Reject sources that amount to one set of equations with the nouns changed. Require each field's native input, a meaningful decision between methods, and independently checkable answers.

- Freeze the methods and their costs before testing on a held-out field. Keep native input and bill the cost of parsing or translating it. Use exact optima on small cases. On larger cases call the comparison *best among the tested methods*.
- Cross similar wording with different mechanisms and different wording with the same mechanism. Include partial matches, wrong signs, different scales, a partner that helps only one way and no partner at all. Both incomplete records should genuinely leave ambiguity where mutual help is claimed.
- Start with a count. Are there enough changes of winner, with gaps worth paying for? Can the correct mapping, if supplied, improve on ordinary elimination, trying all candidates when cheap, and the strongest sequential reuse? Stop if this ceiling is too low.
- Compare a short structural description with raw text or file similarity, the best constant method chosen on training data, and ordinary hand-designed features. Hold out a whole field, rotate it, and keep related source families together. Count failures and abstentions. Use a valid fallback and charge its cost.

**Decision.** Require verified correct answers at the stated tolerance, a lower total cost than the strongest eligible rival on held-out families, and an advantage specifically where appearance points the wrong way. Freeze the scoring, uncertainty analysis and stopping rule before the test. A gain confined to one generator is evidence about that generator.

### 3. Give HRLR a precise causal role

Hierarchical Relational Latent Reasoning (HRLR) is the proposed internal workspace for structures, transformations and relations between them. Keep two representations for an unfinished problem. One describes what it can already establish. The other describes what remains ambiguous and which observation would break that ambiguity. Search for a partner whose contribution removes it. A proposed map must predict a fresh check and state when it would fail.

First test whether this information is present inside the model. Then change **only the proposed relation** while keeping the problem, available evidence and budget fixed. Remove it, swap it with a plausible wrong one, or restore the right one. Require the predicted change in the chosen measurement and in verified cost. Compare ordinary retrieval and an external symbolic solver with the same evidence. If an ordinary method wins, keep it as the baseline. A ranking improvement alone establishes retrieval.

Only after two-way exchange works should the system join three partial structures where no pair suffices. That is a stronger test of the idea of reasoning over relations between relations.

### 4. Separate the longer bets

**Learning to discover** asks whether the solver becomes better at finding new relationships once examples and cached answers are absent. It requires a separate permitted study on fresh families, matched practice and checks for residual access. The earlier paused study stays paused.

**Before the Ding** asks when the evidence first determines a right answer, when the model actually represents it and whether the model subsequently loses it. These are three events. Use the first as a mathematical reference. To claim the third, show a correct intermediate state on the same failed attempt, beyond what the output already predicts, and a controlled intervention that rescues the answer. Keep this line separate from the main milestone.

## What the current evidence buys us

The adaptive reading paper gives a complete minimax result for a specific information budget. The shared recovery paper proves that two unfinished measurements can complement one another and counts the optimum plans. Both supply their observation rules. Neither demonstrates automatic discovery.

INNER4/5 provide qualified evidence for finding distant relatives. SHELF2 benefited from a matching process with its answer available. WAY1 did not establish savings from a worked method after a rule changed.

In the reviewed HOLE1 subset, Haiku supplied a working rule in 22 of 41 cases when a matching note was in view, compared with 11 on a fresh attempt. Those notes were written from the answers. The comparison with notes selected at random was fragile, and superiority over word matching was unresolved. This supports using a supplied rule. The next test needs independently authored material and a check the solver did not receive in advance.

The first LOOK2 comparison used the algebraic properties of a single rule. The 15:51 correction on 27 December examined the feasible set of the whole puzzle. The latter helped in the follow-up analysis. The count of feasible settings also benefited from finer grouping and was computed after listing the settings. Treat these comparisons as provisional. The more relevant question is which aspect of the entire puzzle matters for choosing a method. Appendices C and D answer that for four possible settings and show a limit of the four properties just measured.

The SHELF4 correction also matters. The first retrieval stage showed a strong preference for the style of the notes. That leaves a real test for HRLR. Source the notes independently, mix writing styles on both sides, and require a correct prediction on a fresh case. A note that merely looks familiar should fail that check.

Private basis for this plan includes the 25 December founder intent, the 27 December handoff, the appearance-versus-structure note, the reviews of HOLE1 and the batch calculations, and the LOOK2 protocol. This plan changes no live protocol.

## Appendix A · What a useful description must preserve

Let W be a finite list of tasks, M a finite common menu of methods, and C(w,m) the total cost of method m on task w. Give an invalid result infinite cost and require a finite baseline for each task. Put c(w) = min over m of C(w,m). A description D is the only information a deterministic selector sees before choosing a method. For now the description is free and does not change how a selected method runs.

The smallest possible worst excess cost is

    R(D) = max over observed d  min over m  max over w with D(w)=d  [C(w,m) − c(w)].

For each description the selector must commit to one method, giving the lower bound. Choosing a minimizing method independently for each description attains it. Thus **zero excess is possible exactly when all tasks with the same description have at least one optimal method in common**. A tolerance of Δ replaces each optimal set by its set within Δ of the optimum. With a task-dependent price for obtaining D, add that price inside the brackets. If acquiring D also supplies usable work, replace C by the remaining cost after acquisition and retain the original baseline.

A useful trap has three tasks with best-method sets {A,B}, {B,C}, {C,A}. Every pair agrees on an optimum. All three together do not. If winners cost 1 and losers 4, a single description for the three tasks forces excess 3. Two descriptions suffice. This tests whether a proposed representation preserves decisions even when pairwise matches look perfect.

Return to free descriptions that leave execution unchanged. With an omniscient encoder the minimum number of distinct descriptions for zero excess is the smallest number of methods whose winner sets cover W. Every description needs a shared winner. Conversely, assign each task to a covering winner. This gives a lower bound on how much information must survive compression. It leaves the cost of finding that information open.

## Appendix B · How accurate must the correspondence be?

**Claim for a specific model.** Take two tasks and r ≥ 2. On each task the target x and the two offsets a,b are real. Ordinary readings y₁,…,yᵣ and z₁,…,zᵣ satisfy

    Σ yⱼ = x + b,       Σ zⱼ = x + a.

All remaining coordinates are unrestricted. Each ordinary reading costs one. Two further individual readings cost one each, A = a + Σ j yⱼ and B = b + Σ j zⱼ. Call the y readings with A the P group, and the z readings with B the Q group. Subscripts on a,b below indicate the task. Fix a finite ε ≥ 0. Assume only |a₁ − a₂| ≤ ε and |b₁ − b₂| ≤ ε. Measurements are exact. Each answer must have absolute error at most finite τ ≥ 0.

The minimum worst-case number of readings, even for deterministic adaptive policies, is

    2r + 2   when τ ≥ ε,
    4r + 2   when 0 ≤ τ < ε.

**Upper bounds.** Buy P on task 1 and Q on task 2. The stars reveal a₁ and b₂. Subtract b₂ from the first sum and a₁ from the second. The errors are bounded by ε, including equality. For exact answers buy both ordinary groups and B on each task. Recover b from B and subtract it from the y sum. This costs 2r + 1 per task.

**Lower bound for τ < ε.** Follow the transcript with every reading zero. Suppose any two readings on one task are missing. Keep the other task zero. Write s = ε > 0 and set x = s. The following choices leave every purchased reading zero. Unlisted ordinary entries vanish. Interchanging y with z, A with B and a with b supplies the reflected cases.

| Missing | Ordinary entries used | (a,b) |
|---|---|---|
| A and B | none | (−s,−s) |
| yᵢ and A | yᵢ = s | (−s,0) |
| yᵢ and B | yᵢ = s/i | (−s,−s(1−1/i)) |
| yᵢ and yⱼ with i < j | yᵢ = s(j−1)/(j−i), yⱼ = s(1−i)/(j−i) | (−s,0) |
| yᵢ and zⱼ with ij > 1 | yᵢ = s(j−1)/(ij−1), zⱼ = s(i−1)/(ij−1) | (−i yᵢ,−j zⱼ) |
| y₁ and z₁ | y₁ = s | (−s,0) |

In the mixed row yᵢ + j zⱼ = zⱼ + i yᵢ = s, with nonnegative entries. Thus both offsets have magnitude at most s. The other rows satisfy the same bounds by substitution. Negating the entire assignment gives the same transcript and the opposite target. No common estimate has error below s on both worlds. Determinism preserves the same queries and stopping time. Each task therefore needs at least 2r + 1 readings.

**Lower bound for τ ≥ ε.** Restrict to exactly shared offsets. On the zero transcript any kernel direction of the measurement matrix can be scaled without limit. Finite error forces both target rows into the row span. Their two coefficient vectors are distinct because the private targets vary independently. Now identify the two private input blocks. Both targets become the same, so the difference of the coefficient vectors is a nonzero row dependence. Of D readings at most D − 1 independent rows remain. They recover one unrestricted task exactly. The omission table with s = 1 rules out any two missing readings for that task. Thus D − 1 ≥ 2r + 1. This includes ε = τ = 0.

This proof concerns bounded mismatch of the offsets. Noise in the readings, a different norm, probabilistic guarantees or a different menu could give another boundary. A separate AI reviewer checked the omission cases and equality. No claim of priority is made.

## Appendix C · A decision rule for four possible settings

**Why this matters.** A property of the basic rule can tell us something about a whole class of problems. It can still miss the cheapest way to ask questions on a specific instance. Here is a case small enough to check by hand, along with a replacement feature that works throughout its stated range.

Let four distinct binary strings be equally likely. The task is to identify the entire chosen string. One question reveals one coordinate at unit cost. A fixed list buys all listed coordinates. A fixed order may stop once the answer is known but cannot skip a question and continue. An adaptive policy chooses the next coordinate from the answers so far. We minimize the expected number of questions among deterministic policies and require an exact answer.

A coordinate is balanced if it splits the four strings into two pairs. Count the number k of **different partitions into two pairs**, treating a split and its reverse as identical.

| k | Fixed list | Fixed order with stopping | Adaptive | Simplest optimal form |
|---|---:|---:|---:|---|
| 0 | 3 | 9/4 | 9/4 | Order with stopping |
| 1 | 3 | 9/4 | 2 | Adaptive |
| 2 or 3 | 2 | 2 | 2 | Fixed list |

**Proof.** Any useful first question splits the four possibilities either 2 and 2 or 1 and 3. In the first case, another question is needed for either pair, and a distinguishing coordinate always exists. In the second, the best continuation on three distinct possibilities costs 5/3 on average, since a useful question isolates one and another separates the pair. Thus the respective best adaptive costs are 2 and 1 + (3/4)(5/3) = 9/4.

A fixed pair identifies all four strings exactly when it gives all four answer patterns, equivalently when it yields two different balanced partitions. Three questions always suffice as a fixed list. Starting with one group, repeatedly choose a coordinate that splits some group still containing two distinct strings. Each step adds at least one group.

When k = 0 there must be coordinates isolating at least three different singletons, or two strings could never be separated. Ask three of them in order. The stopping depths are 1, 2, 3, 3. When k = 1, start with a coordinate that distinguishes the members of one of the pairs. It must isolate a singleton. Ask a balanced coordinate next, then separate the other pair. This has the same depths. A fixed order starting with a balanced coordinate cannot achieve 2 unless its first two coordinates already distinguish everyone. All expected depths are multiples of 1/4. These facts give all entries.

**Two puzzles with the same rule and the same individual question statistics.** A triple (u,v,w) imposes one rule. The first entry equals 1 exactly when both other entries equal 0. Take the coordinate order a,b,c,d,e.

    Puzzle I       (a,b,c) (a,b,d) (b,a,e) (c,a,e)
    Puzzle II      (e,b,c) (e,b,d) (b,e,a) (b,a,d)

    Feasible strings for I       01100   01110   10000   10001
    Feasible strings for II      01000   01100   10001   10110

In I the last two triples force b = c, so a is the opposite of b. If b = 1 then e = 0 and d is free. If b = 0 then d = 0 and e is free. In II, b = 1 forces a = d = e = 0 and leaves c free. For b = 0 we get c = d, e opposite to c, and a = 1. This exhausts the possibilities.

Both puzzles have the same rule, five coordinates, four constraints and four settings. Every individual question has the same yes count in both puzzles, respectively 2, 2, 2, 1, 1. Even the sorted counts of ones per string agree. In I all balanced questions make the same split. Ask b and then d if b = 1, e otherwise. In II the fixed questions b and c suffice. What changed is **which possibilities the questions separate together**.

**Pay for the choice.** To remove the tie that a more flexible method can always imitate a fixed one, suppose we must buy a mode before execution. The only choices are a fixed order with stopping or an adaptive mode with a surcharge h per instance. The executor knows the puzzle and uses an optimal policy in the purchased mode. The selector only sees the common statistics above unless it buys extra evidence. This separates deciding which capability to buy from solving the instance.

For 0 < h < 1/4, puzzle I uniquely favors the adaptive mode and puzzle II uniquely favors the fixed order. With only the common statistics, the smallest worst excess of a deterministic selector is min(h, 1/4 − h). At h = 1/8 the excess is exactly 1/8. A single bit telling whether the balanced questions repeat or cross eliminates that excess for this pair before its acquisition cost. If the bit has a fixed price, it must cost less than 1/8 to improve on the best deterministic choice at that surcharge. This is a value of information calculation. It does not show how to obtain the bit cheaply.

The first search on four coordinates missed its target. A five-coordinate search produced this pair after relabelling the second puzzle. The proof uses the displayed constraints directly. No frequency estimate is implied. For larger sets, ask how cheaply we can detect what a candidate question will split *after* earlier questions, without enumerating every possible setting.

## Appendix D · Matching the four tests of structure on the whole puzzle

The distinction between the rule itself and the entire set of feasible strings matters. The five-coordinate example establishes agreement on the rule itself. We can also require the two puzzles to match on the four operations tested on the full feasible set. One additional yes/no question suffices.

Keep all four triples of each puzzle in Appendix C. Add a sixth coordinate f, with the same rule as before. In I add the triple (f,a,d). In II add (f,b,c). Each existing string extends in exactly one way. The new lists in order a,b,c,d,e,f are

    I       011001   011100   100000   100010
    II      010000   011000   100011   101100

Both have six coordinates, five constraints, the same local rule, four feasible strings, yes counts (2,2,2,1,1,1), and sorted string weights (1,2,3,3). Even the sorted numbers of constraints touching each coordinate agree, at (1,2,2,2,3,5).

Now check the four operations in the corrected LOOK2 analysis on the **entire feasible set**. Closure means that applying the operation independently at each coordinate to any allowed strings always yields another allowed string. Neither set is closed under any of the four.

- **Minimum and maximum of two bits.** In both puzzles a and b are always opposite. Combining a row starting 01 with a row starting 10 yields 00 or 11 in these positions, both impossible.
- **Majority of three bits.** In I the first three rows produce 011000, absent from I. In II the first, third and fourth produce 100000, absent from II.
- **Sum of three bits modulo two.** The first three rows give 100101 in I and 101011 in II. Neither result belongs to its respective list.

The new question isolates a single string in each puzzle. It introduces no balanced partition. By Appendix C the three expected costs remain (3, 9/4, 2) and (2, 2, 2). The paid-mode separation at h = 1/8 also survives.

**Conclusion.** The features just matched, even taken together, cannot always choose the cheapest mode. They can still be statistically useful. The missing distinction in this pair is whether two balanced questions separate the same pairs or cut across one another. This is a result about these summaries. It leaves open whether the useful distinction can be obtained cheaply from a much larger constraint network.

### Independent check

The file [sixcheck.py](sixcheck.py) enumerates all 64 possible strings and all 720 fixed orders for each puzzle. It independently minimizes adaptive cost by recursion. Run it with Python 3.10 or later using the standard library from this folder.

    python3 -B -W error sixcheck.py

In the [reference output](sixcheck.txt), the three entries on each optima line are the minimum fixed-list cost, the best expected stopping cost in a fixed order and the best expected adaptive cost. The pair indices there start at zero. Deleting any one of the five constraints allows additional strings in each puzzle.

## Handoff for Claude after the active review

> Read Appendix D and its check first. Let the registered reviews finish. Keep the two papers frozen. Use the six-coordinate pair in Appendix D as a control. The local rule, number of settings, all one-question frequencies and the four closure flags for the whole instance match, but the optimal mode changes at a small positive price for adapting. First prove what it costs to detect the crossing of questions directly from a constraint network. Count any work spent listing possible answers. Then give two unfinished tasks uncertain correspondence and a priced way of testing it. Require a matching lower bound, a correct policy and the strongest sequential rival under the same information. Include a no-partner control. Stop that family if even the best matching policy cannot pay its bill. Start the cross-field test only if the margin survives.
