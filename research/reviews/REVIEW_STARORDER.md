# Independent review of STARORDER

**Overall verdict — established as stated** for the three deterministic query regimes in [the note](../foundations/H1/STARORDER.md). The adaptive construction achieves the stated 6.7ε bound. I found no defect in the theorem or its rational implementation.

| [Review packet](../../results/STARORDER/REVIEW_PACKET.md) row | Verdict | Evidence |
|---|---|---|
| Math | PASS | Derivation and attacks below |
| Algorithm | PASS | [solve.py](../../experiments/STARORDER/solve.py) matches the noisy construction for integer or Fraction responses and Fraction ε |
| Main check | PASS | 13 lines, exit 0, byte-identical to check.log |
| Follow-up | PASS | 4 lines, exit 0, byte-identical to boundary-fixed.log |

## Proof and adversarial checks

- **PASS — observation map and scale.** The nonterminal leaves have only one neighbor. They copy the center's value, so current balance reduces to w_i(1−p) = w_j p. Conditioning the jump walk on its first step gives the same equation because every other leaf returns immediately to the center. With the center itself clamped, each remaining free leaf has the known center value. A vector oracle need give no more information than the scalar, since all unknown entries can receive the same admissible answer. Multiplying all weights by one constant is invisible. With exact answers a spanning tree determines every relative weight. On any terminated transcript with fewer than m−1 queries some leaf component can be rescaled independently without changing the transcript, changing a cross-component probability. This includes adaptive termination.
- **PASS — fixed versus adaptive.** A fixed panel missing a pair is chosen before the two heavy labels are assigned. R and R² can both report a win of 1 against weight 1, and all other measured pairs can agree under swapping the heavy labels. Their unobserved comparison changes by (R−1)/(R+1), which can exceed 2δ for any δ < 1/2. This adversary need not produce a missing pair after seeing an adaptive run. For adaptive queries assign arbitrary permutations of separated powers first. Under the binary extreme replies the next question is determined by the prefix. Every two permutations invert some pair, so the binary tree must have at least m! leaves even with early stopping. Its depth is at least ceil(log₂(m!)). R can satisfy both strict separation and admissibility because the weight range is unrestricted.
- **PASS — all-half transcript.** It is realized by equal weights. After any early stop omitting i,j, x=(1+2ε)/(1−2ε) and 1/x on those labels give deviations exactly ε against each ordinary label. Swapping them leaves the transcript unchanged and moves the missing probability by (x²−1)/(x²+1)=4ε/(1+4ε²). The strict upper cutoff on δ is necessary for this argument. Changing just one leaf between x and 1/x gives separation 2ε even when all pairs are asked. Thus δ < ε is impossible. These arguments also work for m=2.
- **PASS — adjacency and query budget.** In solve.py lines 14–37, a nonattachment at a midpoint certifies the strict sign since ε < 1/6. The open insertion gap has lower and upper sentinels. Each finite bound was compared to the new label and its oriented edge stored. At a completed search the bounds are consecutive. Later insertions can split a gap and cannot remove a representative. Hence the final neighbors used on lines 39–42 have stored edges. A break skips insertion and attaches to an existing representative. Each comparison leaves at most floor(i/2) candidates from i, so the worst depth is at most bit_length(i) = ceil(log₂(i+1)) for i ≥ 1. This is attained for separated labels arriving in decreasing order. For six labels the sum is 1+2+2+3+3=11. For 64 strictly increasing, sufficiently separated labels, the rightmost gap instead costs floor(log₂(i+1)), totaling 2+8+24+64+160+6=264. These explain two observed counts independently.
- **PASS — zero replies and coherence.** Clipping and orienting preserve absolute error. If a smaller-to-larger reply q < ε is raised to ε, the truth lies in (0,q+ε] ⊂ (0,2ε), so the new error is at most ε. For ε=1/100 and weight ratio 1:999, replies −1/200 and 0, or 201/200 and 1 in reverse, all yielded normalized smaller weight 1/99 in direct calls. Stored edge odds and multipliers are positive. One shared vector therefore generates all noisy adaptive answers. The all-pairs upper bound only needs entrywise accuracy. For instance, three equal weights permit a directed cycle of 0.51 replies at ε=0.01, inconsistent with a single weight vector. Choosing compatible weights instead guarantees 2ε by the triangle inequality. No coherent upper bound at ε is assumed.
- **PASS — arbitrary path length.** The attachment log-odds derivative is at most 90000/19691 < 5 on [97/300,203/300]. The two perturbations cost at most 2.5ε after the logistic derivative. This covers a shared representative too. The estimated prefactor is at most 4. Every oriented edge probability, true or estimated, is ≤ 43/125, hence odds ≤ 43/82 < 21/40 = ρ. For an edge with remaining factor s, differentiating sp/(1−p+sp) gives s/(1−p+sp)². If s ≥ 1 this is ≤ s. Otherwise 1−p+sp ≥ (1+s)/2 ≥ √s, giving ≤ 1 for positive s. For d=1 through 4, d max(1,4ρ^(d−1)) gives 4, 4.2, 3.3075, 4. For d=5 the simpler bound 4dρ^(d−1)/(1−43/125)² equals 24310125/6885376 < 3.55. The next-to-current ratio is ≤ 63/100 thereafter. The sum of edge errors costs at most 4.2ε, giving 6.7ε in total. The discarded cutoff 0.345 would give 69/131 > 0.525.

