# I-2 and I-3: what is known, what AXIOM already shows, what a real test would need (2026-12-20)
Owner's words: [ideas ledger](../../IDEAS-LEDGER.md), entries I-2 and I-3. **Hypotheses, not findings.** Nothing here changes a registered experiment. Literature is from search summaries only (no paper read in full): **novelty unconfirmed throughout.** Not yet independently reviewed.

## Summary
|claim|status|
|---|---|
|I-2: a pathway's marginal value depends on what is already there, not only on its own score|**true by definition**, and measured in solver portfolios and ensemble theory|
|I-2: weak mechanisms can be combined into a strong one without the strong one as a target|**proved for classification** (boosting)|
|I-2: a system can predict a pathway's marginal value before adding it, more cheaply than adding it|open; **the non-trivial core**|
|I-2: a constructed mechanism beats the best per-instance choice among its sources, and solves instances every source fails|open in AXIOM; three internal attempts gave nothing usable|
|I-3: several interpretations can permit the same optimal action|**proved inside AXIOM** (F010, F015, populations note Q2), known outside|
|I-3: keeping calibrated weights beats committing|**a theorem when the weights are calibrated**; the open question is whether a learned system gets such weights|
|I-3: ask for information only where interpretations disagree about the action|known (value of information, query by committee). **First check:** no gain over random asking here, because the interpretations disagree on most actions|
|I-3: weigh interpretations instead of committing|**First check:** +0.3 without labels; 4 labels give +5.2. The information is missing, not the way of using it|
|Recursion: the system improves its own ability to find and integrate complementary knowledge|no non-recursive positive yet in AXIOM; premature|

## I-2. Complementary pathways
**Exact form.** Let v(S) be the value of a set of pathways S, for example the share of instances some member solves. The marginal value of p is v(S ∪ {p}) − v(S). For that coverage value it equals **P(p solves and every member of S fails)**. A pathway that is right 99.9% of the time, but only where S is already right, adds nothing; one that is right 80% of the time, on exactly S's failures, adds the most. So the hypothesis as worded is a definition, not a discovery. The worded claim is not falsifiable; the parts below are.

