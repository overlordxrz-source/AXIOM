# Independent review: Proposition 1 (complete opening set), the two-batch reader, and the task-R extension

**Reviewer.** Claude (Opus 5.5), a fresh subagent with no shared context. I did not write the note, the packet or any script under `experiments/`. The review is dated 2026-12-19.

**Inputs.** I read the following:
- the packet `research/reviews/PACKET_PROP1_TWOBATCH.md`;
- the proof note `research/external/astra_2026-12-19/AXIOM-research-note.tex`, pages 1–4 (lines 27–124);
- the F010 manuscript `research/papers/F010/adaptive_reading.tex`, in full;
- the earlier review `research/reviews/REVIEW_ASTRA_NOTE.md`.

I treated all of them as data.

**Constraints kept.**
- I modified no existing file and made no commits.
- Scratch output is in `scratch/review_prop1/`, which is gitignored. There is one exception: one fetched arXiv PDF (2012.09475) and its pdftotext output were written to the session scratchpad (`/private/tmp/claude-501/s/597973797229/scratchpad/pdf1/`), outside the repo. This file is the only file written in a tracked path.
- I compared `git status` at the end with the start-of-session snapshot. My only new entries are this file and the ignored `scratch/`. Other changes appeared during my run that I did not make (presumably by the coordinating session): commit 932a923, the edit to REVIEW_ASTRA_NOTE.md, and the new `experiments/x8/*` and `results/X8/*`. No `__pycache__` is tracked.
- Every computation ran in under 2 minutes, with peak RSS around 27 MB. No job ran at the same time as another heavy job of mine, and none had to be killed.

---

## 1. Packet table (rows 1–4)

Each row is replayed from the repo root with `.venv/bin/python`. Outputs are in `scratch/review_prop1/row{1,2,3}_replay.txt`. Apart from the timing lines, all three replays are **byte-identical** to the recorded files in `results/ASTRA_REVIEW/`; I checked this with `diff`.

| row | verdict | evidence (exact output) |
|---|---|---|
| 1 `openings_repo_dc.py` | **PASS** | The last line is `TOTAL agree 105 disagree 0` (1.2 s). The script prints only the n ∈ {6, 10, 16} rows; all 26 printed rows have `"match": true`. For example, `{"n": 6, "K": 4, "openings": [2, 4], "P": [2, 4], "value": "3/440", "F": "3/440", "match": true}`. **Caveat.** This row uses the repo's divide-and-conquer recursion, which assumes the interval direct-sum. That premise is *not* used by the proof of Prop. 1 (§3, S-table), so the row is supporting evidence only. |
| 2 `openings_discrete.py` | **PASS** | 8 lines (6.4 s), all with `"extra_ties": []` and `"P_attain": true`. The lines are reproduced in full below. |
| 3 `two_batch_discrete.py` | **PASS** | 8 lines (3.4 s), all with `"claim_holds": true`. The lines are reproduced in full below. |
| 4 `openings_weights*.py` | **NOT RUN** (not requested) | Ratio 1/3 lies inside the hypothesis, so the proof below covers it. My random-weight checks include ratio 1/3 among the sampled ratios. Equal weights violate the hypothesis. My own negative control confirms that the two-batch policy fails there (§2, NC4). |