## Independent calculation and controls

For n=100, 1000, 1000000 take ε=1/n and the ordered input (1,n²,2,1/2,n²/2,2n²,1) with exact replies. This is the distance-one, base-two, extreme-edge fixture. Only the first two labels become representatives. The factors 2 and 1/2 attach at the inclusive thresholds. For the pair of weights 2 and n²/2, the true odds 4/n² become 4/(n−1) after flooring the representative probability. Thus the normalized probability gap is exactly

    4n/(n+3) − 4n/(n²+4).

This independently reproduces all three displayed maxima. Direct calls to fit on these inputs gave the following lines (n, representative indices, calls, normalized gap), with zero errors or warnings.

    100 [0, 1] 9 990100/257603
    1000 [0, 1] 9 999001000/250751003
    1000000 [0, 1] 9 999999000001000000/250000750001000003

The witnesses certify attainment in the fixtures. They do not prove global optimality of the constants. The five-label product test covers 4⁵ inputs per reply rule. The 56 missing-edge witnesses also follow from summing C(m,2) from 2 to 7, giving C(8,3). Each precision run has 3×9×4×3 = 324 cases.

**PASS — calibration and negative controls.** Before seeing the theorem I rejected a separate draft claiming 4ε for chaining adjacent ratios in sorted order. At ε=1/100 choose six weights (501/499)^i for i=0,…,5 and reply 489/1000 for every smaller-to-larger neighbor. With F(a)=a⁵/(a⁵+(1000−a)⁵), the endpoint truth is F(499) ≈ 0.49500016 and the reconstruction F(489) ≈ 0.44521200. The error exceeds 0.04. A second legal world (521/479)^i gives F(479) ≈ 0.39645759, more than 0.08 from the first truth. Near-unit factors allow new errors to accumulate. The actual theorem avoids this case by attaching similar weights. The broken twenty-edge control in check.py also exceeds 14ε.

**PASS — original failure explained.** The [failed log](../../results/STARORDER/boundary.log) records one TypeError and no completion. Replacing F(3) with 3 in memory and running the source with python3 -B -c reproduced exit 1, empty stdout, one expected error and no warnings at boundary line 19 and solve line 21. For the first two integer powers the quotient 3/4 becomes a float and adding a Fraction leaves a float. The exact final error line was

    TypeError: Expected rational probabilities.

## Replays

Prediction before replay was 95% for both logs matching, with any discrepancy a stop. Both matched byte for byte with Python 3.14.7, assertions active, empty stderr, zero errors and zero warnings. Captured in memory. No evidence logs changed.

`python3 -B experiments/STARORDER/check.py`

