# F005–F008 · Prior-art audit

**Verdict.** Cite the depth-two algorithms as known, not just analogous.[1][2][3]
The strongest overlap beyond those algorithms is the optimal-stopping interpretation of F005 and the inversion of an integrated distribution in F007.[4][5][6]
The width obstruction and the leading squared-log entropy term in F008 have close mathematical precedents.[7][8] The part to scrutinize further is the reduction **from a restricted first-probe decision to recovery of prices, quantitatively even with free continuation**. That is a narrower proposition than a new index theory, dimension theorem or coding law. No priority inference.

| Local proof | What the literature already gives | What still needs the local argument |
|---|---|---|
| [F005](F005.md), lines 8–46 | OR ordering; deterministic retirement/grade machinery.[2][4][5] | One fixed ratio for *all* backup reliabilities iff a grade-minimizing prefix admits regret-free completion; strict three-test witness. |
| [F006](F006.md), §§1–3 | Disjoint-chain optimum; controlled local games and optimality curves.[1][3][5] | Two endpoint prices invert a particular open patch; strict crossing refutes a fixed ranking with same-direction cutoffs. |
| [F007](F007.md), lines 19–70 | Read-once CNF evaluation; slope-to-distribution inversion; topological collision.[2][6][7] | Recover that curve from just the veto root, including arbitrary optimal tie-breaking; fixed-value separation. |
| [F008](F008.md), lines 19–84 | Antipodal width method and geometric-axis entropy asymptotics.[7][8] | Convert indistinguishability to actual regret against *any* root and convert coordinate rounding to feasible exact policies. |

## F005 · A grade, but not the usual index theorem

Dumitriu–Tetali–Winkler, §§2–4, pp. 605–607, compare advancing a fixed Markov chain with paying a certain amount to terminate; their Theorem 5.1 (p. 607) chooses a minimum-grade chain.[4] On p. 606 the stopped cost is expected expenditure plus the probability of not hitting the target times the quit price.[4] Thus, comparing a nonempty trial with quitting immediately gives precisely an expenditure/success break-even price. But the chain has a specified transition rule and normally an accessible target from every state.[4] A Boolean evaluator chooses which coordinate to inspect, can certify **false**, and on backup failure must resume. A minimum-grade theorem for chains does not establish the constant index here.

An even closer construction is Chawla–Christou–Harlev–Scully, Definitions 3.1–3.2 and 4.6 (PDF pp. 9, 12): multiple internal actions are allowed, but the local outside choice is deterministic retirement at price `y`.[5] Their Corollary 4.7 gives an expected minimum for chains; Definition 4.8 and Theorem 4.9 (PDF pp. 12–13) extend the surrogate distribution to MDPs and give a **lower bound**, not general optimality by local indices.[5]

**Reduction from the proof, not a theorem quoted from those papers.** At history `H` let `W(H)` be optimal standalone residual cost, zero at determination. For test `i` set

    g(H,i) = c_i + E[W(next) | H,i] − W(H) ≥ 0.

Summing in expectation up to the pause telescopes to `a+e−V`, with **unconditional** residual `e` as in [F004](F004.md), lines 41–75. For fixed `q`, charge `c_i + (1/q−1)g(H,i)` instead. A positive certificate pays zero terminal cost; stopping otherwise pays `y`. Comparing to immediate retirement gives exactly `R(q)=min (b+(1/q−1)h)`. Equivalently use a sufficiently large false-terminal penalty above the range of retirement prices being compared in the local game of Definition 4.6.[5] This changes the internal costs with `q`; it does not turn the whole family into one fixed grade. The limit at one is a **limit**, not evaluation of an OR with a publicly certain true bit.

The remaining iff is elementary finite-envelope geometry: zero penalty attains `L`; infinite penalty selects the smallest intercept `U` among zero-gap prefixes. A common minimizer exists exactly when these agree. The example only needs an upper bound on `L`; F006 supplies equality. Do not identify this criterion with existence of an optimal internal action at every state independently of every other process: it only answers whether one outside bit can start.

## F006 · Separate the algorithm, topology and witness