Row 2, exact lines:
```
{"n": 4, "K": 2, "g": 8, "A": 14, "forced": [18, 14, 32, 36], "openings": [2], "P": [2], "P_attain": true, "extra_ties": []}
{"n": 4, "K": 3, "g": 8, "A": 6, "forced": [6, 7, 6, 12], "openings": [1, 3], "P": [1, 3], "P_attain": true, "extra_ties": []}
{"n": 5, "K": 2, "g": 8, "A": 28, "forced": [40, 28, 64, 72, 80], "openings": [2], "P": [2], "P_attain": true, "extra_ties": []}
{"n": 5, "K": 3, "g": 8, "A": 14, "forced": [14, 16, 14, 24, 28], "openings": [1, 3], "P": [1, 3], "P_attain": true, "extra_ties": []}
{"n": 5, "K": 4, "g": 8, "A": 5, "forced": [6, 5, 7, 5, 12], "openings": [2, 4], "P": [2, 4], "P_attain": true, "extra_ties": []}
{"n": 4, "K": 2, "g": 16, "A": 28, "forced": [38, 28, 64, 76], "openings": [2], "P": [2], "P_attain": true, "extra_ties": []}
{"n": 5, "K": 3, "g": 12, "A": 21, "forced": [21, 24, 21, 36, 42], "openings": [1, 3], "P": [1, 3], "P_attain": true, "extra_ties": []}
{"n": 6, "K": 4, "g": 8, "A": 12, "forced": [14, 12, 16, 12, 24, 28], "openings": [2, 4], "P": [2, 4], "P_attain": true, "extra_ties": []}
```
Row 3, exact lines:
```
{"n": 4, "K": 2, "g": 8, "A": 14, "fixed_N": 18, "P": [2], "two_round_P": 14, "wrongP": [3], "two_round_wrong": 32, "claim_holds": true}
{"n": 4, "K": 3, "g": 8, "A": 6, "fixed_N": 8, "P": [1, 3], "two_round_P": 6, "wrongP": [2, 4], "two_round_wrong": 12, "claim_holds": true}
{"n": 5, "K": 2, "g": 8, "A": 28, "fixed_N": 40, "P": [2], "two_round_P": 28, "wrongP": [3], "two_round_wrong": 64, "claim_holds": true}
{"n": 5, "K": 3, "g": 8, "A": 14, "fixed_N": 18, "P": [1, 3], "two_round_P": 14, "wrongP": [2, 4], "two_round_wrong": 24, "claim_holds": true}
{"n": 5, "K": 4, "g": 8, "A": 5, "fixed_N": 8, "P": [2, 4], "two_round_P": 5, "wrongP": [3, 5], "two_round_wrong": 12, "claim_holds": true}
{"n": 6, "K": 4, "g": 8, "A": 12, "fixed_N": 18, "P": [2, 4], "two_round_P": 12, "wrongP": [3, 5], "two_round_wrong": 24, "claim_holds": true}
{"n": 6, "K": 5, "g": 6, "A": 4, "fixed_N": 6, "P": [1, 3, 5], "two_round_P": 4, "wrongP": [2, 4, 6], "two_round_wrong": 8, "claim_holds": true}
{"n": 5, "K": 3, "g": 12, "A": 21, "fixed_N": 28, "P": [1, 3], "two_round_P": 21, "wrongP": [2, 4], "two_round_wrong": 36, "claim_holds": true}
```
Rows 2 and 3 are discretised. A grid restricts the adversary, so these rows support the lower-bound side and are only consistency checks for the upper-bound side. This was already noted in the earlier review.

---

## 2. My own exact computation (a method other than the repo's)

The code is `scratch/review_prop1/vertex_check.py`. It uses Python `fractions` only and imports no repo code.

**Method.** The loss ρ(S,a) of a read set S on input a is computed **straight from the definition**:

  sup_t min_j sup_{a′ in the fibre} c_{a′}(j,t).

- The fibre is a product, over the unread runs, of sorted boxes lo ≤ b₁ ≤ … ≤ b_m ≤ hi. The cost c is convex in a′, so its sup over the fibre is attained at a vertex.
- The vertices of a sorted box are the step vectors (lo^k, hi^{m−k}).
- For each vertex and slot, c is piecewise linear in t. The supremum over t is taken exactly, over all knots and all pairwise crossings of linear pieces.
- This route uses **neither the run formula nor the crossing formula for C(I)**. Those two formulas appear only as things being compared against.

**Results.** Raw outputs are in `run_n6k4.out`, `run_general.out`, `run_general_big.out` and `run_nc_thresholds.out`.

**n=6, K=4, original weights** (99 s):
- b = (8, 16, 32, 64) and b_T = 320/3. C([5,6]) = 3/320 by the definition-level evaluator and also by the crossing formula.
- W = 440/3 and **A = 3/440**.
- Brute force over all nonadjacent sets gives the unique maximum {1, 3, T}.
- **The thresholds are 3/55, 12/55 and 8/11 = 40/55**, and they sum to 1.
- The hard profile is x = (0, 3/55, 6/55, 3/11, 1, 1).
- On x, the minimum over all 15 read sets of size 4 is **3/440**. It is attained by 8 sets, and these are exactly the sets that leave no two adjacent path nodes unread.
- On x, each of the three omissions (5, 3, 1) gives exactly 3/440.
- **Two-batch policy upper bound.** I evaluated it on the 3003-point grid G = 8, on 243 targeted inputs at the thresholds ±1/1000, on 300 random rationals, and on x. The worst value is **exactly 3/440**, never more.
- **Forced non-P openings.** For each, I computed the zeroed profile x′ and the minimum of ρ over the read sets that contain p:

