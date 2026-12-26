# Fresh check of the eight-page F010 preprint (26 December 2026)
*A fresh Claude agent without context of this project; it read only the preprint, computed everything from the definition with its own code ([programs](../../../../results/F010_preprint_check/)), offline. Text below unchanged. An AI review, no human one.*

## Verdict
I found no mathematical error. Lemma 2.1, Theorem 1.1 (values, attainment, exact set of first queries for both slot rules), Section 3.3, Proposition 4.1, Theorem 5.1 and both examples all follow from the proofs given, and my computations from the definition agree in every case tried. The findings are about statement and completeness: the order of quantifiers in Lemma 2.1 and the definitions of A and A* should be written out, the 4/13 claim needs one sentence for K=1, the paper should say that two rounds are also necessary for K>=2, and the mentioned computational checks are not described anywhere. The two-price example can be sharpened: the value is about 0.025357, near 1/40. Not covered by this review: novelty, the content and bibliographic data of the three cited papers, and human peer review.

## Findings
### 1. unclear: Section 2, Lemma 2.1: "the least guaranteed loss given the transcript, maximized over thresholds and consistent lists, is"
**Problem.** The order of the quantifiers is not stated. Read literally, the sentence allows sup over t outside or inside the choice of slot, and for the randomized rule it does not say that the distribution is chosen after t is seen. The proof uses sup over t, then min over slots or slot distributions, then max over consistent lists. The result depends on that order. The phrases "open value intervals of distinct runs" and "nearest boundary" are also used without definition.

**Shown by.** Reading the proof: it fixes theta first, then picks j (or the mixture), then takes the worst list. My exact test of 700 random transcripts used this order and matched formula (3) every time.

**Repair.** Replace the first sentence of the lemma by: "Let \(\mathcal C\) be the set of sorted lists agreeing with the transcript, and let \(\sigma\) range over slots when \(V=U\) and over probability distributions on slots when \(V=U^*\). Then \[\sup_{t\in[0,1]}\ \min_{\sigma}\ \max_{x\in\mathcal C}\ \mathbb E_{j\sim\sigma}\,c_x(j,t)=\max_{\text{runs }\{i+1,\ldots,i+m\}}2^{-i}(a_{i+m+1}-a_i)V(m).\]" After the definition of a run add: "The value interval of the run \(\{i+1,\ldots,i+m\}\) is \((a_i,a_{i+m+1})\), and its boundary slots are \(i\) and \(i+m\)."

### 2. unclear: Section 1.2: "A(n,K)=\inf_{\text{strategies}} \sup_{a,t} c_a(j,t)" and "Write A^*(n,K) for the corresponding value with deterministic queries and a randomized slot"
**Problem.** In the display j is a free letter, although it stands for the slot produced by the strategy from the transcript and t. For A^* the text never says directly that the slot distribution may depend on the transcript and on t. The reader has to infer who knows what.

**Shown by.** Reading the definitions. The proof of Lemma 2.1 (randomized part) mixes two slots with weights that depend on theta, so it needs this permission.

**Repair.** Write \[A(n,K)=\inf_{\pi}\ \sup_{a,t}\ c_a\bigl(j_\pi(a,t),t\bigr),\] "where \(j_\pi(a,t)\) is the slot chosen by strategy \(\pi\) from its transcript on \(a\) and from \(t\)." Then: "For \(A^*(n,K)\) the queries are still deterministic, but after seeing the transcript and \(t\) the reader may draw the slot from a distribution depending on both. The loss is replaced by its expectation, and \((a,t)\) is fixed before the draw."

### 3. gap: Abstract: "the fractional saving over the best fixed query set has sharp supremum 4/13"; after Proposition 4.1: "Thus 4/13 is the supremum of the fractional saving from adaptation."
**Problem.** Proposition 4.1 proves the bound on A/N only for 2<=K<n. The abstract states it without that restriction, and the case K=1 is never mentioned. The claim is still true. "Sharp supremum" is also loose: the value is approached but never attained.