```text
fixed missing-pair witnesses 56
broken equal-chain gap 1951073227461003897471172571250500/10268952215831035780683780281725001 approx 0.189997
exact 1024 max calls 7 max gap 9901/505101
low 1024 max calls 8 max gap 857/36258
high 1024 max calls 7 max gap 59709/2032700
alternating 1024 max calls 8 max gap 60979/1596700
round 1024 max calls 7 max gap 4949/260052
six separated permutations 720 max calls 11
64 leaves, distinct weights 1 max calls 63 max gap (decimal display) 0.019992
64 leaves, distinct weights 2 max calls 94 max gap (decimal display) 0.019992
64 leaves, distinct weights 64 max calls 264 max gap (decimal display) 0.02363616
64 leaves, distinct weights 64 max calls 264 max gap (decimal display) 0.01
PASS
```

`python3 -B experiments/STARORDER/boundary.py`

```text
epsilon 1/100 cases 324 max gap/epsilon (decimal display) 3.843511139
epsilon 1/1000 cases 324 max gap/epsilon (decimal display) 3.984035908
epsilon 1/1000000 cases 324 max gap/epsilon (decimal display) 3.999984
PASS
```

## Claim boundary

**PASS — registration scope.** The [registration](../preregistrations/STARORDER.md) distinguishes the original 14ε check from the subsequent 7ε work. The first log concerns 14ε, the follow-up asserts 7ε, and 6.7ε comes from the proof. An exact reply in a noisy run still undergoes flooring. The exact-oracle tree and the entrywise all-pairs estimator are mathematical constructions outside fit. The review assumes the supplied labeled star, deterministic worst case, additive errors, unrestricted positive weight ratios, and exact arithmetic. It leaves the stated intermediate adaptive interval open. It assesses neither historical priority nor model discovery, randomized guarantees, sampling cost, bit complexity or a general-chain upper bound.

## Bounded-range follow-up

**PASS — [STARORDER_RANGE](../foundations/H1/STARORDER_RANGE.md), established as stated.** This result assumes m ≥ 3 and allows entrywise predictions. It was reviewed separately from the original registration.

- **PASS — thresholds and quantifiers.** For a disconnected graph the two component assignments admit identical 1/2 answers and force radius H on a crossing pair. This works on a stopped adaptive all-half path too. The full-panel constant C follows by clipping observations to the range or predicting 1/2, paired with the reciprocal one-label witnesses at 1/2 ± C. For any predetermined missing pair, swapping R and B there and assigning 1 elsewhere changes measured probabilities by at most 2ε. It changes the missing entry by 2M. This last lower bound requires a fixed panel. If H ≤ 2ε then B=1 and M=H. This includes R=1, with H=C=M=0.
- **PASS — sharp upper bound by an independent algebraic argument.** For H > 2ε put h=2ε. Every clipped observation interval extends inside [1−U,U] to an interval [a,a+h]. Its odds ratio is 1+h/[a(1−a−h)]. The denominator is concave in a and equal at the two extreme placements, giving maximum ratio R/B there. The interval centered at 1/2 gives a strictly smaller ratio, so R/B exceeds odds(1/2+ε)² and M > ε=C. Dividing two such odds intervals for a common neighbor gives endpoints v ≤ u with u/v ≤ (R/B)². Their probability spread (u−v)/[(1+u)(1+v)] is at most (√u−√v)/(√u+√v) by u+v ≥ 2√(uv). This is at most (R−B)/(R+B)=2M. Intersecting with the range preserves the truth and midpoint error ≤ M. Thus a reference star attains M, including equality at the threshold. No joint coherence follows from the midpoint rule.
- **PASS — strict obstruction at distance above two.** For H > 2ε, B>1. Disjoint measured neighborhoods permit raising only the heavy endpoint's neighbors in each world. The loss from U on such an edge is Rη/[(R+1)(R+1+η)] strictly between 0 and η. At B the gap is strictly less than 2ε. Decrease B slightly and the gap stays admissible while the missing separation strictly increases. On ordinary edges the maximum change is η/(2+η). Thus among proper panels exactly those of diameter at most two achieve M. At m−1 edges the graph must be a tree, and with diameter two it has one universal center, giving m labeled choices. The disconnected, full and proper constructions give all four fixed counts including empty intervals.
- **PASS — adaptive consequences.** With k representatives, (40/21)^(k−1) ≤ R by multiplying neighboring separations. Counting at most min(m−1,k) prior representatives at each step gives the claimed upper bound. When R=100, ε=1/100, direct evaluation gives B=4899/151, M=10201/39998, H=99/202. The seventh and eighth powers of 40/21 straddle 100, hence at most eight representatives and 99×4=396 requests for m=100. At 0.07 the fixed count is 4950 and the adaptive count is between 99 and 396. At M it is 99 in both models. At ε the all-half witness is allowed because (51/49)² < 100 and forces 4950 in both. The 188 calls below describe one instance.
- **PASS — code and scope.** bounded.py checks one missing pair per proper graph and one distant pair where applicable. It counts proper diameter-two graphs separately from complete ones. For n=3,4,5 the respective totals including the complete graph are 8, 64 and 1024 per R. Grid checks do not establish the continuous bound. I flagged a comment on the perturbed witness, now corrected. The intermediate target reaches the tolerance boundary before taking the halfway point. For R=100 and an endpoint edge on the four-label path the final gap is 15393935351/771590642550 < 1/50, which is sufficient. No arithmetic defect.
- **PASS — independent example count and residual.** The inserted representatives in arrival order have weights 1,38,12,86,4. I counted comparisons separately using the fixed midpoint trees for the five successive stages beginning at indices 1,2,4,6,20. In breadth-first order these are (1), (38,1), (12,1,38), (38,12,86,1), (12,4,86,1,empty,38). Attachment occurs for true probabilities strictly between 0.33 and 0.67 after accounting for the rounding rule. Neither endpoint occurs with those representatives. There are 26,57,16 labels requiring one, two, three queries respectively, giving 188 and leaving 4762 unseen. At labels 46 and 65 the weights are 3 and 6. The 4 versus 12 query rounds 1/4 to 12/50 by ties-to-even. The 3 versus 4 and 6 versus 12 queries round to 21/50 and 17/50. Hence the unseen pair has estimated odds (6/19)(21/29)(33/17)=4158/9367, giving error 1/3−4158/13525=1051/40575. The exhaustive pair scan below checks maximality on this input.