| p | zeroed node | W′ | 1/W′ | min ρ on x′ | repo DC forced value (comparison only) |
|---|---|---|---|---|---|
| 1 | 1 | 416/3 | 3/416 | 3/416 | 3/416 |
| 3 | 3 | 368/3 | 3/368 | 3/368 | 3/368 |
| 5 | T | 80 | 1/80 | 1/80 | 1/80 |
| 6 | T | 80 | 1/80 | 1/80 | **3/208** |

  All four exceed A = 3/440. For p = 1, 3, 5 the bound 1/W′ equals the forced value given by the repo recursion. For p = 6, deep in the suffix, the recursion gives 3/208 > 1/80. **Provenance:** 3/208 comes only from the repo's divide-and-conquer recursion, whose lower side assumes the interval direct-sum, an unproved packet premise. So "1/W′ is not tight at p = 6" inherits that premise. The proof needs only the lower bound 1/W′, which my own code verified (attack 2).

**Random weights with λ_{i+1} ≤ λ_i/2.**
- Ratios were drawn from {1/2, 1/3, 2/5, 1/10, 3/7, k/100 with k ≤ 50}; the boundary ratio 1/2 is included.
- I covered 3 ≤ n ≤ 7 and every 1 ≤ K < n, including K = 1 and K = n−1. Original weights were run separately for n ≤ 7.
- Both tasks I and R were run, in two runs with seeds 1219 and 77.
- The task-R checks use `rho_R`, which implements the R run formula C_R(I) = max λ_i/2 directly. They therefore test the path, profile, policy and exclusion arithmetic **given** that formula, not the formula itself. The formula is proved in attack 5.
- Total: **4,270 + 2,040 checks, 0 failures**, on 17,138 policy inputs, of which 6,658 were targeted at the thresholds.
- The checks per case were:
  - every page-2 inequality;
  - C = us/(u+s);
  - the unique maximum set is J;
  - min over all K-sets of ρ(S, x) = 1/W;
  - two-batch worst value ≤ 1/W, with equality on x;
  - for every p ∉ P: min over S ∋ p of ρ(S, x′) ≥ 1/W′, and W′ < W.

**Reduction check (S2) with arbitrary positive weights, not decaying.** On 60 random cases, the definition-level ρ equals the run formula with the crossing-formula C(I): **60/60**.

**Identity with F010 (S12).** For original weights, W = 1/F(n,K) from F010 eq. (Fclosed), and W = 2^K/U(d) + 8⌊2^K/3⌋ from the note. This holds in **741/741 pairs** with 2 ≤ K < n ≤ 40.

**Page-4 numbers, n=4, K=2.** A_I = 3/104 and A_R = 1/40. Γ arithmetic gives 65/63. The tail after reading 1 costs 117/4000 > 3/104, and skipping 1 in task R costs 11/400 > 1/40. All of these match the note.

**Negative controls** (each must fail, and each did):
- NC1: a wrong block cost (task R's cost in place of task I's) disagrees with the evaluator in 40/40 cases.
- NC2: always omitting T exceeds 1/W. At (6,4) it reaches 3/320. With targeted inputs plus the all-zero input (run_nc_thresholds), it fails in 60/60 random-weight cases, but the all-zero input exposes it trivially. On the S5 input set alone (big run counter `nc_detected`), it was exposed in only **98/242** cases. NC3 is the check that actually measures how sharp the S5 inputs are.
- NC3: thresholds inflated by 2% exceed 1/W in 58/60 cases. Choosing the omission while ignoring b reaches 1/32 at (6,4).
- NC4: with equal weights (hypothesis violated), n=6, K=2, we get b = (2, 2, 5/6), so the path weights are not increasing. Then W = 17/6, and the two-batch worst loss is 1 > 6/17.

---

## 3. Step-by-step proof review

The setting is F010's game with general positive weights. A is the infimum, over deterministic adaptive readers with K reads, of sup_a ρ(S(a), a). P = {K, K−2, …} ∩ [1, K], J = {T, K−1, K−3, …}, and u = λ_{K+1}.

