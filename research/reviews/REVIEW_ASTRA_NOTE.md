# Review of Astra's proof note "Which optimal moves transfer?" (2026-12-19)

The reviewer is Claude (Opus 5.5) in the AXIOM session. It did not write the note. The materials are archived byte for byte in [research/external/astra_2026-12-19/](../external/astra_2026-12-19/) (SHA256SUMS there). The kit PDF and the standalone PDF differ in bytes, but their extracted text is identical (3,300 words each).

**Method.**
- Every check uses my own exact-arithmetic code ([experiments/astra_review/](../../experiments/astra_review/)) or the repo's solvers that predate the note. None of it uses Astra's checker.
- I ran Astra's checker only at the end, as a replay. It imports only `fractions`, `functools`, `itertools`, `math` and `random`. The rerun is byte-identical to its recorded `AXIOM-checks.txt` (exit 0; [astra_checker_rerun.txt](../../results/ASTRA_REVIEW/astra_checker_rerun.txt)). A replay is not independent evidence.
- This is exploratory. The F010 manuscript is not edited on the strength of this file.

## Verdicts

| # | Claim (note page) | My check | Verdict |
|---|---|---|---|
| 1 | Prop. 1: with λ_{i+1} ≤ λ_i/2, the set of all optimal first reads is P = {K, K−2, …} ∩ [1, K] (p. 1–3) | (a) The repo's F010k divide-and-conquer recursion (written before the note), with the first read forced to each r, for 3 ≤ n ≤ 16 and 2 ≤ K < n: openings = P in **105/105** cases, and the minimum = F(n,K) in each case ([openings_repo_dc.txt](../../results/ASTRA_REVIEW/openings_repo_dc.txt)). (b) Assumption-free: the reviewed generic minimax solver (F024) on discretised F010, full t grid, n ≤ 6: openings exactly P in **8/8** cells, no extra ties ([openings_discrete.txt](../../results/ASTRA_REVIEW/openings_discrete.txt)). | **Confirmed for the original weights λ_i = 2^(−i−1).** Caveat: (a) assumes the interval direct-sum (the recursion), and (b) covers only n ≤ 6. I did not check other decaying weights (Astra's "thirds" and "uneven" rows are replay only). |
| 2 | Two-batch reader: read all of P before seeing values; one decision then fixes every remaining read (p. 1, 3) | Discretised F010, n ≤ 6, 8 cells. The two-round value with P equals the adaptive optimum A in **8/8**. Negative control: shifting P by one place is strictly worse in 8/8 (e.g. 32 vs 14 at n=4, K=2). The fully fixed reader is strictly worse than A in 8/8, so the second round is necessary ([two_batch_discrete.txt](../../results/ASTRA_REVIEW/two_batch_discrete.txt)). | **Confirmed in the cells tested.** Not proved here for general n. |
| 3 | One-unread game on a poset: value 1/W, and the optimal openings are the complement of the intersection of all maximum-weight ≺₂-chains (p. 5) | My own game solver ([poset_game.py](../../experiments/astra_review/poset_game.py)) brute-forces the minimax over monotone labels on a grid. It does not use W. Run on 60 random posets (n = 4, 5; λ ∈ {1, 2}): value **60/60**, forced openings **260/260** ([page5_random_posets_v2.txt](../../results/ASTRA_REVIEW/page5_random_posets_v2.txt)). | **Confirmed.** |
| 4 | Prop. 2: a fixed batch Y is safe iff Y lies inside some one minimum-cost vertex cover of the ≺₂-incomparability graph; W_Y = B − τ_Y (p. 6) | Batches of size 2 and 3 on the same posets: game value = 1/W_Y in **640/640**. The step from W_Y to covers is the standard fact that a set is independent iff its complement is a vertex cover, so W_Y = W iff τ_Y = τ. | **Confirmed.** See the discretisation note below. |
| 5 | Four-price chain, λ = 1, K = 3: batches {1,3}, {2,3}, {2,4} lose 1/4; {1,2} loses 1/2; every single opening is optimal (p. 6) | My solver at g = 4 and g = 8. All six 2-batches match (the other two, {1,4} and {3,4}, also lose 1/2). Every single opening gives 1/4 ([page6_chain4.txt](../../results/ASTRA_REVIEW/page6_chain4.txt)). | **Confirmed.** |
| 6 | "A conflict invisible at every smaller size": m disjoint 3-chains. In problem A, batch Y = all bottoms gives W_Y = 2 (loss 1/2). Problem B swaps bottom and middle in one chain, so the same labelled Y gives W_Y = 4 (loss 1/4). The two agree on every smaller batch (p. 6) | My solver: m = 2 (n = 6) and m = 3 (n = 9). A loses 1/2 and B loses 1/4 on Y. All 6 (m = 2) and all 45 (m = 3) smaller batches give 1/4 in **both** problems ([page6_mchain.txt](../../results/ASTRA_REVIEW/page6_mchain.txt)). | **Arithmetic confirmed. As evidence it is much weaker than its wording suggests; see the attack below.** |
| 7 | F(4,2) = 3/104 and F(6,4) = 3/440 (p. 3–4) | The repo's F010k closed form gives the same values. | **Confirmed.** |
| 8 | Two-objective Γ = 65/63 at n=4, K=2; the limits 4/13 and 52/49; reconstruction optimum 1/40; the boundary example (a ≤ b, c unrelated, weights 1, 1, 1/2); equal weights at n=6, K=2 give openings only 3 and 4 | **Not checked independently.** Replay only. | Open. This is the next item to check. |

