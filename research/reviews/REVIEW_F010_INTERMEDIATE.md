# F010 · Independent review of the intermediate information budgets

**Overall verdict: established with caveats.** The Theorem in [F010_INTERMEDIATE](../foundations/H1/F010_INTERMEDIATE.md) (both bounds, the agreement region, the table and the 7/6 factor) is proved as stated in the deterministic model of [REVIEW_F010_BLOCK](REVIEW_F010_BLOCK.md). I found no failing inequality and no violating message level. The caveats (C1–C5 below) concern wording around the theorem. One interpretive sentence is false as written (C1) and two are asserted without proof (C2, C3; both are true, and short proofs are given here). Propagate the theorem after fixing C1–C4.

Reviewed at `a81fe9a`, by a reviewer who did not produce the work. Labels: *proved* = re-derived by hand here; *exact* = rational arithmetic; *float* = floating point.

## Premises as used

|Point|Verdict|Evidence|
|---|---|---|
|Normal form and (B), used for the upper bound|PASS|Each slot is a feasible exact veto-first tree, so the decoder may pick it after seeing (s,t). For n≥1 the informed optimum is also a slot, so s cancels. *Exact*: slot cost minus the optimum from my own tree dynamic program equals (B) in 540/540 cases, n=1,2,3.|
|Block lower bound, k singletons + tail|PASS, *proved*|k+1 nonempty consecutive blocks exist exactly when n≥k+1, so every 0≤k<n is covered (k=0: tail only; n=k+1: the tail is a singleton). The blocks contribute 2/λᵢ for i≤k and 1/λ_p+1/W. The sum is S. I re-read the collision argument: S^k into R^k, and the saturated block puts all its prices low on one input and high on the other. A slot before the block loses W(t−A), any other slot at least L(B−t). Nothing uses k=0 or a singleton tail.|
|S = 3M−8+1/W|PASS|Σ_{i≤k}2^(i+2) = 2M−8. At n=k+1, 1/W=M gives 4M−8 = 8(2ⁿ−1). *Exact* for all n≤60.|

## Proof of the upper bound, line by line

|Step|Verdict|Reason|
|---|---|---|
|Message and kernel|PASS|Σwᵢ = D\*S = 1. The k forms are independent and vanish on u. (2,1) gives 2a₁+a₂; (3,1) gives w=(8,40/3)D\*, so 5a₁+3a₂.|
|Closed chamber|PASS|Every fibre of the open chamber lies in a closed one, and the decoder argument works on the closed one.|
|1, ordered intervals|PASS|The fibre meets a convex compact set in a segment. At one end odd coordinates are high and even ones low, at the other end the reverse. Sortedness at the two ends gives highᵢ≤lowᵢ₊₁ for every i. c=0 gives points. p=1 gives one interval, A≥1, and the sum over i<p is empty. Total length ≤1 gives c≤1, and A≥1+cD\*(2M−8).|
|2, t<A|PASS|All prices with index ≥p are ≥a_p≥A>t, and slots here are ≤p−1, so the ignored tail costs zero. If t∈Iᵢ, the other heads are on known sides; the better of slots i−1 and i costs ≤λᵢcwᵢ/2 = cD\*. If t is a shared endpoint of Iᵢ and Iᵢ₊₁, slot i costs 0.|
|3, A≤t≤A+D/W|PASS|For i<p, aᵢ≤high_{p−1}≤A≤t. The rest costs ≤W(t−A)≤D. Vacuous first part at p=1.|
|4, slot p|PASS|a_p>t: cost ≤λ_p(B−A−D/W) ≤ D\*+λ_p(D\*−D)/W ≤ D. a_p≤t: ≤W′(t−A)≤D. At n=p, W′=0 covers all remaining t, with D=D\*.|
|5, two losses cannot coexist|PASS|A left loss needs some aᵢ>t with i≤j. All later prices are then >t, so there is no right loss. The maximum (not the sum) is correct, and it bounds the whole fibre, not just its ends.|
|5, coverage|PASS|T_j decreases, so t_j is nondecreasing and t_n=∞. On (t_j,t_{j+1}] slot j+1 has right cost ≤D by definition of t_{j+1}; its left cost decreases in t and is ≤D at t_j by (G_j). If t_j>2, slots up to j already cover [t_p,2]; no later (G) is needed.|
|(G_p), first bracket positive|PASS|The slope in c is (D\*/M)(M+1/W) − D\*(2M−8)/(2M) = D\*(8+2/W)/(2M)>0, so the bracket stays positive up to c=1. There 1=D\*S turns the expression into (3/2M)(D\*(M+1/W)−D/W′) ≤ D\*[3/2+(3/2M)(1/W−1/W′)]. Using c=1 is safe even if that value is not feasible.|
|(G_p), size of the gap|PASS|Exactly 1/W′−1/W = M/(2(1−r)(1−2r)), r=2^(−q), which exceeds M/2. The factor is <3/4. At q=2 the gap is 4M/3, at q=3 it is 16M/21.|
|(G_p), first bracket zero|PASS|The remainder is largest at c=0 because 2M−8≥0 (equality at k=0). It is ≤D iff D≥1/(2M+1/W′). c=0 falls in this case.|
|(G_j), q=2|PASS|Only j=p exists, so this part is empty.|
|(G_j), B<t_j|PASS|For j≥p+1, T_j<1/(2M) and 1/W≤4M/7 (q≥3), so B−t_j<D\*(11M/7−2M)<0.|
|(G_j), j=p+1, q=3|PASS|4M/3+4M = 16M/3 ≥ 2M+4M/3 = 10M/3.|
|(G_j), j=p+1, q≥4|PASS|4M/3+1/T_j > 10M/3 > 2M+8M/7 = 22M/7. This is the tightest case; it still has room.|
|(G_j), j≥p+2|PASS|1/Q>M and 1/T_j>4M; 5M exceeds 2M+1/W′.|