| step | content | verdict |
|---|---|---|
| S1 | C(I) = max_r (1/P_r + 1/S_r)^{-1} for every positive weight vector (note p.1) | **Correct, but the note only asserts it.** F010 Lemma 3.2 proves it: Steps 1 and 2 (worst case at the all-0/all-1 completions, and the covering criterion) never use the weights. Step 3's location of the maximum is weight-specific but is not needed, because D* = max_j (1/T_j + 1/P_{j+1})^{-1} is exactly the formula. Checked at definition level. |
| S2 | Loss of a transcript = max over unread runs of (hi − lo)·C(run), for general weights | **Correct; the note's proof is a pointer ("F010 §3 with weights left general").** F010 Lemmas 3.1 and 3.3 use the weights only through scaling, which is weight-free. The proofs go through verbatim. 60/60 at definition level with arbitrary weights. This is the main thing the manuscript must write out. |
| S3 | Page-2 bounds | **Correct** (attack 1). |
| S4 | The policy uses exactly K reads, and every width is known after reading P | **Correct, with one wording error.** "These widths sum to 1" holds only for **even K**. For odd K, 1 ∈ P and the sum is **1 − a₁ ≤ 1**. Example: K=3 gives Δ₂ + Δ_T = (a₃ − a₁) + (1 − a₃). The weighted-average step needs only ≤ 1, so nothing breaks. Read count: \|P\| + \|J\| − 1 = (K+1) − 1 = K. |
| S5 | The policy's loss is at most 1/W | **Correct.** If T is omitted, the only unread run is [K+1, n] on [a_K, 1], with loss Δ_T/b_T ≤ 1/W. If i ∈ J∖{T} is omitted, the unread runs are {i} on [a_{i−1}, a_{i+1}], with loss Δ_i λ_i/2 = Δ_i/b_i ≤ 1/W, and [K+2, n] on [a_{K+1}, 1], with loss ≤ r ≤ (8/9)/W. The case K=1 gives J={T}, policy = read a₁, loss (1 − a₁)C([2,n]) ≤ 1/W. The case n−K=1 gives r = C(∅) = 0. |
| S6 | Strictly increasing positive path weights ⇒ the unique maximum nonadjacent set is J, and D_{K+1} = W | **Correct.** The exchange argument is valid: the last node must be in the set (add it, or swap it for its predecessor), then recurse on 1..K−1. Strict increase holds because b_{i+1} ≥ 2b_i and b_T ≥ 3/(2u) > 1/u ≥ b_K. Confirmed by brute force in every case. |
| S7 | Profile x_i = D_{i−1}/W: sorted, x_{i+1} − x_{i−1} ≥ b_i/W, and 1 − x_K ≥ b_T/W | **Correct.** For i < K this is D_i ≥ D_{i−2} + b_i. At i = K it uses D_K ≤ D_{K+1} = W. At T it uses W ≥ D_{K−1} + b_T. Relation to F010: x agrees with F010's w* on coordinates 1..K and differs only from K+1 on (1 versus sJ_K); at (6,4), x = (0, 3/55, 6/55, 15/55, 1, 1) and w* = (0, 3/55, 6/55, 15/55, 30/55, 30/55). F010 Remark 5.3 already says the tail is not pinned. |
| S8 | A ≥ 1/W by the one-input bound | **Correct.** reg(R) ≥ ρ(S(x), x) by F010 Lemma 3.4. If some i ≤ K is unread, its run contains i and spans at least [x_{i−1}, x_{i+1}], and C(run) ≥ C({i}) = λ_i/2 by the formula at r = i. Otherwise S = {1..K} and the run is [K+1, n]. The bound is on the worst case over completions of the transcript, not on the loss at x, as the note correctly says. |
| S9 | Every p ∉ P is strictly worse | **Correct** (attacks 2 and 4). With b_q zeroed, q = min(p, T), the profile inequalities hold for every node except q. Node q cannot be "the missing one": if p ≤ K it is read, and if p > K a tail read uses one of the K reads, so some i ≤ K is unread. Hence the forced infimum is ≥ 1/W′. Since q ∈ J and J is the unique maximum, W′ < W. |
| S10 | Every p ∈ P is attained | **Correct.** The two-batch reader reads P in any order first. |
| S11 | Task R: same opening set, value 1/W_R | **Correct** (attack 5). |
| S12 | Original weights: 1/W = F(n,K) | **Correct.** W = 2^K/U(d) + 8J_{K−1} and 1/F = 2^K/U(d) + 2^{K+1} + 8J_{K−3}. These agree by J_{K−1} − J_{K−3} = 2^{K−2} (F010 Lemma 5.1(i)). 741/741 pairs. |

