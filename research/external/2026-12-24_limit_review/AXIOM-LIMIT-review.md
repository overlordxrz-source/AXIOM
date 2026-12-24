# AXIOM | Independent review of the information limit

24 December 2026 · For Dimitar Vagalinski and the next AXIOM researcher  
Source snapshot `AXIOM_LIMIT_2026-12-24.zip` · Read relative paths from its root.

**Judgement.** Keep S2 and S3 with the qualifications below. Sharpen S4 to an exact result for the simulated world. Revise the growth claim and the experimental decision rules before registration. Leave the LIVE2 verdict and the small-machine stop rule in place.

**Proved** marks a deduction under the assumptions stated here. **Standard** means established mathematics or a published result. **Checked** means a computation, code inspection or reading of a stored record, with its source. **Judgement** marks my interpretation or proposed design. **Guess** marks an untested forecast. A proof here carries no priority claim.

## 1. How much does knowing the way buy? (questions 1 and 2)

### An exact answer for the example in S4

**Proved.** In `START_HERE.md` §3 S4 and `research/foundations/H3/CARRIED_OVER.md` §2b, take one hidden way, uniform among N ways, fixed for the field. Its V candidates are disjoint from all other ways’ candidates. Each new problem independently draws a uniform target within that way. There are no informative problem cues or side channels. A problem allows B distinct tries, with 1 ≤ B ≤ V. Write q = B/V. Count the successful problem in τ. Then the best achievable mean wait is

$$
\min_\pi E_\pi[\tau]=\frac{N}{q}-\frac{N-1}{2}.
$$

**Proof.** Fix the random seed and write the sequence the policy would follow if every answer were wrong. If it devotes fractions xᵢₛ of problem s’s budget to way i, survival after t problems is

$$
S_t=P(\tau>t)=\frac1N\sum_i\prod_{s=1}^t (1-qx_{is}).
$$

For fixed other rounds this expression is linear plus a constant in the current allocation. Replacing one allocation at a time by a vertex of its simplex never has to increase survival. The vertices are feasible even with integer tries. This step is important because the original solver may split a budget across ways. Equivalently, randomizing the entire budget among ways with probabilities xᵢₛ reproduces that survival curve in expectation.

With full allocations, minimize the sum of (1−q) raised to the visit counts. Moving a visit from a count at least two greater to a smaller one cannot increase the sum, by diminishing returns. A cyclic schedule balances the counts at **every** horizon. For t = aN+r, 0 ≤ r < N,

$$
S_t=(1-q)^a(1-rq/N).
$$

Summing from t = 0 gives the displayed optimum, with 0⁰ = 1. Random seeds cannot beat it. This proves first-order stochastic optimality for τ as well as mean optimality. The uniform prior and fresh redraw matter. With one fixed target repeated across problems, the product formula changes.

**Proved.** The first success reveals the way, and thereafter q is optimal. Over n problems the maximum expected number solved is

$$
1-S_n + q\left(n-\sum_{t=0}^{n-1}S_t\right).
$$

The first term counts the first hit. The remaining term counts expected later hits. Both improve as survival decreases. Thus this same schedule also maximizes expected solves. Its expected lifetime deficit relative to an informed solver tends to q Eτ − 1 = (N−1)(1−q/2). At B = 72 that is 84.55 fewer solves in expectation over a sufficiently long field.

**Checked and proved.** For N = 90, V = 720 and n = 400, the fixed-seed rerun agrees with `results/LADDER/unseen.txt`. The table separates exact expectations (rounded) from sample averages. For B ≥ V in these rows the budget covers m = B/V whole ways and m divides N. Search m previously untested ways per problem, replacing N by N/m and q by 1. This follows directly by covering at most m/N of prior mass per round.

| B | Mean first hit | Hit by 400 | Expected solves | Simulation, 300 lives | Informed expectation | Expected hidden-target bit gap |
|---:|---:|---:|---:|---:|---:|---:|
| 72 | 855.5 | 37.31% | 8.385 | 7.5 | 40 | 2,076.20 |
| 360 | 135.5 | 95.14% | 136.321 | 138.6 | 200 | 832.13 |
| 720 | 45.5 | 100% | 355.5 | 353.9 | 400 | 262.93 |
| 7,200 | 5 | 100% | 396 | 396.1 | 400 | 29.28 |
| 64,800 | 1 | 100% | 400 | 400 | 400 | 6.49 |