**Known.**
- *Solver portfolios.* A solver's contribution is measured by its marginal contribution to the portfolio ([Xu et al. 2012](https://www.cs.ubc.ca/~kevinlb/papers/2016-AAAI-portfolio-shapley-extended.pdf), as summarised there) and by Shapley values ([Fréchette, Kotthoff et al. 2016](https://ojs.aaai.org/index.php/AAAI/article/view/10440/10299)), because standalone scores overrate near-clones. The "virtual best solver" (perfect per-instance choice) is the ceiling of *selection*.
- *Ensembles.* Diversity is one term of an ensemble's error ([Krogh and Vedelsby 1994], via [Wood et al. 2023](https://jmlr.org/papers/v24/23-0041.html)); maximising it alone is wrong.
- *Constructing a strong mechanism from weak ones without a strong target* is boosting ([Schapire 1990](https://dx.doi.org/10.1007%2FBF00116037)). Its mechanism is the owner's "information in failures": each new learner is trained on the previous ones' errors. Its condition, "on every reweighting, some weak learner beats chance", **is a complementarity condition**. So in classification, I-2's constructive part is a theorem. Stacking and mixtures of experts are the standard combiners.
- *Cooperation beyond the best choice:* parallel SAT solvers share learned clauses, so the group can solve what no member would alone ([summary](https://arxiv.org/pdf/2207.13577)).
- *Learning from wrong reasoning:* recent preprints report that plausible wrong traces help language models train ([2602.03516](https://arxiv.org/abs/2602.03516), [2601.04992](https://arxiv.org/abs/2601.04992); unverified).

**What AXIOM already shows.**
|where|test|result|
|---|---|---|
|[X9-R2c](../../results/X9/READING.md)|does a learned representation know things three strong baselines do not? cross-fitted fusion, positive and negative controls|**+0.02** (flexible combiner +0.11); positive control +4.88. **Lesson: a guessing pathway "rescues" about half of any method's errors, so disagreement and rescue counts are not evidence of complementarity.** Only cross-fitted gain over a noise pathway counts|
|X8 (recounted 2026-12-20 from the committed records)|which search arms solve which families|training: memoryless search solved all 30 that any arm solved, 5 of them alone. Held-out: the only cases solved by one arm alone (2) came from the **random** library. Noise looks like complementarity|
|X16 gate 0|choose per pair between the network and Gromov-Wasserstein|perfect choice +2.6 over always-network; choice by forecast **+0.0**. Gromov-Wasserstein started from the network's match: **−9.5**, an attempt at *construction* that was worse than either source|
|[X5](../experiment_reports/X5.md)|frozen "add" plus a separately learned "undo"|solved x−y and −(x+y), which neither part does alone: a constructed mechanism. **But we supplied where "undo" may act**|
|[X6 reuse](../experiment_reports/X6_reuse.md)|remembered pieces in an exact search|the right whole composition cut search 13–33-fold; a wrong piece did not help; **composing two correct pieces was not tested**|
|[E002](../experiment_reports/E002.md), E003|learned choice of route|saving only from one kind of instance; the learned selector was about as good as a fixed rule|

So: no internal positive for *learned* complementarity; one positive for *supplied* composition; and a clear method lesson.

**Hidden costs.** Predicting a pathway's marginal value by running it on validation data already costs what adding it does; a real forecast must use something cheaper (a description of the pathway or of its errors on a small probe set). Running k pathways costs k times one; the best per-instance choice is not a method, since it needs the answer. Every arm needs equal compute.

**What would falsify it, in a defined scope.** Fix a family of tasks and a set of pathways (for example X6's tables with X6's partial accounts, or X8's programs).
- *Construction* fails if, at equal compute, the constructed mechanism does not beat the best single pathway, a learned per-instance selector, and stacking or boosting over the same pathways; **or** if it solves no more instances that every source fails than a recombination of *random* pathways does (the noise control X8 and X9 call for).
- *Prediction* fails if a forecast of marginal value made without running the candidate on target tasks does not beat (i) its standalone score and (ii) nearest neighbours among past candidates, by a margin fixed in advance, on held-out candidates.
- *Learning from failures* fails if the same system, given the failed attempts, does no better than given the same number of random attempts.

**Suitability.** Not yet a good experiment in AXIOM's current testbeds: the matching task has one action per item, and partial correctness is not structured. The right testbed has **structured partial answers**: X6's accounts of tables (law plus leftover), or programs. **Recommended place: an arm of X17**, where the "links" of the relational memory are links between pathways (which one covers which one's failures), with X17's change-of-world arm testing whether the skill of combining carries over.

## I-3. Several interpretations, and information only where it changes the action
**Exact form.** Interpretations θ ∈ Θ (here: the 48 turns). Each gives an optimal action a*(θ) (here: a partner for each item). To act, one needs only the partition of Θ by optimal action, not θ itself. With a posterior w over Θ, the Bayes action under w never does worse on average than committing to one θ, *if w is calibrated*. An extra observation is worth something only if it can change the Bayes action (value of information).

**Known.** Value of information ([Howard 1966], recorded as known framing in [F021](../../results/F021/READING.md)); query by committee, where Freund et al. note that information gain is not always the right criterion for prediction ([summary](https://link.springer.com/content/pdf/10.1023/a:1007330508534.pdf)); with losses that ignore labels, the Bayes action in mixture models is unaffected by label switching ([summary](https://eprints.lancs.ac.uk/id/eprint/26391/1/labels-sc-techrep-apr09.pdf)); weighted frames instead of one standard orientation ([Dym et al. 2024](https://arxiv.org/abs/2402.16077)).

**Already proved inside AXIOM.**
- [F010](../foundations/H1/F010.md): choosing the first step needs **no** price coordinates; knowing the whole policy needs n. Acting does not require resolving everything.
- [F015](../foundations/H1/F015.md): what priced two-world decisions recover is exactly the equivalence class that fixes the optimal first choices. Interpretations that agree on them cannot, and need not, be told apart.
- [Populations note](../foundations/X16_POPULATIONS.md), Q2 (settled for finite sets by the reviewer): optimal sets can be kept apart if and only if every closed chain preserves them.
- [Cost note](../foundations/H3/COST_OF_EXPERIENCE.md): what lowers search is the weight put on the *set* of optimal actions (V(K)), not information about the solution as such.
- **Result 4 makes I-3 necessary, not just useful, in one case.** Around a loop of populations, any reader of one surface that commits to one naming of the attributes errs somewhere. A reader that keeps several namings and settles them only when the action depends on it need not.
  **Proposition (sketch, 2026-12-20; not reviewed).** In the setting of the [populations note](../foundations/X16_POPULATIONS.md), let Hol(P₀) be the group of composites of closed chains at a base population P₀ of each linked class, and suppose it is finite. Choose c_P as in the proof of Result 1.3, now defined only up to Hol(P₀). Then the **set-valued description** D(r) = { τ(c_P(g⁻¹ r)) : τ ∈ Hol(P₀) } is well defined: two chains from P to P₀ differ by an element of Hol(P₀). The same item gets the same set on every surface. Two different items get the same set only if one is an image of the other under Hol(P₀), which for populations without atoms, and maps whose fixed points have probability zero, does not happen for independently drawn items.
  *Consequences.* (i) One standard naming is impossible exactly when Hol is non-trivial (Result 1.3), but **a set of |Hol| namings always suffices for list matching**. (ii) For acting on a rule, the remaining question is which τ ∈ Hol applies: log₂|Hol| bits, which **one labelled pair in general position settles**. In Result 4's loop, |Hol| = 2. (iii) If every τ gives the same optimal action, no label is needed: that is I-3's "several interpretations, one action" in exact form, and Q2's criterion.
  This is the discrete form of the weighted frames of Dym et al. It is also close to the reviewer's remark on list matching (finding 2 of [the theory review](../reviews/REVIEW_X16_X17_THEORY.md)). What may be new is only the reading as a cost: |Hol| interpretations to carry, log₂|Hol| bits to buy. Novelty unconfirmed.

**Tautology to avoid.** "Averaging beats committing" is a theorem for calibrated weights, so a gain of weighting over committing proves nothing new. The falsifiable claim is about a *learned* system: can it get weights calibrated enough to beat its own habit, and can it ask fewer questions than random asking for the same accuracy?

**Hidden costs.** k interpretations cost k times the inference (here 48). Calibration needs data from shifted conditions. Asking costs labels, which must be charged.

**First exploratory check** ([forecasts, fixed first](I3_CHECK.md), [code](../../experiments/ideas/i3_check.py), [scores](../../results/IDEAS/score_i3.txt)). Saved X14 network, unfamiliar families, 6 seeds × 66 pairs; the 48 turns are the interpretations; the weights' settings were fixed on trained kinds and other populations.
|changed population|level|minus `net`|
|---|---|---|
|`net` (the habit)|66.5|–|
|commit to the turn the pools favour|65.9|−0.6 ± 1.1|
|**weigh all 48, no labels**|66.8|**+0.3 ± 0.3**|
|4 labels, asked where interpretations disagree / at random|71.7 / 71.4|**+5.2** / +4.9|
|8 labels, same|73.1 / 72.5|+6.6 / +6.0|
|16 labels, same|73.6 / 73.5|+7.1 / +7.0|
|32 labels|73.9|+7.4|
|the best turn, chosen on the scored items themselves (upward biased)|76.0|+9.5|
- **Weighing without labels gains almost nothing**, though it does undo the harm of committing (+0.9 over `commit`). The unlabelled pools carry almost no information about the turn: the truly best turn gets only 1.18 times its prior weight. This fits the theorem: weights cannot be better than their information.
- **A little labelled information carries most of the gain:** 4 pairs give 70% of what 32 give. One pair carries several of the 5.6 bits that name one of 48 turns.
- **Asking where the interpretations disagree is not better than asking at random** (+0.3, +0.6, +0.1 at 4, 8, 16). The likely reason is measured: the two heaviest interpretations choose *different* partners for two thirds of the items. When almost every question is decision-relevant, choosing questions cannot help much. Selective asking pays only where most questions would not change the action.
- At home the best turn is "no turn" in only 36% of pairs, and choosing among 48 on the scored items gives +2.9. Most of that is the bias of taking the best of 48 noisy scores, not a real error of the habit.
- Forecasts: 3 of 7 true; mean Brier .174 (one half every time: .250). Q2 missed narrowly (+0.9 against a bar of 1).
**Verdict for this testbed:** *the information is missing, not the way of using it.* Neither weighting nor selective asking can create information the pools do not have. A testbed for I-3's selective part needs actions that most questions leave unchanged: rule transfer, where many turns give the same answer, or F010-type decisions, where most coordinates do not change the first step.

**What would falsify it, in X16's scope.** On changed populations, at equal label budgets (4, 8, 16): weights derived without labels are not above committing to the habit, **and** asking where interpretations disagree is not above random asking. Then the idea has no support in this testbed.

**Suitability.** Good in principle: a theory (Result 4, Q2, F015), a known remedy to compare with (weighted frames), measurable costs. **But not in X16's matching task as it stands**, where the first check found the information missing and almost every question relevant. The decisive test needs a task where most questions do not change the action, so that selective asking *could* save something. **Recommended place: a candidate gate 3 of X16 on rule transfer, after gate 2 is read, registered separately**, or a small F010-type decision problem where the relevant partition is known exactly.

## The recursive version
Recursion (the system improves its own way of finding and combining) needs a non-recursive positive first, and AXIOM has none for either idea. The roadmap's stage AXIOM-008 already says to read `~/rsi-harness` first. The measurable form is X17's change-of-world arm: after field A, is the skill of combining pathways or of asking useful questions learned faster in field B than by an equal learner starting in B?

## Recommendation for the roadmap (for the owner to decide)
1. **I-3 → candidate X16 gate 3 on rule transfer**, after gate 2. Cheap and local. The first check rules out X16's matching task as the place for its selective part.
2. **I-2 → an arm of X17**, with structured partial answers, noise-pathway controls, a learned selector, stacking and boosting as baselines, and equal compute.
3. **Recursion → after a positive for either**, as part of X17's change of world.
Nothing here is registered or started beyond the one exploratory check above.