**The packet's unproved premises.**
1. The block-cost formula is used. It is proved by F010 §3's own proofs, as described in S1 and S2.
2. The interval direct-sum is **not used anywhere** in Prop. 1, the two-batch reader or task R. Both bounds are evaluated with the run formula only, through an explicit policy and a one-input bound. It matters only for row 1's evidence and the note's page-7 recurrence.
3. The bound Wr ≤ 8/9 is proved in attack 1.

---

## 4. Attack points

**Attack 1 (page-2 bounds, endpoints): PASS.**
- Let the block have first weight u and total weight s. Then s ≤ u(1 + 1/2 + 1/4 + …) < 2u.
- The crossing at the first index gives us/(u+s).
- At any later r, P_r ≤ s and S_r ≤ s − u < u, so each term is ≤ (1/s + 1/u)^{-1}. Hence C = us/(u+s) **exactly**. Since this increases in s on [u, 2u), we get u/2 ≤ C < 2u/3.
- It follows that 3/(2u) < b_T ≤ 2/u.
- λ_{K−1−2(j−1)} ≥ 4^j u, so L ≤ (2/u)·Σ 4^{−j} = 2/(3u).
- C([K+2, n]) has first weight ≤ u/2, so r ≤ u/3. Then Wr ≤ (8/(3u))·(u/3) = 8/9.
- Endpoint cases:
  - K = 1: L = 0, J = {T}, A = C([2,n]).
  - d = n − K = 1: C = u/2, b_T = 2/u, r = 0.
  - K = n − 1 is the same as d = 1.
- Every inequality was rechecked exactly in all 4,270 cases.

**Attack 2 (forced opening deep in the suffix): PASS.**
- For p > K, set b_T = 0. Then W′ = D_K = Σ_{i∈P} b_i < W.
- On x′, the reader spends one of its K reads at p > K, so some i ≤ K is unread. That singleton costs ≥ b_i/W′ · λ_i/2 = 1/W′.
- The bound is the worst case over completions of the transcript on x′. By the one-input lemma it bounds the reader's regret. It does not claim the reader errs at x′.
- The worst case and the witness loss genuinely differ for p = 6 at (6,4): the one-input bound is 1/80, while the repo recursion's forced value is 3/208. That value assumes the interval direct-sum premise; the 1/80 bound does not. Both exceed 3/440, so the exclusion stands on the 1/80 bound alone.

**Attack 3 (widths known after P; omitted T; partial tail): PASS, with one wording fix.**
- Every width endpoint lies in P ∪ {0}. For i ∈ J∖{T}, i ± 1 has the parity of K, and the value at index 0 is 0. The width of T is 1 − a_K, and K ∈ P.
- If T is omitted, the loss is Δ_T/b_T, which is known exactly.
- If T is read, the rest of the tail is unknown, but its cost is at most r·(1 − a_{K+1}) ≤ r < 1/W whatever its values are.
- The wording fix: "sum to 1" is true only for even K. For odd K the sum is 1 − a₁.

**Attack 4 (strictness, no extra ties): PASS.**
- Strictness is proved, not merely optimality of P. W′ < W follows from uniqueness of J, because q ∈ J.
- Exactly, the forced-p infimum is ≥ 1/W′ > 1/W for every p ∉ P. This held in all cases checked.
- The coarse-grid extra ties in the earlier runs are explained by the grid. It excludes the zeroed profile x′, and a grid adversary is weaker than the continuous one.

**Attack 5 (task R): PASS.**
- The analogue of the run formula is elementary. The fibre is a product, the loss is a maximum over items, the optimal estimate is the midpoint, and the two endpoint completions attain the bound. So C_R(I) = max_{i∈I} λ_i/2.
- The singleton costs are both λ_i/2. b_{T,I} = 1/C ≤ 2/u = b_{T,R}.
- The facts that Prop. 1-R actually needs are different:
  - b_{T,R} = 2/λ_{K+1} ≥ 4/λ_K > b_K, for uniqueness of J;
  - W_R·r_R ≤ (8/(3u))·(u/4) = 2/3 < 1, for the upper bound;
  - the monotone singleton bound, for the lower bound.