**Proved.** For the last column, on survival the posterior mass pᵢ is proportional to the product of miss probabilities above. The expected gap on the next hidden target is H₂(p), because disjoint supports make the probability ratio 1/pᵢ under way i. After a hit the gap vanishes. Sum Sₜ H₂(pₜ) for t = 0 through 399. The first row’s 2,128 in the note is a sample mean for this score. It is neither the information learned nor the observed transcript loss.

**Checked.** The supplied `experiments/ladder/unseen.py` already implements an optimal schedule in this world through posterior ranking and randomized ties. Its last print statement rounds N/2 too far when q = 1. The exact mean is (N+1)/2. My independent dynamic enumeration covers 44 small configurations through five rounds, including split allocations, unequal priors and unequal candidate counts. These checks support the derivation. They do not prove it.

**Judgement.** The important implication for HRLR is that better ordering alone cannot raise the expected 8.385 here under these assumptions. To beat that number reliably one needs additional information, more resources or a change to the world. This benchmark measures the value of entering informed. A learner with no clues has no structure to discover beyond the hidden index.

### Unequal weights, overlap and informative misses

**Standard and proved.** For prior weights wᵢ and disjoint uniform pools Vᵢ ≥ B, put qᵢ = B/Vᵢ. The vertex argument remains valid. The j+1st visit to way i removes wᵢ qᵢ (1−qᵢ)ʲ from survival. Merge these decreasing lists by taking the largest available term. The t biggest terms respect the required order within each list, so this minimizes survival for every t. After the allocation reduction this is classical discrete search with imperfect detection [3]. This extension concerns first success. If qᵢ differ, maximizing subsequent solves needs its own argument.

**Proved.** For overlapping supports, let pᵢ(A) be the per-problem probability of a hit in an allowed set A, with independent redraws conditional on i. Fix the seed and allow any plan down the all-miss path. Unnormalized surviving mass updates as uᵢ′ = uᵢ(1−pᵢ(A)), initially u = w. The exact minimum of E[min(τ,h)] is Fₕ(w), where

$$
F_0(u)=0,\qquad F_h(u)=\sum_i u_i + \min_A F_{h-1}\big((u_i(1-p_i(A)))_i\big).
$$

This counts one round for every still-live path. The minimization includes learning from misses. For finite actions, the increasing limit gives the infinite-horizon optimum by taking a subsequence of optimal plans agreeing on each finite prefix. It may be infinite. With informative new statements or dependent targets, track the corresponding conditional state and branch on new observations.

**Proved.** Two inexpensive general lower bounds follow. Let ρ = maxₐ Σᵢ wᵢpᵢ(A), c = ⌈1/ρ⌉, and qᵢ* = maxₐ pᵢ(A). Then

$$
E\tau\ \ge\ \max\left\{c-\rho c(c-1)/2,\ \sum_{i:w_i>0} w_i/q_i^*\right\}.
$$

The first uses a union bound on the fixed all-miss plan and sums positive survival bounds. The second gives the solver the hidden index for free. A positive-weight way with zero achievable hit rate gives infinite mean. The first bound also works using upper bounds on each preplanned round's marginal hit rate without independent redraws. For a sharper overlap bound, minimize survival separately at each horizon over nonnegative integer visit counts and sum the resulting minima.

$$
E\tau \ge \sum_{t=0}^{\infty}\min_{\sum_A n_A=t}\sum_i w_i\prod_A(1-p_i(A))^{n_A}.
$$

Separately optimal counts need not be nested, so that last relaxation gives a lower bound.

**Proved counterexample.** Two equally likely ways assign probabilities (.36,.64,0) and (.36,0,.64) to a,b,c. Budget one. Greedy always tries a because .36 exceeds .32 and misses preserve the prior. Expected wait is 25/9. Alternating b,c gives 21/8, strictly faster. Immediate probability ranking loses even on the first-hit objective once supports overlap.

### Recognising the way

**Standard and proved.** `CARRIED_OVER.md` §2b and `research/reviews/REVIEW_LIMIT_AND_RANDOM.md` §2 need a stopping and error criterion for “known after about 11,800.” A first hit, a posterior confidence threshold, correct identification with uniform error ≤ δ, and selecting a near-optimal action are different endpoints. A miss can identify a way by elimination. A hit shared by every way can supply zero evidence.