**Shown by.** For K=1, s_1=0, so (2) gives A(n,1)=2^{-1}U(n-1)=N(n,1) and the saving is zero (checked exactly for n<=39). For 2<=K<n, n<60, A/N>9/13 always, with smallest value 0.69230769264 at (59,30) against 9/13=0.69230769231.

**Repair.** After Proposition 4.1 write: "For \(K=1\) we have \(s_1=0\), so \(A(n,1)=N(n,1)\) and adaptation saves nothing. Hence over all \(1\le K<n\) the fractional saving \(1-A/N\) has supremum \(4/13\), which is not attained." In the abstract replace "has sharp supremum \(4/13\)" by "has supremum \(4/13\), which is not attained".

### 4. gap: Abstract and title of Section 3: "Two rounds of queries suffice."
**Problem.** The paper never says whether two rounds are also needed. A reader will ask at once, and the answer follows from what is already there. The comparison with fixed query sets is stated only for the deterministic slot, so the randomized-slot case is left open for no reason.

**Shown by.** The fixed-set argument in Proposition 4.1 uses only V(m)<2V(1), which the paper proves for both slot rules. So the best fixed set has regret 2^{-K}V(n-K) under either rule. This is strictly larger than H(n,K) exactly when s_K>0, that is, K>=2. For the randomized slot the same ratio is 1/(1+u*v) with u*=U*(m)/U*(1)<2 and v<1/3, so its infimum is 3/5. My computed minimum for n<60 is 0.6000000007.

**Repair.** Add after Proposition 4.1: "The same proof with \(V=U^*\) shows that the best fixed query set with a randomized slot has regret \(2^{-K}U^*(n-K)\). Since \(s_K>0\) for \(K\ge2\), a single round is not optimal for either slot rule when \(2\le K<n\), so two rounds are then necessary as well as sufficient. For \(K=1\) one round suffices. With a randomized slot the fractional saving has supremum \(2/5\), since \(U^*(m)/U^*(1)<2\)."

### 5. gap: Use of artificial intelligence: "exact arithmetic checks" and "The computational checks cover selected cases."
**Problem.** No computation is described anywhere in the paper. The reader cannot tell which cases were checked, how, or where the code is, so the sentence cannot be used or tested.

**Shown by.** Searching the source: these two phrases are the only mentions of computation.

**Repair.** Either delete both phrases, or state the facts, for example: "Exact arithmetic checks of (2) from the definition of the game were made for \((n,K)=\ldots\); the code is included as an ancillary file." Fill in only cases that were really run.

### 6. gap: Section 3.1: "This geometric sum is \(s_K\), including the empty sum for \(K=1\)."
**Problem.** The identity between the alternating sum and floor(2^K/3) is asserted without the one-line reason. It is the only link between D and formula (2).

**Shown by.** True: checked exactly for 0<=K<60. Even K gives (2^K-1)/3 and odd K gives (2^K-2)/3, both equal to the floor.

**Repair.** Replace by: "It equals \((2^K-1)/3\) for even \(K\) and \((2^K-2)/3\) for odd \(K\), so in both cases it is \(s_K=\lfloor 2^K/3\rfloor\), including the empty sum for \(K=1\)."

### 7. gap: Section 3.3: "The values in Theorem 1.1 are unchanged if ties are forbidden."
**Problem.** Only the values are treated. Theorem 1.1 also describes the possible first queries, and the text does not say whether that part survives when ties are forbidden. It does, by the same argument.

**Shown by.** For a first query q outside P, every query set containing q has value (3) at least 1/M'>D at the list built with that block's weight set to zero. The minimum of (3) over these finitely many sets is continuous, so strictly increasing lists near it force regret arbitrarily close to 1/M'. My strict-list computation agrees with convergence of the values: at (3,2) the grid value is 1/40-1/(16N) for N=20,40,80 (0.021875, 0.0234375, 0.02421875).

**Repair.** Append: "The same argument, applied to the list for \(M'\) and to the query sets containing the given first index, shows that the set \(P\) of possible first queries is unchanged as well."