## Attack on page 6 (the owner relayed Astra's request to try to break it)

The construction is correct, and its proof is two lines. Any batch of fewer than m reads leaves one chain untouched, and an untouched chain alone reaches the maximum W = 4. The attack is on what it shows.

1. **The small-batch table is constant, not subtly matched.** In both problems, every batch smaller than m loses exactly 1/4. So the table carries no information in either problem. "Agree on every smaller batch" is true only because neither problem varies at all below size m. This is a counting fact: m disjoint copies of anything have this property. A and B are not delicately tuned to look alike. The example therefore does not show that joint conflicts are generally hidden from small tables. It shows only that a flat table predicts nothing.
2. **A and B are the same poset.** B is A with two labels exchanged. The "difference" lies entirely in which labelled items the batch names, and the order shows that directly. The roadmap concedes that the order stays visible. Any learner that sees the order computes W_Y with one longest-chain pass. The separation therefore holds only against a learner that sees loss tables but not the structure. The note says as much ("direct computation is cheap"). The slogan "a compact graph can encode the whole answer" is true, but here the graph *is* the input.
3. **Individually safe, jointly unsafe, already at size 2.** The four-price chain shows this with two items: {1} and {2} are each safe, but {1,2} is not. So the m-chain example adds only the "invisible below m" part, and point 1 explains why that part is cheap.
4. **What survives.** Props 2 and 3 are real, checked statements. The vertex-cover reduction is the result worth keeping. The m-chain example is a correct, deliberately simple unit test. It should not be cited as evidence that relational memory beats a flat table in X8 or elsewhere. Suggested rewording: "The loss of every batch smaller than m is the same constant 1/4 in both problems, so no table of smaller batches can tell them apart, while the order itself separates them at once."

**Discretisation note (a defect in my own first test, not in the note).** My first random-poset run played every batch on the grid g = W. In 24 of 408 batch cases the game came out *below* 1/W_Y, for example 1/4 vs 1/3. The cause: the adversary's hard profile for W_Y ≠ W does not lie on that grid, so the discrete game is easier than the continuous one. With g a multiple of both W and W_Y, all 640 batches match (row 4). The first run is kept as [page5_random_posets.txt](../../results/ASTRA_REVIEW/page5_random_posets.txt) and marked here as a mis-designed test.

## Prior art