For finite menus, independent rounds and known observation laws Pᵢᴬ, group indistinguishable ways into equivalence classes. If two laws agree for every allowed menu, no adaptive policy separates that pair, giving worst-case error at least 1/2 for their labels. For a finite number of pairwise distinguishable laws, choose menus independently with positive probability on a separating family. Let Rᵢ be the joint law of menu and observation and α the largest pairwise sum of √(RᵢRⱼ) over outcomes. Then α < 1 and maximum likelihood has worst-case error ≤ (N−1)αᵗ after t rounds. Under i, the event that j ties or beats i is bounded by the expectation of the square root likelihood ratio, and a union bound finishes the proof. Shared full support generally prevents guaranteed zero-error recognition at any finite stopping time.

**Standard.** For adaptive recognition with finite expected stopping time σ, independent conditional samples and error ≤ δ < 1/2 under every way, a necessary condition for each j ≠ i is

$$
\sum_A E_i[N_A(\sigma)]D_{KL}(P_i^A\|P_j^A) \ge \mathrm{kl}(1-\delta,\delta).
$$

Here N counts menus and kl is binary relative entropy. Use the same log base throughout. Apply the transcript chain rule and coarsen to “declared i” [4]. If several ways give equally good actions, score decision quality separately. Recovering a program’s name may waste effort.

## 2. What the information limits actually say (questions 1, 2 and 5)

### S1 to S3

**Standard.** `START_HERE.md` §3 S1 and `research/foundations/H3/COST_OF_EXPERIENCE.md` Result 1 are correct for a unique target and a nonrepeating full ranking. Condition on private random coins independent of the target given K. The harmonic proof applies to uncensored rank. A capped failure collapses many ranks into a single observation. With many acceptable witnesses, the rank of the first accepted one need not identify the latent target.

**Standard and proved.** S2 in `START_HERE.md` §3 and `CARRIED_OVER.md` §2 is the mixture inequality [1]. Use proper causal probability laws on the same outcomes and contexts, a fixed prior, and the actual Bayesian prediction from the mixture. Complete unused Kraft mass with a fallback law or normalize. For any positive-weight comparator M and sequence with positive M probability,

$$
Q(x_{1:n})=\sum_j w_j P_j(x_{1:n})\ge w_M P_M(x_{1:n}),\qquad
L_Q-L_M\le b_M=\log_2(1/w_M).
$$

The probability inequality is safer on null sequences. Exogenous statements must be available to both predictors under the same protocol. The bound is pathwise even if the data came from elsewhere. Truth of M is needed for some expected-loss conclusions below. An ideal countable mixture need not be computable. The uniform prior on 90 ways costs log₂90 ≈ 6.492 bits. A fixed-length binary identifier requires seven bits. The prior charge is the invariant quantity in the theorem.

**Proved correction.** Showing every solution is sufficient for the ordinary online product of solution predictions. It is stronger than necessary. What matters is whether the next mixture prediction can be computed from available history. For example, if the observed summary determines the posterior weights and every component’s next prediction, the same full-feedback bound holds. Even when a hidden history is unavailable, the joint probability inequality for latent sequences still holds mathematically. Scoring successive hidden targets while updating only on visible events need not equal that joint likelihood. This is the precise difference behind the 2,128-bit example.

**Proved.** S3 (`CARRIED_OVER.md` §2b) survives on the newcomer’s observation process. Fix its policy including the randomness, or retain the randomized action kernels in both laws. Marginalize any hidden histories under each component. The resulting transcript law is a mixture with the same prior because each component faces the same policy. Only the common policy factors cancel. A comparator running a different policy can see completely different outcomes [2].

**Proved diagnostic.** With one target S and observed answer O from the same deterministic test at a common history, the log probability ratio for S equals the ratio in logs for O plus the log ratio for S conditional on O. On a hit the latter term vanishes if the target is revealed. On a miss it measures how differently the two predictors distribute mass *within* the excluded-from-view alternatives. Summing this identity isolates exactly the term absent from S3. Under a true component the expected extra term is a conditional KL divergence. “A miss says very little” has no general proof. A miss assigned probability one in a rare world and zero elsewhere can reveal that world at once.

**Proved counterexample.** Let two equally weighted worlds distribute the next target independently as (.4,.1,.25,.25) and (.4,.6,0,0). With B = 1 the mixture ranks a first at .4 versus .35 for b. Trying a produces the very same observations under both worlds, so the posterior never changes. S3’s gap is **zero** on every trajectory. In world two an informed solver tries b and earns **0.2n more expected successes**. Thus even perfect on-policy observation prediction can coexist with a linear decision deficit.