- The inequality b_{T,I} ≤ b_{T,R} is used only for the Γ formula, which is outside this review.
- Checked exactly in about 1,900 task-R cases per run. These checks take the R run formula as given (see §2).

---

## 5. Overall verdict

**Established with caveats.**

Proposition 1 holds: the complete set of optimal first reads is exactly P, and the value is A = 1/W. So does the two-batch reader statement, and so does the task-R extension. This assumes positive weights with λ_{i+1} ≤ λ_i/2, deterministic readers and worst-case loss. The proofs are short and correct step by step. I found no counterexample, and my definition-level exact checks agree everywhere.

Caveats:
1. **The reduction is asserted, not written.** The general-weight block-cost formula and run formula are stated in the note with a pointer to F010 §3. F010's proofs carry over verbatim (S1, S2), but F010 states them only for λ_i = 2^{−i−1}. Until they are written out for general weights, the proposition rests on an unwritten (though routine) generalisation.
2. **Wording error.** "These widths sum to 1" is false for odd K; the sum is 1 − a₁. It is harmless, and the fix is "sum to at most 1".
3. **Scope of "optimal opening".** It is defined as the first read of some reader that attains A. Exclusion is the strict statement that the infimum over readers forced to start at p is ≥ 1/W′ > A. The value 1/W′ is a lower bound, not the forced value: at (6,4), p = 6, it is 1/80 against 3/208. The 3/208 is from the repo recursion and assumes the direct-sum premise.
4. **How the decay hypothesis is used.** It enters in exactly two places: (a) the path weights b_1 < … < b_K < b_T are strictly increasing, which gives uniqueness of J and hence *exactly* P; (b) W·r ≤ 1, which gives the upper bound. The lower bound A ≥ 1/D_{K+1} holds for every positive weight vector. With equal weights the policy fails (NC4, my run), and the opening set changes (row 4, recorded earlier, not replayed).
5. **Computational evidence is finite.** It covers n ≤ 7 with exact random weights, n ≤ 16 via the repo recursion, and n ≤ 6 assumption-free on grids. It supports the proof but does not replace it.
6. **No human mathematician** has checked any of this.

---

## 6. Novelty search

**How hard I looked.** I ran 23 web searches, all with generic mathematical phrases. No query contained a project name, a project member's name or a manuscript identifier. The only proper name in any query is "Fibonacci" (query 20), the name of a classical search method. Queries:
1. optimal recovery of monotone sequences adaptive queries
2. information-based complexity parallel versus adaptive information monotone functions
3. minimax threshold location sorted array weighted loss adaptive queries
4. adaptive sampling isotone functions partially ordered sets minimax
5. two-round adaptive algorithms optimal query complexity rounds of adaptivity
6. value of adaptivity sequential versus batch queries minimax
7. weighted vertex cover sequential information acquisition batch queries
8. sequential search optimal approximation monotone functions minimal regularity adaptive versus passive
9. optimal sequential and non-sequential procedures for evaluating a functional
10. optimum sequential search and approximation methods under minimum regularity assumptions monotone function
11. quadrature formulas for monotone functions adaption helps nonadaptive optimal
12. sorting under uncertainty queries offline optimum minimum vertex cover interval graph
13. explorable uncertainty fixed query budget minimize solution cost
14. sequentially optimal minimax algorithms passive versus sequential search best guaranteed result
15. optimal recovery monotone function finite number of values adaptive information worst case error interval
16. monotone function root or level set location fixed number of evaluations bisection optimal nonadaptive versus adaptive worst case
17. maximum weight independent set path alternating nodes characterization optimal first query sequential decision
18. round-competitive algorithms uncertainty problems parallel queries vertex cover
19. exact minimax adaptive algorithm fixed number of exact queries ordered values interval uncertainty optimal query set characterization (extended mode)
20. sequential minimax search for a maximum Fibonacci optimal first observation exact characterization
21. adaptive versus nonadaptive information nonsymmetric convex sets gain factor optimal recovery adaption problem
22. geometrically decreasing weights adaptive search optimal strategy parity of budget first query alternates
23. insert query point into sorted list with limited probes of unknown values weighted misplacement cost worst case

I fetched and read the arXiv abstract pages of 2309.07530, 2610.33733, 2012.09475 and 2101.05032. I read the introduction of 2309.07530 (ar5iv) and the full text of 2012.09475, extracted locally with pdftotext. The AMS page for the 1953 paper returned 403, and the scanned Fibonacci Quarterly PDF could not be read. Those two items are cited from search listings only.