(G_p) and (G_j) also hold *exactly* at c=0,1/8,…,1 and the smallest A, for all 0≤k<n≤30 wherever t_j≤2.

## Packet attack points

|#|Verdict|Evidence|
|---|---|---|
|1 fibre, degenerate, p=1|PASS|Step 1; p=1 and collapsed heads also run numerically.|
|2 ignored tail for t<A|PASS|Step 2.|
|3 coexistence, coverage, t_j>2|PASS|Step 5. t_j is monotone, so the non-monotone worry does not arise.|
|4 inequalities, q=2,3, D versus D\*|PASS|Table above.|
|5 region and 7/6|PASS|See next section.|
|6 lower bound|PASS|Premises table.|
|7 wording|PARTIAL|C1–C5.|

## Region, factor, table

* **Region: PASS, *proved*.** With the exact gap, the condition M−8≤1/W′−1/W always holds for q=2, holds for q=3 iff M≤33.6, and for q≥4 iff k≤2. With n=k+1 the settled set is exactly {k≤2} ∪ {n≤k+2} ∪ {(6,3)}; *exact* agreement for all n≤60. (6,3): 24 ≤ 24.38. (7,3): 24 > 19.5. (7,4): 56 > 48.8. So (7,3) and (7,4) are the first unsettled pairs.
* **7/6: PASS, *proved*.** 4+3/(1−r)<7/(1−2r) is an equality at r=0 and strict for r>0. The constant cannot be lowered for this pair of bounds: the ratio tends to 7/6 as k and n−k grow (1.1666666655 at most for n≤60).
* **Table: PASS.** Formulas exact for n≤60; limits 1/6, 1/20, 1/48. The rows need n>k. V(3,1)=3/64, and the earlier upper bound (2^−1−2^−3)/4=3/32 is quoted correctly.

## Replay

All three scripts exited 0 with output to scratch, single-threaded (9.5 s, 19.1 s, 3.8 s). All three JSON files are **byte-identical** to the archived ones. F010e: 36 pairs, 0 violations, 36/36 exact values equal to the claim, 36/36 tightened controls fail. That last control shows the bound is reached; it does not show that a bad message would be caught. F010c and F010d contain bad-message controls.

## Independent computation

Own code, no import from the repo. For each head level: both segment ends, every chain vertex of the free tail, min over slots of max over vertices, all kinks and pairwise crossings in t (so no t grid). 603 starting heads per pair (full and shrunken chords, heads near 1 and near 2, zero gaps, random), then six hill climbs. Search is *float*; the last two columns are *exact*. A search cannot prove an upper bound; the proof above does.