Boros–Unluyurt, DIMACS 99-24, Theorem 1, printed p. 10 (PostScript sheet 12), states optimality for depth-two series-parallel systems; Theorem 2 adds **identical components** for depth three.[1] Greiner–Hayward–Molloy, Observations 1–2, pp. 727–728, and Theorem 4, p. 729, give the depth-one orders and depth-two optimality with arbitrary costs; Observation 5 already reports depth-three failure even at unit costs.[2] Hellerstein et al., §§1.3–2, p. 4, explicitly give increasing `c_i/(1−p_i)` within each AND and `C(T)/P(T)` across terms under product inputs, crediting earlier work.[3] Adding the backup as a singleton term gives the cutoff by exchange, including ties. It is not a new positive class.

`x AND (y OR z)` **alone** is read-once CNF. Adding `OR d` makes a depth-three read-once tree; distributing it to force depth two repeats a variable. Neither the arbitrary-cost depth-two theorem nor independent copies justify the resulting decision.[1][2] A depth-first counterexample alone need not rule out a scalar backup decision: it might only change actions after a fixed opening.

The extra information in §1 is that the cheapest successful truncation takes `y` first, while zero-gap truncations must start `x`. Removing the expensive `z` charges at least its price per unit of extra success; strict inequalities persist locally. The two resulting linear forms in `(u,v)` are independent, so matching all responses forces injection. The circle argument then rules out a continuous scalar, not arbitrary encodings. Conversely, the two limits suffice **only by inverting the patch**. The two strict, reversed comparisons with a single bit exclude nested acceptance sets without continuity. The support values in §3 characterize that binary interface, not internal actions or arbitrary compositions; compare the different local curve in Definition 4.6.[5]

## F007 · The veto exposes an integrated distribution

`(A OR d) AND e` is precisely depth-two CNF. By the dual of Theorem 4 one can finish a clause at a time and compare cost per probability of falsifying it.[2] Hence compare `2s` with `V(t)/F`. Existence of a sorted optimum alone does not exclude tied interleavings: the local all-failure-path exchange strictly improves any policy planning a premature veto after a nonempty OR prefix. This yields disjoint optimal-root sets on opposite sides, so even a tie-breaking decoder reveals every threshold through strict challenges.

**Exact identification with a known transform.** Let `V₀` be the original OR cost and let `X` put mass `2^(−i)` at each `a_i` and the all-failure mass at infinity. The insertion slopes and value at zero give

    V(t) − V₀ = E min(t,X) = t − E[(t−X)₊].

For application of a real-valued theorem, restrict to a finite window and put the remaining mass at a finite sentinel beyond that window and all prices. Gushchin–Borzykh, Theorem 1(iii),(vi), pp. 288–289, equations (8)–(9), identify the integrated CDF and its one-sided derivatives; in particular it determines the distribution.[6] Chawla et al. likewise recover a surrogate CDF from an optimality curve in Definition 4.8, PDF p. 13.[5] Thus recovering knots from slopes is familiar. The problem-specific step is obtaining those slopes from *binary optimality responses*, not direct value queries. `V₀` is the right limit at zero and cancels in differences.

Once injectivity holds, the exact lower bound also follows by restricting to a small sphere in the chamber and applying the antipodal argument in Siegel, Proposition 1, p. 5, padding the output if necessary.[7] The grid bound is counting distinct responses, not a computational lower bound. The fixed-value pair in lines 57–65 keeps the **single-backup root sets**, not the whole enlarged-OR cost function, equal. No contradiction with transform inversion. Sorted labels, unrestricted precision and challenges chosen after encoding matter.

## F008 · What produces the rate

**Lower-bound bridge.** In disjoint coordinate intervals, differencing the two insertion curves at the ends of interval `i` cancels every other coordinate. At one endpoint the absolute gap `Δ` is at least half the weighted coordinate difference. Setting `s` at the midpoint converts the wrong whole-block order into `Δ/4` excess because the cost difference has slope `F` in `s`. A non-veto start need not commit to a whole order. On the larger-value instance an interrupted order pays at least the saving from moving the veto first: half of a first price at least `1/4`, including when that probe is `d`. This is why the collision bound survives optimal continuation with prices revealed. It is a **pairwise worst-context** bound on these boxes, not a global norm identity for regret.