**Checked correction.** In `experiments/ladder/observed.py`, the negative control sets the true weight to 10⁻³⁰ before normalization. It is tiny and positive. Its own ceiling is roughly 99.64 bits, so crossing 6.492 is expected and consistent with mixture dominance. `after_review2.py` item 4 really sets it to zero and follows misses only. Label the controls separately. A genuinely impossible observation under every retained component needs an explicit rule, such as ending the score at infinite loss.

### Three bridges from information to a real bill

**Proved, pathwise.** Under S2, try Q’s B highest-probability candidates in order, and record T as tries actually spent, including B on failure. Let L = L_M + b_M in bits over n problems. Then for B ≥ 2,

$$
\#\mathrm{misses}\le\min\{n,L/\log_2(B+1)\},\qquad
\sum_t T_t\le\min\{nB,\ n+(B-1)L/\log_2 B\}.
$$

A missed candidate ranks at least B+1 and has mass at most 1/(B+1). For a candidate with surprise s, T ≤ min(B,2ˢ). On [0,log₂B] the exponential lies below the chord from 1 to B. Beyond that point the chord exceeds the cap. Sum and apply S2. At B = 1 the miss bound remains valid and every trial costs one. These are absolute bounds. Two upper bounds on separate bills cannot be subtracted to bound their difference. Prediction, ranking and verification overhead still need charging.

**Proved, S3 alone.** If the mixture gives its tried set mass at least γ > 0 on every round, a miss costs at least −log₂(1−γ) in observed surprise. Thus misses ≤ (Lᴼ_M + b_M)/[−log₂(1−γ)] for γ < 1 on that same policy. The bound can be vacuous when γ is small or the comparator predicts failure on those actions. The blanket phrase “nothing about how many problems are solved” should specify **no general small gap to a separately acting oracle**.

**Standard and proved, full feedback.** Suppose M is the true law, future targets are exogenous, both policies see the same full history, and a one-round bill including failure penalty lies in [0,C]. Both take actions minimizing predicted expected bill under their respective laws. Expected excess total bill is at most

$$
C\min\{n,\sqrt{2n b_M\ln 2}\}.
$$

Indeed each round costs at most twice C times total variation in excess conditional expectation. Pinsker, Cauchy–Schwarz and the chain rule bound expected cumulative KL in nats by b_M ln 2. This also covers lost solves with C = 1 and top-B actions [1]. For 90 equal ways and 400 tasks the bound is about 60 solves. The hidden-feedback simulation is outside these assumptions.

**Standard, own finds.** With a fixed finite set of K actions, a correctly specified Bayesian prior, stationary independent outcomes conditional on the environment, bounded observed loss in [0,C] and posterior sampling over the best fixed action A*, Bayesian expected regret is at most C√(Kn H(A*)/2), entropy in nats [5]. An action can be a whole B-try menu. This is averaged over the prior, can be loose for many menus, and assumes an exploratory policy. It supplies a useful intermediate theorem. It does not apply automatically to greedy ranking or a changing library of solvers.

### Growth, changing programs and repeated fields

**Proved correction.** The last row of `START_HERE.md` §4 and the last paragraph of `CARRIED_OVER.md` §4 need revision. A fixed program may learn, rewrite itself and grow its working state indefinitely. If that computation follows from the common history, its original prior charge still works. If it receives fresh private advice, the final state length need not pay for the advice. Give it each next independent fair bit before prediction and overwrite a one-bit register each round. It saves n expected bits against a newcomer predicting fair bits. The final register contains one bit. Charge the whole predictive rule with its inaccessible inputs, or put a prior on the path of switches and updates. A final description suffices if it reconstructs the causal predictions used throughout.

**Proved.** For a single continuing full-feedback mixture, achieving g(n) cumulative bits of advantage at horizon n requires a comparator carrying at least g(n) bits of prior charge under that mixture. For a sustained ε bits per task that is at least εn. Resetting the newcomer every field pays the charge again. A fixed bit that identifies one of two disjoint deterministic types can save one bit in each reset field, hence n over n resets. Specify the reset policy before stating a growth law.

**Proved counterexample to a broader reading.** In successive independent fields with N = 2 equally likely ways, let V increase and hold B fixed. One bit identifies the correct way. The optimal uninformed wait minus the informed wait is V/B − 1/2, which grows without bound. The relative factor stays below two and both waits increase. This separates widening absolute savings from declining absolute cost or rising speedup. Fixed code length alone determines none of these curves for arbitrary practical learners.

