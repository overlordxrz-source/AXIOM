# Independent review of the pair-witness assessment (22 December 2026)

**Reviewed:** `research/assessments/2026-12-22_PAIR_WITNESSES.md` as committed in `efb9f9b` (sha1 `2237b12c`), with the note and checker it assesses, `experiments/pairs/p1` to `p6` and `results/PAIRS/p1` to `p6`. The reviewer shares no context with the author. All numbers marked "mine" come from my own code with fresh seeds. Pair weights are exact in the threshold (no threshold grid), except where I repeat the note's own grid (F8) or say otherwise. An AI reviewer wrote this; no human has checked it.

**Overall verdict: established with caveats for the mathematics of the bounds, not established for the reading.** The pair formula, the randomised-insertion extension, the 2δ bound, the inversion bound and the carried-proof bound are all correct. I also reran copies of P1 to P6 and the supplied checker in a scratch directory: all six outputs are byte-identical and the checker passes. But one count is wrong, one formula is wrong, the "exactly when" table is wrong as a set of equivalences, one question called open can be settled negatively, and the main positive ("carry a policy with its proof") was tested without the control that decides it. In P6 the source is itself unrelated to the target, and there the carried proof does no better than the proof of any other problem. So P6 could not test the idea either way. My own check on *related* problems favours it (F1).

## 1. Verdict per claim

|claim|verdict|
|---|---|
|(a) Pair formula for F010|**established**|
|(b) It also holds with randomised insertion, for a fixed deterministic question policy|**established with caveats**: the pair weights are different numbers|
|(b′) "Randomising the *questions* remains open"|**now settled, negatively, for the pair formula** (three lists, two prices, one read)|
|(c) 2δ bound and tightness|**established**, also inside F010|
|(d) Inversion bound, "never exceeds 2δ"|**established**. It is the note's own bound after the best relabelling of the source weights|
|(d′) "Zero whenever the two problems rank their conflicts alike"|**established with caveats**: false if the target breaks a tie of the source|
|(e) Carried-proof bound, duality, never worse than inversion|**established**|
|(e′) The table of medians shows that carrying the proof is useful|**not established**|
|(f) Groups of at most as many worlds as actions; pairs for yes/no|**established**, for worst-case loss|
|(g) The four "exactly when" conditions|**wrong as equivalences** (all four rows)|
|(h) 1 − (1 − 1/S)^E|**wrong** for "E different" answers; it should be E/S|
|The note's sentence on bit counts is false|**established**|
|97% (5,882 of 6,078)|**number established, reading with caveats**: true of the 2δ line in this grid; most of it is a difference of units, and it does not carry over to small changes|
|"189 of them cannot be dropped"|**wrong** for two reads: 61 rows suffice. 70 of the 189 are not conflicts at all|
|Sizes of the smallest proofs|**established** (3, 3, 3, 4, 4), but the comparison with the number of pairs is misleading|
|P4: a narrow window around six lists|**established with caveats**: only against rivals that ignore the position weights|
|"An exact and nontrivial sufficient condition" for the conjecture|**exact yes, nontrivial no**: it holds by construction|

## 2. Findings, most serious first

### F1. The carried proof is not shown to be worth carrying: the control is missing
P6 draws the source weights and the target weights independently, so source and target are unrelated problems on the same grid. P4 used a "table of another problem" as control; P6 has none. I added it (400 transfers per column, exact thresholds; medians as a share of the worst possible loss):