Both follow-up commands exited 0 with assertions active, zero errors and zero warnings. Outputs matched bounded.log and example.log byte for byte.

`python3 -B experiments/STARORDER/bounded.py`

```text
3 1 full/missing/empty 0 0 0 diam2/far/stars 3 4 3 intervals 9
3 21/20 full/missing/empty 1/100 1/82 1/82 diam2/far/stars 3 4 3 intervals 23
3 2 full/missing/empty 1/100 9/406 1/6 diam2/far/stars 3 4 3 intervals 973
3 10 full/missing/empty 1/100 121/2198 9/22 diam2/far/stars 3 4 3 intervals 5867
3 100 full/missing/empty 1/100 10201/39998 99/202 diam2/far/stars 3 4 3 intervals 9635
4 1 full/missing/empty 0 0 0 diam2/far/stars 25 38 4 intervals 9
4 21/20 full/missing/empty 1/100 1/82 1/82 diam2/far/stars 25 38 4 intervals 23
4 2 full/missing/empty 1/100 9/406 1/6 diam2/far/stars 25 38 4 intervals 973
4 10 full/missing/empty 1/100 121/2198 9/22 diam2/far/stars 25 38 4 intervals 5867
4 100 full/missing/empty 1/100 10201/39998 99/202 diam2/far/stars 25 38 4 intervals 9635
5 1 full/missing/empty 0 0 0 diam2/far/stars 367 656 5 intervals 9
5 21/20 full/missing/empty 1/100 1/82 1/82 diam2/far/stars 367 656 5 intervals 23
5 2 full/missing/empty 1/100 9/406 1/6 diam2/far/stars 367 656 5 intervals 973
5 10 full/missing/empty 1/100 121/2198 9/22 diam2/far/stars 367 656 5 intervals 5867
5 100 full/missing/empty 1/100 10201/39998 99/202 diam2/far/stars 367 656 5 intervals 9635
PASS
```

`python3 -B experiments/STARORDER/example.py`

```text
pairs 4950 measured 188 anchors 5 predicted without asking 4762
maximum gap 1051/40575 unseen maximum 1051/40575 decimal percentage points 2.590265
same answers on 4949 missing pair minimax lower bound 10201/39998
PASS
```