**Standard and judgement.** `COST_OF_EXPERIENCE.md` Result 3 concerns regular statistical prediction [8]. The familiar (d/2)log n redundancy has smoothness and identifiability conditions. A leading cumulative asymptotic alone cannot be differenced term by term without control of the remainder. No universal growth rate for cheaper computation follows. Define “progressively” using held-out tasks of matched difficulty, charged cost per verified success at fixed coverage, multiple experience checkpoints, and a fixed fresh budget. Show both cumulative net savings and changes in marginal cost. Demand that the improvement survive comparison with a learner given the same total training budget from scratch.

## 3. Ordering, representation and the next experiment (questions 3 and 4)

**Standard.** S5, `CARRIED_OVER.md` §3, is a Levin-style scheduling guarantee [6]. In ideal fractional time, a simulated program with share w finishes its T verified steps within T/w. A practical discrete scheduler needs rounding, simulation, enumeration and switching costs. Every comparator must be able to enumerate its proposals and pay for a correct check. A predictive distribution in S2 need not be such a program. An irreversible experiment on one physical system cannot generally be privately simulated for every program. The S4 prior draw also needs a feasible finite implementation or a timeout so a nonterminating draw cannot consume all future rounds. Conditional success probability ≥ wq after each unsuccessful past suffices for the geometric bound. Marginal success ≥ q alone is inadequate under dependent failures.

**Proved.** S6 in `START_HERE.md` §3 and `CARRIED_OVER.md` §5b is correct as a statement of behavioral equivalence. Given the public input, history, seed and no feedback except acceptance, simulate the policy down the all-wrong path to recover its ordered list up to stopping. Repeats and voluntary termination may occur. The list produces the identical first-hit transcript on every target. A solver may still have invented a representation inside. Counting tries cannot identify that process against an unrestricted order generator.

**Judgement with counterexample.** The three proposed exceptions are useful design levers. They are neither an exhaustive taxonomy of tests nor individually sufficient evidence of invention. A set query with a hard-coded answer strategy can improve performance without any learning. Charging computation does not prevent an order generator from using the very same internal representation. A size-restricted output language changes feasibility. Restricting the *class of order generators* is distinct. For instance, an orderer forced to ignore a public type bit loses to an orderer that conditions on it even when both can write both answers, computation is free, and feedback is binary. That comparison measures the conditioning restriction. It still cannot show autonomous invention. Direct interventions inside a solver can test a mechanism while leaving all three listed conditions unchanged. They change the evidence available to the experimenter.

**Judgement.** My first choice is charged computation, paired with a frozen representation interface and a causal intervention. Universal expressibility does not imply that a specific learner has a usable operation. Give “unavailable” a stricter, auditable local meaning by specifying which intermediate operations the initial solver can call, the maximum size of a composition, and which state crosses fields. On a bounded instance class one can enumerate the initial grammar or prove a lower bound. If only a baseline timed out, report that observation.

### Proposed capability-3 test

**Judgement.** Use small map-planning problems with corridors and junctions. A path is always writable as elementary moves and is checked in the original map. Give the learner generic tools for comparing, grouping and composing finite objects. Withhold the target transformation. A possible learned representation contracts repeated corridors into weighted edges and expands the resulting path back into moves. Use this example as an evaluator’s reference and keep it out of the learner’s instructions. A hand-coded contraction arm tests whether the world rewards it.

1. Freeze the grammar, map generator, primitive costs and solver before training. Separate training maps, fresh topologies with shuffled symbols, and negative controls with few compressible corridors. Score shortest valid paths or a fixed approximation criterion.
2. Require an exported transformation, a decoder and a check of legality and cost preservation. Show from logs that the learner constructed the transformation. A menu choice from prewritten transformations shows selection.
3. Compare fresh search, a learned ordering on the original map, retrieval, equal-compute search over generic transformations, and the supplied transformation. The strongest comparator gets the same underlying primitives and budget. Charge all construction, training, failed trials, decoding, storage and verification.
4. Freeze the artifact, wipe instance-specific memory, and transplant it into a fresh solver. Compare with removal, a same-size irrelevant artifact and an order-only replay. A replay made from future answers is diagnostic only. Report which operations disappeared and the total bill at matched correctness.
5. For capability 4, transfer only the updated **builder**, wipe the artifacts too, and test discovery of a different transformation on unseen families. Compare with original and equally trained builders. Reject a claim of acceleration if a cached transformation or extra search budget accounts for it.