### 8. gap: Section 1.3, Related work, and Section 1, equation (1)
**Problem.** Two things a reader in the field will miss. First, the choice of weights 2^{-(i+1)} is given with no motivation. Second, the related-work paragraph does not place the result against the classical question in information-based complexity of when adaption helps on convex classes, or against work on monotone functions with a fixed budget. It says how the three cited papers differ, but not whether the reported saving is expected or surprising.

**Shown by.** Reading. From memory only, not checked: classical results of Bakhvalov and Smolyak type on adaption for linear functionals over convex symmetric classes, and work by Kiefer and by Novak on integrating monotone functions, look relevant. I could not look these up offline.

**Repair.** Add one sentence on why halving weights are studied (for example a source application, or that they are the simplest geometric case). After checking the sources, add one sentence comparing the saving here with the known results on adaption over convex classes. Do not add my remembered references without verifying them.

### 9. wording: Section 1.3: "Halldórsson and de Lima [2] study the cost of queries that resolve uncertain values sufficiently to order the items."
**Problem.** The cited title says "Query-competitive", which points to comparing the query cost with the least cost that would have sufficed, not to the cost by itself. The present sentence hides the main difference from a fixed-budget minimax problem.

**Shown by.** The title in the bibliography. The content of the paper was not checked, because I worked offline.

**Repair.** After checking the paper: "Halldórsson and de Lima [2] study query-competitive algorithms, which compare the cost of the queries made with the least cost that would have sufficed to order the items."

### 10. wording: Section 1: "Moving the threshold past entry \(i\) changes the loss by \(\lambda_i(a_i-t)\). Thus the decision is where to stop in a sequence of weighted comparisons."
**Problem.** The direction of the move is not given, and the sign depends on it. The second sentence is vague and is not used later.

**Shown by.** c_a(i,t)-c_a(i-1,t)=lambda_i[(a_i-t)_+-(t-a_i)_+]=lambda_i(a_i-t). The opposite move has the opposite sign.

**Repair.** "Moving from slot \(i-1\) to slot \(i\) changes the loss by \(\lambda_i(a_i-t)\), so a slot is optimal when it separates the entries below \(t\) from those above it."

### 11. wording: Section 5: "with all choices measurable in the seed for each fixed input"
**Problem.** "Input" is not defined here. The proof fixes a pair (a,t), and the event "this block is missed" is an event for a fixed list a. The condition is enough for the proof, but it should name what is fixed. "For some uniform eta>0" also hides that eta is explicit.

**Shown by.** In the lower bound, only the measurability of the queries on x and of the slots on the two completions at the fixed t is used. In the upper bound eta=D-r-delta/(2D), and I verified the inequalities exactly with this eta.

**Repair.** "where, for each fixed pair \((a,t)\), the queries and the slot are measurable functions of the seed". And: "at most \(r+\delta/(2D)=D-\eta\), where \(\eta=D-r-\delta/(2D)>0\) does not depend on \((a,t)\)."

### 12. wording: Sections 2, 3 and 5: the letters J, R, r
**Problem.** J is a random slot in Section 2 and an index set from Section 3 on. R_j is a suffix weight in Section 2, while R is a reader in Section 5. The letter r is a summation index in Section 2 and the residual cost in (6). Section 5 uses the randomized slot of Section 2 and the set J together.

**Shown by.** Reading the source, lines 194-227, 249, 276 and 480-488.

**Repair.** In Section 2 write \(\xi\) for the random slot (\(X=\mathbb E L_{\xi}\)) and sum over \(k\) instead of \(r\). In Section 5 write \(\mathcal R\) and \(\mathcal S\) for the two readers.

### 13. wording: Example 5.2: "\(\frac1{40}\le A^\circ(2,1)\le\frac1{36}\)"
**Problem.** Not an error: both bounds are correct. But neither is attained, and this smallest case can be solved exactly. The exact value would answer the obvious question and give the discussion of A°/A* a first data point.