|(n,k)|1/S|claimed bound|largest regret found|exact, full chord|exact, all heads at 1|
|---|---|---|---|---|---|
|(3,1)|3/64|3/64|0.046875000000|3/64|1/32|
|(5,2)|7/344|7/344|0.020348837209|7/344|3/160|
|(6,3)|7/744|7/744|0.009408602151|7/744|3/320|
|(7,3)|15/1576|7/704|0.009943181818|15/1576|**7/704**|

No excess above rounding here or at (1,0), (2,1), (3,0), (4,1), (7,4), (8,3). Positive control: constant message at n=2 gives exactly 3/20.

**Negative control, fails as it should.** Wrong weights exceed the claim on all four pairs:

|(n,k)|reversed weights|2/λᵢ for all i≤p, no tail correction|equal weights|
|---|---|---|---|
|(3,1)|0.07813|0.05000|0.06250|
|(5,2)|0.06395|0.02273|0.04167|
|(6,3)|0.05914|0.01061|0.03125|
|(7,3)|0.05838|0.01087|0.03125|

**Forecast ledger.** Q1, Q2, R1 and Z1 match the archived files. R2 is a hit through the theorem, because the head-tail message is linear and attains 7/144 exactly. Its explanation of the low archived value is right: for those (4,1) weights I find at least 0.048631 on 4001 levels without a t grid, above 7/144=0.048611. That is a lower estimate for those weights, not a bound on them. Each registration was committed before its result was committed; git cannot show when a computation was first run. That the (3,1) search preceded the formula cannot be checked from the files.

## Caveats and suggested wording

* **C1. False as written.** "makes each remaining uncertainty fall in its own separate interval, so one later question can hit at most one of them." This holds for the p head prices only. When n≥k+2 the ignored prices range over [a_p,2], overlapping I_p and each other; at (3,1) a challenge inside I₂ leaves both a₂ and a₃ undecided. Suggest: "makes the uncertainty in each of the first k+1 prices fall in its own interval. A later question can hit at most one of these; the ignored later prices still overlap and are handled by steps 3–5."
* **C2. Unproved, but true.** "The best summary is not a subset of the prices." The note gives no proof, and "the best" wrongly suggests uniqueness (Q2 says otherwise). *Reviewer proof for k≥1:* a message depending on only k prices misses some index m≤k+1. Put earlier prices near 1, later ones near 2, a_m near 1 or 2, and t=3/2. The loss is at least λ_m/2≥1/(2M), up to arbitrarily small slack. This exceeds both 1/S (S−2M=M−8+1/W>0) and 1/(2M+1/W′). Suggest: "For k≥1 no message that depends on only k of the prices is optimal", with this argument, or restrict the sentence to the message used.
* **C3. Unproved, but true.** "so *this* message is suboptimal or the lower bound is loose" needs a lower bound on this message's own regret, and the note proves only an upper one. *Reviewer proof:* as all heads tend to 1 their segment collapses. The n−p later prices are then the reviewed zero-information problem with first weight 1/(2M) and total W′, whose value is 1/(2M+1/W′). With the block bound, the message's worst regret is therefore **exactly** the claimed maximum. Add this line. Replace "Which one is open" by "At least one holds; which is open", since both may.
* **C4. Title.** "Exact value for most intermediate information budgets" is true in the tested range (27 of 36 pairs with k≥1, n≤9) but not in general: 231 of 1,770 for n≤60, and the fraction tends to 0. Suggest: "Exact value for k≤2, n≤k+2 and (6,3); within 7/6 otherwise".
* **C5. Minor.** "In the settled region nothing about the tail is worth sending": the message does use a_p, the tail block's first price. Say "nothing about prices after the (k+1)-th is needed to reach the minimax value". Also, R1's U was not loose at (3,1), where it equals 3/64; it was loose on the other three pairs. Step (G_p) could state the exact gap M/(2(1−r)(1−2r)), from which the region follows at once.

Scope limits in the note (deterministic, sorted, known labels, fair bits, storage only, novelty unassessed) are adequate. I did not check the two cited arXiv items. Outside the settled region V(n,k) remains open between the two bounds.