**Guess.** A compact artifact that changes how many operations must be performed will be easier to diagnose than a small difference in theorem closure rates. A first failure would also teach us whether the grammar, learning rule, or opportunity for compression was missing. No result from this proposed study exists.

## 4. Complementarity and the evidence (question 6)

**Checked.** `experiments/loop3/LIVE2.md`, “Outcome of part B,” and `results/LOOP3/live2/union_diagnostic.txt`, part B, report 246 memory wins and 239 cosine wins with overlap 89, giving union 396. The registered replacement comparison stays dropped. The exploratory comparison of pairs yields (122−68)/6,202 = 0.871 extra per 100, strict (90−54)/6,202 = 0.580. These are arithmetic checks of reported counts. No LIVE2 rerun or rescore was performed. Different coverage is compatible with ordinary search diversity.

**Checked.** I regenerated `results/NEVER/pairs2.txt` and `pairs3.txt`, joined the rows by cohort and machine index, and compared the product with the two-place exits control. “Only” below is relative to that one rival. Sizes sum the reported classes across both orientations.

| Cohort / last cells | n | Pair only | Solo only | Both | Neither | Pair smaller / equal / larger |
|---|---:|---:|---:|---:|---:|---:|
| Open / 3 | 167 | 10 | 42 | 83 | 32 | 163 / 1 / 3 |
| Open / 4 | 96 | 11 | 20 | 51 | 14 | 52 / 1 / 43 |
| Hard / 3 | 228 | 4 | 53 | 21 | 150 | 225 / 1 / 2 |
| Hard / 4 | 228 | 10 | 44 | 30 | 144 | 177 / 4 / 47 |

**Judgement.** Change “at equal size” in `START_HERE.md` §5 to “at similar median size” for the 96-case comparison (54 versus 56). Neither matched medians nor matching class counts establish equal generating and checking work. All 11 pair-only cases in that row were covered by at least one of the four expanded single-source controls collectively, according to `pairs3.txt`. A four-way oracle union is no equal-cost competitor. For the hard four-cell row two cases escaped all four expanded controls. Preserve them as exploratory diagnostic cases.

**Checked.** In `experiments/never/pairs2.py`, `grown` may return at K = 60 even if the requested size is unmet. The size log records only the first of six random draws. On the first draw I found no smaller summed blind product in the four cohorts. Log every realized size, both construction and checker moves, and any cap exceptions before claiming matching. The 167-case random comparison uses medians 35 versus 46. These are important qualifications to the corrections in `research/reviews/REVIEW_LIMIT_AND_RANDOM.md` §5.

**Checked.** `results/NEVER/READING_RUNGS.md` §2b was reproduced for the central comparisons. Random 177 versus supplied 173 at the stated mean move cost, with 190 of 190 random proofs confirmed at full budget and zero false positives among 172 stopping controls. Enlarging the room gave supplied 208 versus random 187 at the revised mean cost. The five late stops also reproduced. The random generator charges the retained description length and checker moves. Rejected construction draws and all actual CPU work are not included in this proxy. In `blindcost.py` size selection uses the opposite half, while mean-cost caps are fitted on pooled data. The bootstrap holds caps and selection fixed. Describe the interval as conditional. `blindcheck.py` can accept a success on a last over-budget call. I found zero such overshoots among successes on the six original `blindcost.py` grids.

**Checked.** In `experiments/never/redraw.py`, 508 test rows are 254 distinct machines evaluated twice. At 10,000 moves the stored arm wins 241 versus 189. The four training charges total 56,588,880 moves versus 2,733,019 saved in capped evaluation across the 508 rows. At the observed mean saving of 5,380 moves per evaluation, an individual 10.84–17.45 million move training bill would take roughly 2,015–3,245 comparable future evaluations to repay if the gain persisted. That last extrapolation is a **guess**. Split reuse and dependence matter.

### Before registering the fresh test

**Judgement.** `research/designs/COMPLEMENTARITY_CONFIRMATION.md` §§1–8 is promising. I would make the following changes before committing to a large run.