**Shown by.** The linear program from the definition gives grid values (lower bounds for A°) of 0.02500000 (N=2, t=1/2), 0.02521008 (N=10), 0.02533553 (N=20) and 0.02535649 (N=16 and 32). My hand solution: let pi be the probability of reading a_1, alpha=pi/8, beta=(1-pi)/4. For fixed t the least worst loss is the maximum of t(1-t)alpha, t(1-t)beta and t(1-t)[(1-t)alpha+t beta]/(1-t+t^2). Minimizing over pi the maximum over t gives z=0.02535697811, about 1/39.44, at pi=32z=0.81142. The explicit reader stayed at or below z on 200,000 inputs. So the value is much nearer to 1/40 than to 1/36, and A°/A*=0.8114. The closed form is my own derivation supported by the linear program; it has not been checked by anyone else.

**Repair.** Optional addition, after an independent check: "In fact \(A^\circ(2,1)=z\approx0.025357\), the real root of \(63280z^3-4624z^2+116z-1\), attained by reading \(a_1\) with probability \(32z\approx0.811\)." Otherwise add: "Neither bound is sharp." only together with a proof.

## Checked and found right
- Method and limits: I read all of F010.tex and all 8 pages of F010.pdf; the PDF text matches the source and the layout is clean. All code was my own, in /private/tmp/claude-501/s/723110316957/scratchpad/f010_inspect/ (game.c, strict.c, lemma.py, readers.py, ex52.py, ao.py, formula.py). I ran one process at a time, the longest about 24 s. I did not open the file AXIOM-review.md that lies beside the preprint, so that this review stays independent.
- Lemma 2.1, proof: correct. With q entries strictly below theta, entries equal to theta cost nothing on either side, so ties do no harm. Slots j>=q are charged only on the left (at most L_j(1-theta)) and slots j<=q only on the right (at most R_j theta). Hence the two constant completions are the worst case for a fixed slot and for the adjacent mixture. The crossing point lies in the stated interval, and the maximum is at j=0 because R_j<1/4 for j>=1.
- Lemma 2.1, computed from the definition: 700 random transcripts with n<=6, including tied observed values, zero-width runs, values 0 and 1, and hidden prices equal to t. Exact fractions for the deterministic slot: 0 mismatches. For the random slot I solved a small linear program (slot distribution against all listed completions) on 90 transcripts: 0 mismatches, largest difference 2e-17.
- Game values from the definition by backward induction over all transcripts on a price grid, not using the run formula (random slot: linear program at every transcript and threshold). A(2,1)=1/16, A*(2,1)=1/32; A(3,1)=3/40, A*=3/64; A(3,2)=1/40, A*=1/80; A(4,2)=3/104 (grid 13), A*=3/176 (grid 11); A(4,3)=1/80, A*=1/160; A(5,3)=3/208 (grid 26), A*=3/352 (grid 22); A(5,4)=1/168, A*=1/336 (grid 21). All equal formula (2). A grid restricts the adversary, so these runs prove the lower bounds up to floating-point rounding. The upper bounds rest on the proof, on the lemma test and on the reader simulation below.
- First queries from the definition. (4,2): only 2 reaches the optimum for both rules (others at least 0.0375 against 0.02885, and 0.0234 against 0.01705). (4,3): 1 and 3 give 1/80, 2 gives 1/72, 4 gives 1/40. (5,3): 1 and 3 give 3/208, 2 gives at least 3/184, 4 and 5 at least 0.024. (5,4): 2 and 4 give 1/168, 1 gives 1/160, 3 gives 1/144, 5 gives 1/80. The random slot has the same pattern: (5,3) query 2 gives 3/304 against 3/352, (5,4) query 1 gives 1/320 against 1/336. So P is exact for both rules in these cases. Too coarse a grid can hide this: at (4,3) with grid 10, query 2 looks optimal, and grid 9 or 90 separates it.
- Section 3 upper bound: correct. The widths sum to 1 for even K and 1-a_1 for odd K; the mediant inequality and the count |P|+|J|-1=K hold; the only extra run starts at K+2. r<D holds with room, since r<=C/2 and D>3C/5 (also checked exactly for both rules, n<60). I simulated the paper's two-round reader exactly for all 1<=K<n<=6 and both rules, about 135,000 evaluations including perturbed hard lists: the loss never exceeded D. It reached D in every case except (6,1) with a deterministic slot, where my threshold list did not contain the critical fraction (largest 0.989 D).
- Section 3 lower bound: correct. The recursion, the uniqueness of J (all weights positive and strictly increasing), and the profile lemma with some weights zero all hold, including i=1, i=K and K=1. Setting the first-queried block to zero strictly lowers the maximum because J is the unique maximizer, and the new maximum stays positive. The predicted regrets 1/M' match the computed game values listed above, except queries in the tail, where the game value is larger than the bound, as it may be.
- Strictly increasing lists: the argument is correct (convex combinations with a strictly increasing list agree on the observed ranks; continuity at fixed slot distribution and threshold; finitely many query sets). Computed with strict lists only: (3,2) gives 0.021875, 0.0234375, 0.02421875 for grids 20, 40, 80, tending to 1/40; (4,3) gives 0.01015625 and 0.011328125 for grids 20 and 40, consistent with 1/80.
- Proposition 4.1: correct. N, the uniqueness of {1,...,K}, B=2^{-(K-2)}A(m+2,2) (exact for n<30), 1<=u<4/3, 1/4<=v<1/3 with v=1/4 only at K=2,3, the monotonicity (it needs v>=1/4, which holds) and both strict bounds all hold. Checked exactly for all 2<=K<n<60. At n=120, K=60: A/N=0.6923077 (9/13), A/B=0.9230769 (12/13), B/N=0.75, A*/A=0.65 (13/20).
- Table in Section 4: all 16 entries recomputed exactly and correct. A(n,n-1)=1/[8(2^{n-1}+s_{n-1})] holds for n<=39. Section 1.1 (1/32, crossing at 1/5, 1/40, widths 1/5, 2/5, 4/5) is correct. Example 3.1 is correct: D=3/440, permitted widths 3/55, 12/55, 40/55, residual 1/256.
- Theorem 5.1, lower bound: correct. Some block is missed with probability at least 1/(K+1); the seed, transcript and slot agree on both completions; the combined loss is at least w*Delta/2>=2D on that event. Grid linear programs for random adaptive queries (lower bounds for A°) agree: (3,1) at least 0.7328 A*, against the bound 1/2; (3,2) at least 0.4545 A*, against the bound 1/3. One coarse run at (3,2) gave 0. That is genuine: if t can only be 1/4 or 1/2, reading a_2 first settles everything.
- Theorem 5.1, strict improvement: correct. A valid delta exists because r<D. The estimate |a_K-z|<=delta/D follows from both signs of Delta_T-D b_T, the clipped list is sorted, its first K+1 entries are known to S, and the Lipschitz constant is below 1/2. The condition epsilon<2 delta is enough because delta<D. I ran R, S and the mixture exactly with explicit delta, eta, epsilon for all 1<=K<n<=6: every inequality held. The gain this proof gives is tiny (relative 5e-4 for K=1 down to 1e-6 at (6,5)), which is fine for a strict inequality.
- Example 5.2: both bounds are correct as argued. The value lies strictly between them, at about 0.025357 (about 1/39.44), so close to 1/40.
- Cited papers: from the titles alone, all three descriptions are plausible (adaption and randomization; adaptive approximation of monotone functions; query-competitive sorting under uncertainty). NOT verified, because I worked offline: that Krieg-Novak-Ullrich treat linear operators on convex sets, that Gaillard-Gerchinovitz-de Montbrun work in L^p, what Halldórsson-de Lima measure, and all volume, page, article, arXiv and DOI data. The statements about which AI system contributed what cannot be checked from the text. I also cannot judge novelty offline.