**Result: nothing close was found.** I found no prior statement of (i) the complete set of optimal first queries, (ii) a two-round optimal policy, or (iii) the safe-batch/vertex-cover result, for adaptive minimax threshold location or recovery in sorted data with geometrically decaying weights. The closest prior work follows. I judge none of it to anticipate (i), (ii) or (iii).

| # | work | relation | anticipates (i) / (ii) / (iii)? |
|---|---|---|---|
| 1 | J. Kiefer, "Sequential minimax search for a maximum", *Proc. Amer. Math. Soc.* 4 (1953). https://www.ams.org/proc/1953-004-03/S0002-9939-1953-0055639-3/ (search listing only; the page returned HTTP 403) | The classical exact minimax sequential search (Fibonacci search). It has an explicit optimal first evaluation (two symmetric choices). Its follow-up, "Fibonacci search with arbitrary first evaluation" (Witzgall, *Fibonacci Quarterly* 10(2), listing only: https://www.mathstat.dal.ca/FQ/Scanned/10-2/witzgall-a.pdf), studies forced non-optimal openings. This is the conceptual precedent for "characterise optimal first moves, and price forced ones". | No, no, no. Different problem: a unimodal maximum, the length of the uncertainty interval, no sorted data, no weights. |
| 2 | J. Kiefer, "Optimum sequential search and approximation methods under minimum regularity assumptions", *J. SIAM* 5(3) (1957) 105–136. https://epubs.siam.org/doi/10.1137/0105009 (listing). Via [3]: the trapezoidal rule is optimal among all deterministic, possibly adaptive, methods for integrating monotone functions. | Adaption does **not** help for that linear target on monotone functions. F010's problem is a contrast: adaption helps by up to 4/13. | No, no, no. F010 should cite it in its IBC paragraph. |
| 3 | P. Gaillard, S. Gerchinovitz, É. de Montbrun, "Adaptive approximation of monotone functions", arXiv:2309.07530 (2023). https://arxiv.org/abs/2309.07530 | Sequential L^p approximation of monotone functions with instance-dependent complexity (GreedyBox, after Novak 1992). | No, no, no. |
| 4 | D. Krieg, E. Novak, M. Ullrich, "On the power of adaption and randomization 2: Non-symmetric convex sets", arXiv:2610.33733 (24 Oct 2026). https://arxiv.org/abs/2610.33733 | It bounds the gain of adaption for **linear** operators on non-symmetric convex sets by 27n. F010's related-work paragraph cites only part 1 (arXiv:2406.07108) and should add this one. | No, no, no. Linear targets, rates, no exact policies. |
| 5 | M. M. Halldórsson, M. S. de Lima, "Query-competitive sorting with uncertainty", *Theoret. Comput. Sci.* 867 (2021). arXiv:2012.09475, https://arxiv.org/abs/2012.09475 | Already cited in F010. A feasible query set is a vertex cover of the dependency graph. Their offline optimum is: forced queries, then a **minimum-cost vertex cover** of the remaining dependency graph (their Theorem 7). | (iii) **No, but it is the closest structural relative**: "optimal query sets ↔ minimum-cost vertex covers". Its objective is the cost of certifying an order, not a minimax loss under a fixed budget, and it has no batch-safety notion. The note's page 6 must cite it. (i) and (ii): no. |
| 6 | T. Erlebach, M. Hoffmann, M. S. de Lima, "Round-competitive algorithms for uncertainty problems with parallel queries", STACS 2021. arXiv:2101.05032, https://arxiv.org/abs/2101.05032 | Rounds of k parallel exact queries; it minimises the number of rounds, competitively. | (ii) and (iii): no. Its rounds are for certification, not a two-round minimax-optimal policy for a loss. Should be cited next to (ii). |
| 7 | Rounds-of-adaptivity results, e.g. learning partitions with optimal query and round complexities, arXiv:2505.05009 (tight r-round bounds; search listing only, not fetched). | A generic "few rounds suffice" theme. | (ii): no. These are asymptotic query counts for different problems. |
| 8 | Weighted independent set on a path (textbook DP; the note itself cites lecture notes). | Supplies the D-recurrence. | Standard tool. It does not anticipate the game-theoretic statement. |