| Section | Required change for the proposed inference |
|---|---|
| §§1–3, D | Choose and match D on separate calibration files or domains, then freeze it. Selecting the nearest solo count on evaluation data can distort a paired comparison because solo success contributes to pair success. Predefine tolerances and report a failed match as inconclusive. Measure ranking diversity and the overlap of successes as diagnostics. Matching too directly on successes shared with C preselects the very outcome being tested. |
| §§2–3, Q | Failure to beat shuffled memory cannot assign the gain to popularity. Add a frequency-only arm, a no-store arm and repeated query-shuffles preserving available facts and time order. Test equivalence with a practical margin before claiming little added value from query-specific links. |
| §3, cost | Equal engine steps plus unequal preparation creates unequal total cost. Freeze a common total budget, subtract preparation, and count training, proof verification, failed retrieval, timeouts and all tuning. Also report engine-only performance. Give a concrete schedule for the shared first attempt, two ordinary attempts, long arms and mixed arms. Count every D candidate in the study budget. |
| §§2–3, form 2 | For the primary comparison use all common eligible problems. Record for each pair a binary event that the mixed attempt verifies, both full solos fail, and the proof uses source-exclusive material from both. Compare paired rates on that same denominator. Report the subset where all three solos fail as a diagnostic. Report unconditional verified solves at equal cost too. |
| §§2–3, mechanism | Freeze list ordering and deduplication. Use a proof checker and trace actual dependencies, including indirect imports. Remove each source’s unique facts separately, replace with matched irrelevant facts, and replay with equal work. A used premise need not be necessary. Failure to reprove at finite budget demonstrates operational dependence only. |
| §§4–5, power | Freeze file/domain selection, prior access, dependency order, duplicates and leak checks. Hold calibration data out, including close dependencies. Specify whether the estimand weights problems or domains. Use a paired clustered design and simulate domain heterogeneity, file sizes, arm discordance, pilot uncertainty and joint success rules. Five domains alone give weak evidence about broad transfer. |
| §§5–6, decisions | Separate statistical superiority from practical value. An interval [.05,.25] per 100 excludes zero and lies below .3. Report “positive, below the practical threshold.” Define an inconclusive zone and a threshold for an unusable H control. If D fails to qualify there is no D-based stop. Predefine the primary contrasts and joint error rule. |
| §7, interpretation | A win can show the tested memory helped against these rivals. A loss can bound the benefit attainable by this implementation here. Neither establishes that memory in general is necessary or dispensable. Form 2 in this protocol need not precede all forms of reusable abstraction. |

**Checked and judgement.** With a nominal two-sided 95% interval, 90% power, standard error .23 per 100 at 6,202 eligible problems and unchanged clustering, n = 6,202[(1.960+1.282)×.23/.29]² ≈ 41,000 across about 2,095 files. The arithmetic holds for that single comparison. A 200-problem speed pilot at a 0.29-point difference has an expected net contrast of just 0.58 cases. Use it for feasibility. Power the rare joint-proof endpoint separately using blinded discordance estimates or a range of plausible rates. Never interpret a wide interval as evidence for equivalence.

## 5. Other statements and prior art (question 7)

**Proved.** S7 in `research/ideas/WILL_MEMORY_HELP.md` §1 works for the defined ideal fractional cost minₐ Tₐ/wₐ and expected log cost. With fixed tie resolution, let J finish under signal-conditioned shares w, and let r be its conditional distribution. A blind allocation equal to the marginal distribution of J pays at most Tⱼ/P(J). The expected log advantage is bounded by I(J;φ) minus the mean KL divergence from r to w, hence by I(J;φ). Assume finite relevant log costs and normalize shares. The factor-two alternating schedule works discretely for two interruptible streams. The exact mutual-information statement does not automatically transfer to arbitrary integer scheduling, switching fees, changed streams, or arithmetic mean costs.

**Proved correction.** For S8 and `research/ideas/I2_I3_THEORY.md` Propositions 3–5, zero conditional entropy on a finite alphabet gives an almost-sure decoder on the distribution's support. To assert success everywhere, require every admissible observation fiber to have a single target. For multiple valid outputs require a nonempty intersection of acceptable outputs on each fiber. A unique target is then unnecessary. Proposition 4’s permutation argument is correct for the specified neutral final-answer rules. Proposition 3’s displayed Fano corollary divides by zero for binary labels. Use H₂(Y|Z) ≤ h₂(Pₑ)+Pₑ log₂(|Y|−1), or invert binary entropy on [0,1/2] for the optimal binary decoder. Proposition 5’s indistinguishable-world argument needs the relabeled twin to remain admissible and observationally identical. Three conditionally independent sources alone do not ensure identifiability for arbitrary alphabets and ranks.