|bound on the excess of the old policy|same lists|other lists|
|---|---|---|
|true excess|.246|.217|
|inversion bound|.659|.735|
|**no proof at all**: the old policy's own loss on the target|.432|.391|
|its own carried proof (the assessment's gap)|.333|.353|
|**the proof of another random problem**|**.322**|**.353**|
|one fixed proof, from equal weights, used for every problem|.312|.324|

- The carried proof is no better than a foreign one or a fixed one. So the table does not support "carry a policy to a new problem together with a short proof that it is good" as something that depends on the policy or its source.
- Most of the improvement over the inversion bound (.659 to .432, .735 to .391) comes from evaluating the old policy on the target, which the inversion bound does not do. The proof adds .10 with the same lists and .04 with other lists. With other lists, the proof's lower bound is 0 in 57% of transfers, so it says nothing there.
- The inversion bound is, in the median, weaker than the trivial bound "the excess is at most the policy's own loss".
- "The proof confirmed that in 19% of those" is about 3 cases of 16 in each column. Mine: 12 of 32 and 2 of 39.
- **In fairness to the idea:** when the target is a *changed version* of the source, the source's own proof does matter. With every weight moved by at most 20% (log scale), the median gap is .000 with the own proof, .066 with a foreign one, .037 with the equal-weight one; with at most 100%, .046, .087 and .072. That is the experiment that supports the idea, and the assessment does not contain it.

*Correction.* Add the foreign-proof, fixed-proof and no-proof rows. Replace "what works is *knowing how badly*" by: "On unrelated problems the gap comes from evaluating the old policy and from any valid proof, not from the carried one. On moderately changed problems the carried proof is better than a foreign one (reviewer's check)." Mark the "Yes" in the summary table as untested by P6.

### F2. "189 of them cannot be dropped" is wrong
Two independent errors, at four prices and five levels:
- The "213 distinct conflicts" include 70 rows that are a single list paired with itself, with weight 0. They are not conflicts. There are 143 distinct conflicts, and 119 of them survive the script's domination test.
- That test asks whether *one other row* makes a row redundant *for every budget*. The sentence is about two reads. By the assessment's own remark, a two-read loss is the heaviest row consistent with a transcript, so one heaviest row per transcript is enough: at most 90. The exact minimum is **61 rows** (72 transcripts have positive loss; solved to optimality).

So 2,485 pairs compress to 61 rows without changing the loss of any two-read policy. "In size, somewhat; in use, no" is therefore too negative on size. "At two reads has more entries than there are ends" is true only of the uncompressed table (143 against 90); and for all budgets together there are 321 ends, more than the 143 conflicts. "Only 8 decide what the best policies must do" is right for undominated conflicts above the best value, but 3 of those 8 already fix the set of best policies. In this example half of all policies (486 of 972) are best, so it is a poor example for that sentence.

*Correction.* "2,485 pairs give 143 distinct conflicts. For policies of every budget, 119 are not made redundant by another single one; for two reads, 61 suffice, against 90 possible outcomes."

### F3. The formula 1 − (1 − 1/S)^E is wrong as worded, and cannot give the quoted 69%
If the combinations end in E *different* answers and the right answer is equally likely to be any of S, the chance that it is among them is **E/S**. The printed formula is for E independent draws *with repetition*. In the toy S = 97, so E ≤ 97 and the formula can never exceed 63.4%, below the 69% it is said to explain. In my rebuild of the toy, some wrong combination gives the right final answer in 74.8% of cases; the mean of E/S is 75.0%; the mean of the printed formula is 51.5%.

Two wording errors as well. An answer that passes is not a "wrong answer": it is the right answer reached by a wrong combination. And the probability is that *at least one* wrong combination passes, not that "a wrong combination passes".

*Correction.* "If the wrong combinations end in E different final answers and the right one is equally likely to be any of S, at least one wrong combination passes with probability E/S."

### F4. The table "possible / identifiable / learnable / worth it" is not a set of equivalences
It is introduced as "the exact conditions" with "exactly when". Every row has a counterexample, and three rows contradict the project's own files.
- **Possible, "exactly when" coverage.** *Not necessary:* let two sources hold bits Z₁ and Z₂ with answer Z₁ xor Z₂; neither has any part right, yet the answer follows. A source that always reports the answer plus one is never right and always decodable. `I2_I3_THEORY.md`, Proposition 3, already gives the true equivalence: a combiner exists exactly when the internal states determine the answer. Coverage is equivalent only to "the truth is among the recombinations", which is its definition. The row also drops condition C of the reassessment (steps can be run again on another source's state), which a chain of steps needs.
- **Identifiable.** *Not necessary:* two sources of known reliability break ties (the theory note's own table: 20.1% against 6.7%), as do known constraints between parts. Proposition 5 lists both "known structural constraints" and "knowledge carried over from tasks where targets were available"; the table omits both and then cites Proposition 5 for "otherwise". *Not sufficient:* three independent sources above chance identify, generically and from many instances, *how reliable each source is*, not the answer to a given problem. With three equal sources the theory note solves about 15% of all-fail cases.
- **Learnable.** *Not necessary:* the reassessment's control C5b still gained 23% with unrecognisable kinds, and a rule such as "trust the source with the highest confidence" can be learned without recurring kinds. *Not sufficient:* "one checked success" says little when reliabilities are below 1. "Learnable" is never defined.
- **Worth it.** *Not an equivalence:* running all m sources, aligning them, and the chance that coverage fails must be charged too, and expected cost matters, not only the worst case. With coverage guaranteed, k(m − 1) part checks suffice.

*Correction.* Replace "The exact conditions" by "Conditions that help, in the setting of the toy; none is shown to be necessary or sufficient in general", "exactly when" by "for example when", and withdraw "Otherwise two different truths fit the same evidence".

### F5. "Exact and nontrivial sufficient condition" for the conjecture
*"Two problems share their best question policies whenever their conflicts correspond and are ranked alike, even if every answer and every loss differs."*
- **It holds by construction.** "Correspond" already assumes that every policy leaves corresponding conflicts unresolved in both problems. After that, the statement says that the minimiser of a maximum depends only on the order of the weights. That is the standard bottleneck fact, as section 2 of the assessment itself says. The owner's instruction for this conjecture is to pursue nontrivial invariants, "explicitly excluding properties that hold by construction". So the headline "which confusions matter more than which" is a restatement of "worst-case problems are ordinal", not a finding about reasoning. What would be nontrivial is a pair of independently defined problems whose conflicts turn out to correspond, or a cheap way to find the correspondence. Neither is shown.
- **"Ranked alike" is ambiguous and matters.** If the source has two equal conflicts and the target makes one heavier, the inversion is positive and a best source policy can fail. This is exactly the example that shows 2δ is tight. If the source separates two conflicts that tie on the target, the inversion is 0. For "share their best policies" (equal *sets*) ties must agree both ways. A conflict that is absent or weightless on the source must be so on the target.
- **"Even if every answer differs" is ambiguous.** The *final decisions* may differ. If "answers" is read as answers to the questions, the sentence is false: those must correspond one to one, as the note's own three-bit example shows.
- **It needs no pairs either.** The assessment says of the 2δ bound that "it needs no pairs", because it is a statement about losses at the ends of policies. The same is true, word for word, of improvements A and B and of this headline, and the version with leaf losses has the weaker hypothesis. The objection is applied to the note and not to the author's own statements.

*Correction.* "In a finite worst-case problem the set of best question policies depends only on which conflicts each policy leaves and on the weak order of their weights, ties included. This is a standard property and holds by construction. Final decisions and the sizes of losses may differ; the answers to questions must correspond."

### F6. "Randomising the questions remains open" can be settled, negatively, for the pair formula
Take two prices, weights (1, 1), one read, and a fair coin that decides whether a₁ or a₂ is read. The decoder sees the coin, the value and t, and may insert at random. Lists (0,0), (0,1), (1,1). At t = 1/2 the first two are confused when a₁ is read and the last two when a₂ is read; the middle list pays in both cases. The three lists together cost **1/6**, every pair at most **1/8** (by hand: a confusable pair costs t(1 − t)/2 at threshold t; and by linear programs over 49 thresholds).

With a *fixed* slot per transcript it also fails: three prices, weights (4, 2, 3), a fair coin between reading a₂ and a₃, lists (½,¾,¾), (½,½,1), (0,½,¾). In exact arithmetic the three cost 2/3 at t = 1/6. The worst pair costs 1/2 over 481 equally spaced thresholds; the losses change with t at a rate of at most 9, so no threshold in between gives a pair more than .51. The reason is general: the loss is then a sum over several separate decisions, so the problem no longer lives on a line.

*Correction.* Replace the sentence by this counterexample. What stays open is the *value* of randomised readers, which the F010 paper lists.

### F7. P4: the window exists, but the table hides the stronger rival and shows an unequal control
Own implementation, 30 fresh libraries of 40 stored problems, 100 targets each, all lists possible (mean excess):

|lists seen|best on average|trial, ties by average|table, ties by average|foreign table, ties at random (as shown)|foreign table, ties by average|match weights|**read the weights off, then solve**|
|---|---|---|---|---|---|---|---|
|3|.234|.240|.229|.301|.245|.090|**.000**|
|6|.234|.229|.172|.304|.278|.090|**.000**|
|12|.234|.083|.128|.305|.293|.090|**.000**|

- The window at six lists is real against the first two rivals: the table is better by .063 ± .010 and .057 ± .011, with intervals over libraries. At three lists it is worth .006 ± .005, practically nothing, as the assessment's own .232 against .232 shows.
- **The decisive rival is missing.** The P4 header says that the position weights can be read off the seen losses. A single seen list is enough, because neighbouring slots differ by λ_j(a_j − t). Whoever knows the weights can solve the problem on all 35 lists and has zero excess in the displayed setting, and .010 when only part of the lists is possible. So in this testbed the table is never the best use of the data.
- "A plain match of parameters … beats the table at three and six" understates it: it also beats the table at twelve (.125 against .150 in the assessment's own table).
- The displayed control breaks ties at random while the displayed table arm breaks them by the average. With equal tie-breaking, most of the contrast at three lists disappears (.245 against .229). At six and twelve the control still separates clearly, so "the help comes from the right table" stands there.
- The published intervals are conditional on one library. Example: "trial+general minus trial+inversion" at twelve is −.0235 [−.0384, −.0086] in P4; over 30 libraries I get about +.005.

*Correction.* "Among methods that do not use the known form of the loss, the table helps around six lists. Reading off the weights and solving is exact here from the first list on."

### F8. The 97% figure is right, but it does not show what is said
I reproduce 5,882 of 6,078 exactly, and for those cases "it could not have failed" is literally true of the 2δ line. The general conclusion ("almost always too weak to say anything") does not follow.
- **Most of the 97% is units.** The three weight sets sum to 7, 3 and 9 sixteenths. The note asks for losses "in the same units". After one common factor per transfer, 2δ is at least the worst possible loss in at most 33.6%, not 97% (the factor was found by a scan, so the true share can only be lower).
- **"Almost always too weak" is true only of large changes.** With four prices and four levels, the median 2δ as a share of the worst possible loss is .046, .086, .179 and .439 when the weights move by at most 5, 10, 20 and 50% (log scale), and 1.39 for unrelated weights. It is below the policy's own loss in 93, 84, 46, 6 and 0% of cases.

*Correction.* "The 2δ bound is useful for small changes of the weights (up to roughly 10 to 20% here) and says nothing for unrelated weights. In the checker's grid the 2δ line alone was vacuous in 97% of cases, mostly because the three weight sets have different totals."

### F9. "Three improvements" take more credit than they should
- **A is a corollary of the note.** A best source policy stays best after any nondecreasing relabelling φ of the source weights. Apply the note's 2δ bound to φ(W_source) and choose the best φ, namely φ(x) = half the sum of the largest target weight among rows of source weight ≤ x and the smallest among rows ≥ x, with the empty conflict counted as a row. Then 2δ equals the largest inversion exactly (400 random tables, difference 1e-16). It is a good sharpening, and should be presented as that.
- **B's proof is the note's adversary tree.** The note's section 3 says: for every first question there is a reply after which the remaining budget cannot remove all excessive conflicts; recurse until a pair survives; "this gives a checkable adversary tree". The set of pairs at its leaves *is* the "small set of conflicts of which every policy leaves at least one unresolved". The assessment credits Edmonds and Fulkerson but not the note. New relative to the note is only the reuse on a second problem.
- **"Tiny … for problems with 55 to 630 pairs" compares with the wrong number.** For two reads and n prices a smallest proof has at least 3 and at most n(n − 1) conflicts, *whatever the number of pairs*. At least 3, because two conflicts can always be separated by two fixed reads. At most n(n − 1), by taking one conflict for each first question (with its bad reply) and each second question. That is 3 to 6 for n = 3 and 3 to 12 for n = 4.
- **C, for yes/no with zero-one loss, is already in the note** (section 2: "Binary classification with zero-one loss also satisfies it"). The extension to any two-action loss is correct. The interval argument, the convexity argument and C are all Helly's theorem in dimension one or its finite analogue; the text should name it.

### F10. The roadmap item "look for these small sets at general n and k" follows in a few lines from the F010 paper
*This set of K + 1 conflicts is my addition, not a statement of the paper.* Take the paper's worst input w* (section 5) and these **K + 1 conflicts**: for each k ≤ K, the two lists that agree with w* except that a_k is lowered to w*_{k−1} or raised to w*_{k+1}; and the two lists that agree with w* up to K and are then constant, at w*_K or at 1. A reader that meets w* either skips some k ≤ K, and that conflict survives, or reads exactly 1 to K, and the last one survives. I checked in exact arithmetic that all K + 1 weights equal F(n, K) for all 21 cases 2 ≤ K < n ≤ 8. In general the first K weights are 8F·2^{k−1}·2^{−(k+1)}/2 = F, and the last is the paper's identity (iii). K + 1 is also the smallest possible size, by the argument in F9. This gives a shorter proof of the paper's lower bound than its case analysis. It deserves its own review before use.

### F11. "Can solution structure be seen before there is a solution? Here, yes"
The heaviest unresolved conflict is the loss *if one stops now*. It is not "the loss that can still be guaranteed" when reads remain; that is the value of the remaining game. It is also not an early signal. In the note's puzzle B, along the all-zero word, it is 1 after zero, one and two reads and 0 after the third: it moves exactly when the problem is solved. It is the visible score, not something seen before it.

*Correction.* Replace "yes, in an exact sense" by "only as the loss if one stopped now, which can stay flat until the last read".

### F12. F015 is misdescribed
The assessment says F015 "already showed that distinctions without the actual answers are not enough". F015 says that they do not determine the full partitions or the physical answers, but that they **do** suffice "for universal optimal values and root actions, even for multivalued tests". The difference from the note's masks is that F015 keeps the names of the worlds. The sentence should be corrected.

### F13. Two forecasts of P4 are not reported, one of them a miss
Comparing section 5 with the script headers:
- "inversion beats 'general' at 6 lists by an interval above 0 (.6)": **missed** in the setting the text displays (+.0187 [−.0065, +.0439]) and just held in the other (+.0213 [+.0003, +.0424]). Not mentioned.
- "the re-dealt table is no better than random (.8)": roughly held (.307, .296, .303 against .307). Not mentioned.
- Two hits of P3 (.99 and .9) are also omitted, which is harmless.

All other forecasts are reported, and the misses are reported fairly. Counting the "under 10% remain" forecast as uninformative is stricter than necessary.

### Smaller points
- With randomised insertion the pair weights must be recomputed. They fall in 72% of my random sets. "The pair formula also holds" should add "with its own pair costs"; the note's table does not carry over.
- "Always has a proof of the form" needs the best value to be positive. At value 0 there is no such set and none is needed.
- The unsorted control subtracts the best slot's loss, which is not the paper's loss once lists are unsorted. With the paper's formula the failure rate is 5.3% in my sample, against 3.7% with theirs (4.3% in P1). The control works either way.
- P2 and P6 use 64 thresholds, so the best values appear as .2422 and .4922 instead of 1/4 and 1/2. The proof sizes do not change with exact thresholds.
- Section 4 ("What it changes") recommends changes to gate 2 of "Names and steps". That gate has since been withdrawn in the corrected reassessment (`55a1734`), so the roadmap paragraph is out of date. The arm "policy with its proof" would in any case need the controls of F1.

## 3. The proofs, in my own words

**(a) Pair formula.** The note's loss is the paper's c_a(j,t); only the weights are general. Going from slot j − 1 to j changes the loss by λ_j[(a_j − t)⁺ − (t − a_j)⁺] = λ_j(a_j − t). In a sorted list these signs go from ≤ 0 to ≥ 0, so for each D the slots with loss ≤ D are consecutive. This allows ties and zero weights. Fix a class H of lists with the same transcript, fix t, and let D be the supremum over pairs in H of the best common loss. The slot set is finite, so each pair has a common slot with loss ≤ D. The largest left end L of all the slot intervals is attained, because the ends are integers in 0..n, and it does not exceed any right end, because the two lists concerned share a slot. So slot L serves all of H at D, however many lists H has. The converse is trivial. The decoder chooses after seeing t, so the supremum over t stands outside the minimum on both sides, and only suprema are exchanged. For a subset X of lists, replace I(a) by I(a) ∩ X; the partition by transcripts (the paper's Remark on information sets) is all that is used. **Correct.**

**(b) Randomised insertion.** Put x_j = λ_1 + … + λ_j and join the points (x_j, c_a(j,t)) by straight lines. The slopes a_j − t do not decrease, so the function f_a is convex. Strict increase is not needed, and neither are strictly positive weights: if λ_j = 0, two slots coincide with equal loss. Negative weights would break it. By Jensen a random slot costs each list at least f_a at the mean position, and mixing the two neighbouring slots gives exactly that value for all lists at once. So the randomised value is the minimum over x in a compact interval of the supremum of the f_a. Sublevel sets are compact intervals, pairs suffice, and compactness covers infinite families. The random choice is made after t is known and the adversary does not see the coin, so the order sup over t, min over mixtures, sup over lists is the right one. 600 sets with ties and zero weights: largest difference 2e-15. The example (0,1,1), (1,0,1), (1,1,0) is right: 2/3 against 1/2. **Correct** for deterministic question policies.

**(c) 2δ.** L_t(T) ≤ L_s(T) + δ = V_s + δ ≤ V_t + 2δ. Tight inside F010: two prices, one read, lists (0,½), (½,½), (0,1), weights (1,1) changed to (1+ε, 1−ε). On the source both reads cost 1/4. On the target they cost (1−ε)/4 and (1+ε)/4, δ = ε/4, and the wrong tie loses ε/2 = 2δ. **Correct.**

**(d) Inversion.** The proof is right. If T leaves nothing on the target, its excess is 0. If T′ leaves nothing, then L_s(T) ≤ L_s(T′) = 0, so s has source weight 0 and is compared with the added empty conflict; this is why that conflict is needed. Rows absent from one problem have weight 0 there and are routed the same way. W_t(s) − W_t(s′) ≤ W_s(s) − W_s(s′) + 2δ ≤ 2δ. My runs: never violated; median ratio to 2δ .45 for unrelated weights, .23 at changes up to 20%. **Correct.**

**(e) Carried proof.** For any finite family of policies with value V > 0, the set {conflicts of weight ≥ V} is hit by every policy, and any set hit by every policy contains a conflict of weight ≤ V, namely one left by a best policy. So the duality is a one-line fact here and covers two-read policies with a fixed budget. On the target every policy still leaves a member of B, so V_t ≥ min over B of W_t. This half needs no pair formula: a pair is a valid lower bound in any problem. Never worse than inversion: T's target-heaviest survivor has source weight ≤ V_s, and every member of B has source weight ≥ V_s. **Correct.**

**(f) Groups.** If no action keeps all worlds within D, choose for each action one world that exceeds D. That is at most |A| worlds with no common action. With infinitely many worlds this gives the value as a supremum over groups. World i excluding only action i shows that |A| is reached. The bound also holds for randomised decisions (Helly in dimension |A| − 1). It does not hold for average loss. **Correct.**

## 4. Numbers checked with my own code

|number in the text|mine|
|---|---|
|depths 2 and 3, equal masks, 3 of 6 per bit; third bit 0 and 1 among negatives|same|
|pair formula on random sets|20,000 sets with the paper's literal loss: difference 0|
|97% (5,882 of 6,078); 60 without conflict|same, exactly|
|213, 189, 90, 8|213 and 189 reproduced as computed; wrong as described (F2)|
|smallest proofs, equal weights: 3, 3, 3, 4, 4|same, solved to optimality|
|at most 7 over 500 sources|at most 6 over 800|
|.225 / .306 / .657|.251 / .349 / .659 with a similar choice of best policy, 400 transfers|
|.235 / .350 / .723|.218 / .355 / .735|
|truly best on 6%, confirmed in 19%|8% and 10%; confirmed in 12 of 32 and 2 of 39|
|P4 table|see F7; same pattern, parameter match better (.090 against .125)|
|69% in the toy|74.8% with my seeds (theirs range from 43 to 88 by seed)|

## 5. The reading
- *"It needs no pairs, it is leaf losses."* True for the transfer bound at a fixed budget, but one-sided (F5). It leaves out what pairs do give: one table for all budgets (143 conflicts against 321 ends in the example), and lower bounds that can be checked with two worlds each. "It holds the same information as the losses at the ends of the policy" is not right: the table determines those losses, but dominated rows cannot be recovered from them.
- *"Nearly empty."* Fair for unrelated weights, unfair as a general verdict on the note, which presents the bound for small δ and in common units (F8).
- *Novelty.* The header says that no novelty is claimed, and that is right. The body still presents A and B as improvements of the author's own without saying how much of them is in the note (F9).
- *Forecasts.* Reported fairly except for F13.

## 6. What is missing
1. The foreign-proof control and a test on *related* problems (F1). This decides whether the one idea to keep is worth keeping.
2. The rival that reads off the weights and solves (F7), and any count of cost. In this toy, solving looks at each list in six two-read transcripts and evaluating the old policy in one, so the most that can be saved is about a factor of six. No saving was measured.
3. The correspondence between problems. Everything is given the identity alignment on a shared grid.
4. Budgets other than two, noisy answers and average loss.
5. A statement of what would refute the "stronger formulation" in section 4: how useful a gap, at what cost, against which rival.

## 7. What I could not check
- Literature: no network. I cannot confirm the statements about Skowron and Rauszer, the diameter of information, or Edmonds and Fulkerson. From memory the bottleneck duality is attributed correctly.
- Whether the note was really unopened before the reassessment was committed. The commit order is consistent with it: attack at 22:16, supplied files archived at 22:19 (+0200).
- **My P4 run was not blind to its conclusion.** While orienting, before I wrote any code, I saw the commit message of `6bb482b`, which says that the P4 window "holds on 24 fresh libraries". I opened P7's code and numbers only after my own run. So my replication is independent in code and seeds only. P7 agrees with my numbers on the window. I did not review it or the author's other later checks.
- The reassessment was corrected in the repository while I worked (`55a1734`). I first read it at `e82bc5a` and compared the passages I cite with the corrected version. Its condition C and its C5b figures (69%, 23%) still stand there; its "0.0%" for splicing written-out states was withdrawn, and I do not use it.
- I did not open `results/X16/net` or `results/X16/gate2`.
- My scripts are in `/private/tmp/claude-501/s/973041216138/scratchpad/rev.ARB8`, a temporary folder that can be wiped. My own results have not been independently reviewed.

## 8. Sentences to withdraw or qualify
**Withdraw**
1. "189 of them cannot be dropped, while two reads have only 90 possible outcomes."
2. "With m^k combinations that end in E different wrong answers, and S equally likely answers, a wrong combination passes with probability about 1 − (1 − 1/S)^E."
3. "The exact conditions" and "exactly when" in the table of section 3, with "Otherwise two different truths fit the same evidence (Proposition 5)."
4. The word "nontrivial" in "an exact and nontrivial sufficient condition in a finite world."
5. "Here, yes, in an exact sense: the heaviest conflict still unresolved *is* the loss that can still be guaranteed, at every moment and before any answer exists."

**Qualify or update**
1. "What works is *knowing how badly*": not shown to depend on the carried proof (F1).
2. "Randomising the *questions* remains open": settled negatively for the pair formula (F6).
3. "In 97% of the note's own checks that have any conflict it could not have failed", and "almost always too weak to say anything": true of the 2δ line in this grid, mostly through units; not true of small changes (F8).
4. "Ranked alike, even if every answer and every loss differs": ties included, and final decisions only (F5).
5. "So there is a real but narrow window": only against methods that do not use the known form of the loss (F7).
6. F015 "already showed that distinctions without the actual answers are not enough": not enough for the full partitions and physical answers, but enough for optimal values and first questions (F12).