**Continuous messages.** Siegel defines manifold widths with continuous parameter selection and reconstruction (p. 1); Proposition 1 (p. 5) uses a continuous odd sphere map and coincident antipodal parameters before considering reconstruction.[7] Centering the price box supplies that sphere; here the preceding loss argument replaces norm reconstruction. No continuous decoder is needed. Inversely weighted widths equalize the exposed loss, yielding the local `2^(−k−6)` lower bound; sorted reach probabilities give `2^(1−k)` above. The width method is familiar, the loss comparison is essential.

**Bits.** Allard–Bölcskei, Definitions 1–2 (p. 3) and Corollary 6 (p. 5, v2), treat infinite ellipsoids with exponentially decreasing axes and base-two covering entropy.[8] For real axes `2^(−i)`, take their decay coefficient `c=1`, real factor `α=1`, input exponent `p=∞`: the leading term is `r²/2` for both sup and sum output norms at radius `2^(−r)`.[8] The second-order terms can differ.[8] This is a close numerical precedent, **not** a theorem on sorted finite prices or policy regret. The unconstrained weighted cube contains the sorted image; its packing does not automatically survive sorting. F008 reserves separate intervals, losing order `r log r` in log packing size, and uses upward rounding plus reoptimization to bound actual cost. The common leading term reflects the sum of decreasing coordinate precisions, not entropy of the truth bit. No sharp second-order term follows.

The local bit statement is deterministic, fixed length, `n≥r≥2`, uniform over contexts with exact truth. The lower construction can require veto prices proportional to `1/F`; the upper bound does not need to cap them. Neither bounded challenges, randomized encoders, unknown label order, nor discovery time are settled by this argument.

## Search scope and residual uncertainty

Read F004–F008 and checked project handoff, literature notes and history. External discovery used generic public terms only: depth-first AND/OR evaluation, read-once DNF, sequential series-parallel testing, Markov grades and retirement, bandit superprocesses and Whittle conditions, costly-information selection, decision sketches, stop-loss/integrated distributions, manifold widths and exponential-axis entropy. Checked the linked primary texts at the locations above; the DIMACS source was read from its compressed PostScript text operators. The known depth-two result was a positive retrieval control.[1][2][3]
The chain/controlled distinction is a check against a false exact match.[4][5]

The search was targeted open-web and accessible full text, not a systematic citation census. Older superprocess sources mentioned in the discussion on PDF p. 6 of Chawla et al. were not independently verified here.[5] Parametric reliability optimization, communication lower bounds for decision sketches and alternative terminology for sufficient statistics remain plausible sources of closer matches. I did not verify an earlier statement with the same backup quantifiers, two-test price recovery or first-action regret game. That is a search limit, not evidence of priority. This is literature comparison, not an independent proof certification or experiment replay.

## Sources

[1] https://archive.dimacs.rutgers.edu/pub/dimacs/TechnicalReports/TechReports/1999/99-24.ps.gz — Boros & Unluyurt — Sequential Testing of Series-Parallel Systems of Small Depth (DIMACS 99-24, compressed PostScript)
[2] https://cdn.aaai.org/AAAI/2002/AAAI02-109.pdf — Greiner, Hayward & Molloy — Optimal Depth-First Strategies for And-Or Trees
[3] https://arxiv.org/pdf/2208.03810 — Hellerstein et al. — Adaptivity Gaps for the Stochastic Boolean Function Evaluation Problem (v1)
[4] https://math.dartmouth.edu/~pw/papers/golf2balls.pdf — Dumitriu, Tetali & Winkler — On Playing Golf with Two Balls
[5] https://ziv.codes/chawla_combinatorial_2026/chawla_combinatorial_2026.pdf — Chawla et al. — Combinatorial Selection with Costly Information
[6] https://arxiv.org/pdf/1801.00977 — Gushchin & Borzykh — Integrated quantile functions: properties and applications (v1)
[7] https://arxiv.org/pdf/2402.04407 — Siegel — Sharp Lower Bounds on the Manifold Widths of Sobolev and Besov Spaces (v4)
[8] https://arxiv.org/pdf/2405.11066 — Allard & Bölcskei — Metric Entropy of Analytic Function Classes via Ellipsoidal Methods (v2)