**Standard and judgement.** These sources identify close prior work. This was a targeted check of primary literature, with some items checked only through abstracts or relevant sections. It cannot certify novelty.

1. **S2 and full-feedback decision losses.** M. Hutter, [Optimality of Universal Bayesian Sequence Prediction for General Loss and Alphabet](https://www.jmlr.org/papers/v4/hutter03a.html), 2003. The pointwise log bound needs only mixture dominance. Stronger expected-loss theory is already established.
2. **S3.** J. Leike and coauthors, [Thompson Sampling is Asymptotically Optimal in General Environments](https://arxiv.org/html/1602.07905v2), 2016, setup for a policy interacting with a Bayes mixture. Applying mixture dominance to the common-policy transcript gives S3 directly. No optimal-control theorem is needed.
3. **S4 and S6.** J. Clarkson and coauthors, [Computing Optimal Strategies for a Search Game in Discrete Locations](https://arxiv.org/html/2305.10342v1), §2, equation (1) and the discussion of search sequences. The fixed-prior, unit-cost index specializes to wᵢqᵢ(1−qᵢ)ʲ. The hidden object is the way. A visit is one problem devoted to that way. The budget-splitting reduction above explains why this prior problem applies to the AXIOM example. S6’s all-miss observation is elementary. A no-free-lunch theorem would concern a different claim.
4. **Recognition.** E. Kaufmann, O. Cappé and A. Garivier, [On the Complexity of Best-Arm Identification in Multi-Armed Bandit Models](https://jmlr.org/papers/v17/kaufman16a.html), 2016, Lemma 1. The change-of-measure argument applies to fixed observation menus under the stated assumptions.
5. **Partial feedback and total cost.** D. Russo and B. Van Roy, [An Information-Theoretic Analysis of Thompson Sampling](https://www.jmlr.org/papers/volume17/14-087/14-087.pdf), 2016, especially §6.3, Proposition 3. Their action-count factor distinguishes decision regret from the plain log-loss bound.
6. **S5.** L. Levin, [Universal Sequential Search Problems](https://www.mathnet.ru/ppi914), 1973, and J. Schmidhuber, [Optimal Ordered Problem Solver](https://arxiv.org/abs/cs/0207097). Universal scheduling and reuse of previous solutions predate AXIOM. The ideal exact factor depends on the scheduling model.
7. **Transfer.** M. M. Mahmud and S. Ray, [Transfer Learning using Kolmogorov Complexity](https://papers.nips.cc/paper_files/paper/2007/hash/b83aac23b9528732c23cc7352950e880-Abstract.html), 2007. Conditional description length is a precedent for measuring related tasks. Their framing alone does not establish a saving on AXIOM’s fully charged bill.
8. **Growth.** B. Clarke and A. Barron, [Information-Theoretic Asymptotics of Bayes Methods](https://www.stat.yale.edu/~arb4/publications_files/Information-TheoreticAsymptoticsOfBayesMethodsIEEEIT.pdf), 1990. The regular parametric result is a redundancy law under assumptions.
9. **S1 context.** I. Sason and S. Verdú, [Improved Bounds on Lossless Source Coding and Guessing Moments via Rényi Measures](https://arxiv.org/abs/1801.01265), 2018. Guessing moments and rank have an established literature. I did not establish historical priority for the exact harmonic inequality.

**Judgement.** The most informative next result would show what a transferred builder can invent after its products have been removed, how the invention changes the work required, and whether the entire training bill is earned back on unfamiliar tasks. The exact 90-way calculation is a calibration case for that research. Neither it nor the reproduced counts establish capabilities 3 or 4, a universal optimal representation, or a proof of the Vagalinski Conjecture.

## 6. Audit scope

**Checked.** I used the supplied export in an isolated working copy. All seven comparisons from `python3 run_checks.py quick` matched. I separately ran the two additional random-description comparisons and four exploratory result generators, all matching their respective stored text. The five late stops matched. See `REPRODUCE.md`, `check_limit.py` and `results.txt` in the companion package. The checker uses independent calculations for the mathematical examples and reads regenerated rows for the experimental cross-tabs. Reproduction of the supplied code can carry over its design flaws. I did not rebuild the entire chain from original corpora, audit the soundness of every C/C++ checker, rerun or rescore LIVE2, access the live Mac, register a study, or change the project.