- **Inside the repo.** F010_ADAPTIVE_GENERAL (F010k) already recorded that "the best first read is always a₁ (K odd) or a₂ (K even); later first reads at most tie". So the smallest member of P was known. The complete opening set, the general decaying weights, the two-batch reader and the poset/vertex-cover results are new *relative to the repo*. I made no external novelty search.
- **AutoKT** ([arXiv 2612.21047](https://arxiv.org/abs/2612.21047)) exists: N. Zhang, Y. Ma, H. Zheng, C. Wu, Z. Cao, "Automating Combinatorial Optimization Knowledge Transfer with LLMs", submitted 13 Dec 2026, cs.LG. From the abstract only:
  - It migrates knowledge from a source solver to a target problem with a three-stage agentic framework (local migration, global migration, validation).
  - It is evaluated on same-domain, cross-domain and new-domain tiers.
  - The abstract does not mention an accumulating experience pool or cost accounting. The full text has not been read.
  - It is direct prior art for HRLR's "solvers as tools transferred across domains". It must be cited in X8's prior-art note, and X8's novelty claim stays restricted to the relational vs flat vs rewired comparison under blind design with full cost accounting.

## Credit

The opening-set characterisation, the two-batch reader and the safe-batch / vertex-cover equivalence are Astra's. Those parts of the note survive this review as stated, within the scope of the table above. The m-chain example is correct, but this review recommends rewording how it is read.

## Addendum, same day: scope corrections and further checks

- **Rows 3–4: what a discrete check shows.** A grid restricts the adversary, so a discrete game value is at most the continuous one. Getting exactly 1/W_Y on grids that contain the hard profile therefore confirms the **lower-bound** half for the continuous game. For the **upper bound** it shows only consistency; that half rests on the note's short proof, which I read and found sound. Falsification pass at a doubled grid (n = 4, the 40 posets of the same seed): value 40/40, forced openings 160/160, batches 240/240 ([page5_random_posets_fine.txt](../../results/ASTRA_REVIEW/page5_random_posets_fine.txt)). Rows 1b and 2 are discrete in the same way, and the same caveat applies.
- **Row 1, other weights** ([openings_weights.txt](../../results/ASTRA_REVIEW/openings_weights.txt), [openings_weights_fine.txt](../../results/ASTRA_REVIEW/openings_weights_fine.txt)):
  - **Ratio 1/3 (inside the decay condition).** At g = 8, cells (4,3), (5,3) and (6,5) showed extra tied openings (2; and 2, 4). Refining the grid removes them: at (4,3), opening 2 loses 15 vs 14 at g = 16, 23 vs 21 at g = 24 and 26 vs 24 at g = 27; at (5,3), g = 16, 51 vs 48. In every refined cell the openings are exactly P, so the extra ties were artifacts of the coarse grid. Cell (6,5) was not refined, because it is too heavy for this solver. The other 4 cells equal P already at g = 8.
  - **Equal weights (outside the decay condition), n = 6, K = 2.** The openings are exactly {3, 4} at g = 8 and g = 12, as the note states (row 8, item 5: **confirmed**). P = {2} is *not* optimal there (10 vs 8). This is the negative control showing the decay hypothesis is needed.
- **Consistency with recorded readings.** F021 describes its K = 3 optimal reader as "after reading x1, skip x2 when x3 is small". That is the two-batch reader with P = {1, 3}. No F020/F021 reading conflicts with the confirmed two-batch claim, so none needs correcting.
- **Still open (row 8):** Γ = 65/63, the limits 4/13 and 52/49, the reconstruction optimum 1/40 and the boundary example. These are replay only.

## Addendum 2 (2026-12-19): Astra's stronger page-6 construction, and the page-4 claims

### The new construction
For m ≥ 3, A has m−1 branches h < b_i < s_i < t_i sharing a hub h, with λ_h = 1/2 (so b_h = 4) and λ = 1 elsewhere. B is A plus the single relation b₁ < s₂. The setting is the one-unread game.

**Computation** ([page6_v2_m3.txt](../../results/ASTRA_REVIEW/page6_v2_m3.txt), [page6_v2_m4.txt](../../results/ASTRA_REVIEW/page6_v2_m4.txt)). I used a new interval-state solver, [poset_game2.py](../../experiments/astra_review/poset_game2.py), checked against the earlier brute-force solver on 8 cases (control), at grid g = 12. The results:
- **m = 3 (n = 7).** A and B are connected and not isomorphic. The full game value is 1/6 in both. All 28 smaller batches give exactly 1/4 if h is in the batch (7 of them) and 1/6 if it is not (21), identically in A and B. The batch {h, t₁, b₂} loses 1/2 in A and 1/4 in B. Of the 35 batches of size 3, **only that one** differs.
- **m = 4 (n = 10).** Connected, not isomorphic, value 1/6 in both, and the batch {h, t₁, b₂, b₃} loses 1/2 in A and 1/4 in B. I stopped the smaller-batch sweep because it was too slow for this solver, so the m = 4 smaller-batch claim is not checked computationally.

**Proof for every m ≥ 3** (via Prop. 2, which is confirmed above). The heaviest ≺₂-chains are {h, s_i} and {h, t_i}, of weight 6, so W = 6.
- A batch without h must contain every s_i and t_i to destroy them: 2(m−1) > m items. So every smaller batch without h keeps W_Y = 6, a loss of 1/6.
- With h in the batch, the remaining chains are {b_i, t_i} of weight 4, and in B also {b₁, t₂} (b₁ < s₂ < t₂). Removing all of these takes h plus one item from each of the m−1 branches. So every smaller batch with h keeps W_Y = 4, a loss of 1/4, in both problems.
- A and B differ exactly on the batches {h, t₁, b₂, x₃, …, x_{m−1}} with x_i ∈ {b_i, t_i}: 2^(m−3) batches, all of size m. The m = 3 count of 1 matches.

**Verdict: correct, and it answers my first two objections.** The posets are connected and not isomorphic, and the smaller-batch table is no longer constant. What it shows precisely: the batch-loss function 1/W_Y has an interaction of order m. Every table of batches smaller than m is the same in A and B, yet the order separates them at size m.

**What it does not show.** The smaller-batch table depends on a single bit, whether h is in the batch, so it still carries almost no information. The separation is between a table of small-batch losses and the structure itself, which is visible and costs one longest-chain computation. It is not between learned relational memory and a flat memory. It is a good unit test for high-order interactions. It is not evidence for X8's relational-memory hypothesis.

### Page 4 (two objectives)
All checks are independent of Astra's formulas ([page4_checks.txt](../../results/ASTRA_REVIEW/page4_checks.txt), [page4_gamma_exact.txt](../../results/ASTRA_REVIEW/page4_gamma_exact.txt), [page4_limits.txt](../../results/ASTRA_REVIEW/page4_limits.txt)).
- **Optimum of task R = 1/40, single opening 2 for both tasks.**
  - Discretised exact minimax at g = 10, 20, 30: A_R = 1/40 exactly, and the opening sets are {2} for both I and R.
  - The continuum computation (below) gives 1/40, attained at a₂ = 1/5.
  - **Confirmed.**
- **The one-observation conflict at a₂ = 11/50.** For insertion I used the repo's F010k recursion D, which predates the note. Reading 1 then costs 117/4000 > 3/104, and reading in the tail costs 11/400 ≤ 3/104. For reconstruction, skipping 1 costs 11/400 > 1/40, and reading 1 costs 39/1600 ≤ 1/40. **Confirmed.**
- **Γ = 65/63.**
  - Exact continuum computation, n = 4, K = 2. Insertion loss of a transcript comes from F010's block formula (repo). Reconstruction loss = max_i λ_i·range_i/2.
  - Losses are convex in the second read's value, so only its endpoints matter. The worst first value is found exactly by enumerating every breakpoint of the piecewise-linear functions.
  - Controls: the same machinery returns 3/104 and 1/40.
  - Joint: **Γ = 65/63 exactly**, attained at opening 2 with a₂ = 13/63, inside the conflict window (1/5, 3/13). The other openings give 13/10, 5/2 and 13/5. **Confirmed.**
  - Discretised Γ_g came out as 1 at g = 10, 20, 30. That is not a contradiction: the conflict window contains no grid point at those g. It is recorded as a limit of grid tests.
- **The limit 4/13 at q = 1/2.** The repo's proven F(n,K) gives 1 − F/N = 0.289575, 0.306581, 0.307688, 0.307692, 0.307692 at K = d = 4, 8, 16, 24, 32. **Confirmed numerically.** The repo's F010 manuscript already states this 30.77% limit, so this part was not new.
- **General q and Γ → 52/49.** I checked symbolically that the limit of LN/(1+LN) equals 2q²/(2−q+q³) (4/13 at q = 1/2), and that Astra's Γ formula tends to 52/49 at q = 1/2. The first-crossing claim and the N/u formula hold exactly for q ∈ {1/2, 1/3, 1/5} and d ≤ 12. **The algebra is confirmed.** The Γ formula itself is verified computationally only at n = 4, K = 2.
- **Boundary example (page 5):** brute force at g = 12 reproduces it exactly. Insertion: reading c gives 2/3, reading a or b gives 3/4. Sum estimation: reading a or b gives 3/4, reading c gives 1. **Confirmed.**

**Status of the whole note after both addenda.** Every numbered claim I could test is confirmed within the scope stated. The m = 4 smaller-batch sweep of the new construction is covered by the proof, not by computation. The independent proof review for the manuscript (Prop. 1 and the two-batch reader) is running separately ([packet](PACKET_PROP1_TWOBATCH.md)).