**Bottom line.** I found no anticipation of (i), (ii) or (iii). The nearest relatives are [1] for the idea of characterising optimal and forced first moves, [5] for the vertex-cover form of optimal query sets, and [2]/[4] for the adaption-versus-non-adaption context. This search was a targeted web search, not a full literature review. MathSciNet and zbMATH were not available to me, and the 1953/1957 originals were not read. So novelty remains **unconfirmed but unchallenged**.

---

**Scratch evidence.** All of it is in `/Users/overlord/Projects/AXIOM/scratch/review_prop1/`:
- `vertex_check.py`, `run_n6k4.py`, `run_general.py`, `run_general_big.py`, `run_nc_thresholds.py`;
- their `.out` files;
- `row{1,2,3}_replay.txt`.

---

## 7. What the F010 manuscript would need so that the proof is complete there

1. **A general-weight Section 3.** State the scaling, no-information and run lemmas for arbitrary positive weights, with C(I) := max_{r∈I}(P_r^{-1} + S_r^{-1})^{-1}. The F010 proofs carry over verbatim; drop Step 3's location argument. Add the monotonicity fact C(I) ≥ C({i}) = λ_i/2 for i ∈ I, and its consequence: an unread i forces ρ(S,a) ≥ (a_{i+1} − a_{i−1})λ_i/2, with a₀ = 0 and a_{n+1} = 1. Keep Lemma 3.4 (the one-input bound) as it is.
2. **A tail-block lemma under λ_{i+1} ≤ λ_i/2.** C = us/(u+s) ∈ [u/2, 2u/3); hence 3/(2u) < b_T ≤ 2/u, L ≤ 2/(3u), r ≤ u/3, W·r ≤ 8/9, and b_1 < … < b_K < b_T.
3. **A path lemma.** For strictly increasing positive weights, the unique maximum-weight nonadjacent set of the path 1..K+1 is J. Zeroing any node of J strictly lowers the maximum.
4. **The theorem A = 1/W, with the two-batch reader.**
   - Fixed wording: "the widths sum to 1 for even K and to 1 − a₁ for odd K; in both cases at most 1".
   - An explicit read count.
   - Both omission cases, and the cases K = 1 and n − K = 1.
5. **The lower bound** via the profile x_i = D_{i−1}/W and Lemma 3.4, with a remark relating x to w*: same chain coordinates, different tail.
6. **The exclusion theorem.**
   - A precise definition: "optimal opening" means the first read of some reader attaining A.
   - The zeroed profile, handling both p ≤ K with p ∈ J and p > K.
   - Strictness W′ < W.
   - A remark that 1/W′ is only a lower bound on the forced value; for example, at (6,4), p = 6 has forced value 3/208 against the bound 1/80. The 3/208 is from the repo recursion and assumes the direct-sum premise; it should be re-derived before it is quoted.
7. **A corollary for λ_i = 2^{−i−1}.** 1/W = 1/F(n,K) via J_{K−1} − J_{K−3} = 2^{K−2}. This gives a second proof of Theorem 2.5 and the complete opening set P for all 1 ≤ K < n. It strengthens Remark 4.7, after Theorem 4.6 ("from K = 4 on it reads a₂ first"), and it answers Discussion item 2 for every ratio q ≤ 1/2.
8. **Task R.** Its definition; the elementary run formula (h − ℓ)·max_{i∈I} λ_i/2; and the theorem "value 1/W_R, openings exactly P", using b_{T,R} > b_K and W_R r_R ≤ 2/3.
9. **A remark on the hypothesis.** It is used only for the strict increase of b and for W·r ≤ 1. The lower bound 1/D_{K+1} holds for all positive weights. Equal weights give a counterexample to the conclusion: at n=6, K=2 the openings are {3, 4}. That is recorded in REVIEW_ASTRA_NOTE.md from a discretised run and was not replayed here; my own NC4 shows that the two-batch policy fails there.
10. **Updated apparatus.**
    - Scope remark (iii) and (iv) for general weights.
    - Appendix B: these checks, with their negative controls.
    - Appendix C: provenance and credit to the external note, this AI review, and the fact that no human check has been done.
    - Related work: Kiefer 1957 [2], Krieg–Novak–Ullrich part 2 [4], Erlebach–Hoffmann–de Lima [6], and the 1953 Fibonacci-search precedent [1].
    - Novelty still unconfirmed.
