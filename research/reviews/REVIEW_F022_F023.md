# Independent review: F022 (zoom test on discretised F010) and F023 (shortest paths with probes)

Reviewer: a fresh agent with no shared context, 2026-12-18. Packet: `research/reviews/PACKET_F022_F023.md`.
I modified no existing file and made no commits. All reruns and my own code are in `scratch/review_f022_f023/`, and my
own code is in `scratch/review_f022_f023/own/`. Nothing was sent over the network.

## Verdicts in one place

|experiment|verdict|
|---|---|
|**F022**|**Established with caveats.** The numbers are exact and reproduce bit for bit. My own code reproduces θ, A and the branch losses. θ approaches c = 3/13 and 1/5 numerically. The **post hoc "rounding law" θ(g) = ⌊c·g⌋/g is NOT established as a law.** It holds at the five tested g only because they are powers of two. With the repo's own code it fails for (4,2) on the full grid at g = 9, 13, 22 and 26. For (3,2) on the full grid it is automatic. "Independently confirms the manuscript's threshold c" must be withdrawn.|
|**F023**|**Established with caveats, for the computed cells only.** All A and N values reproduce and are confirmed by my own brute force. "No adaptive gain with independent weights" is established for the tested (graph, K, g) cells. I extended it to odd g. It is not established as a general statement about shortest paths. The explanations offered are not established: the §1 "design flaw" diagnosis and the "opponent answers so as to teach nothing" mechanism. The SUM-versus-ORD contrast is established only for G1/G2, K = 2, g ≤ 8, with g = 16 exploratory. The policy-shape contrast "two cutoffs vs F010's one" is **not a stable structural difference**. It holds under the raw set-change count at g = 8 and 16. It disappears once degenerate ties and tie bands are counted the same way in both domains, and F010 itself has 2 set changes at g = 32. The 11/13 remark should be deleted.|

## A. Replay of packet rows

|row|result|evidence|
|---|---|---|
|F022 prereg stamp|**PASS** (signature) / **PARTIAL** (ordering)|`scripts/verify_stamp.sh research/preregistrations/F022.md research/stamps/F022`: 4/4 "Verification: OK" (DigiCert and Sectigo, query and data). Time stamp Dec 18 21:09:13 2026 GMT, as the packet says. The F022 receipts entered git only in the results commit `4afea2d`, not in the prereg commit `ff6f751`. Run time rests on self-reported evidence: file mtimes (`f022_zoom.py` 21:09:31, `run.jsonl` 21:09:46 UTC) and the commit time. There is no closing manifest stamp.|
|F022 run|**PASS**|20 cells (n ∈ {3,4}, g ∈ {2,4,8,16,32}, mid and full grids) rerun into `scratch/review_f022_f023/f022_replay.jsonl`. All 20 are identical to `results/F022/run.jsonl` apart from `secs`. stderr is empty. The F021 control also checks out: (3,2,8), (4,2,8) and (4,2,4) match `results/F021/fullt_check.stdout` (full grid) and `run_small.jsonl` (mid grid).|
|F023 prereg + amendments stamps|**PASS** (signatures) / **PARTIAL** (process)|`F023.md`, `F023_AMENDMENT.md` and `F023_AMENDMENT2.md` each give 4/4 OK. The times are 21:18:47, 21:19:53 and 21:21:18 GMT, as in the reading. The mtime order is consistent at every step. F023 prereg 21:18:41, stamp 21:18:47, code 21:19:12, registered run 21:19:36. Then amendment 1 file and stamp 21:19:53, `f023_graphs.py` 21:20:07, amended runs 21:20:12–24. Then amendment 2 file 21:21:17, stamp 21:21:18, `f023_coupled.py` 21:21:30, coupled run 21:21:37, exploratory g = 16 at 21:21:50, reading 21:22:14. **But `research/stamps/F023/`, `F023_amend1/` and `F023_amend2/` are untracked: never committed.** `research/stamps/README.md` requires receipts to be committed before outcomes. There is no closing manifest. The signatures prove only that the prereg texts existed by the signed times. They prove nothing about when the runs happened.|
|F023 runs|**PASS**|Every run was replayed into scratch and is identical to the committed file (apart from `secs`). `check.json` 1/1. `run.jsonl` 5/5. `amend_check.jsonl` 2/2. `amend_run.jsonl` 20/20. `coupled_run.jsonl` 18/18. `coupled_G2_SUM_g16_exploratory.jsonl` 1/1. stderr is empty.|
|Brier scores|**PASS**|Recomputed in `own/brier.py` → `own/brier.json`: F022 .2262 (5/6), F023 registered .1464, amendment 1 .262 (3 scorable), amendment 2 .2133 (.2633 if U4 were scored yes). All agree with the readings. Each outcome was checked against the raw files: Z1–Z6, S1–S6, T1/T3/T5 and U1–U4. The scoring choices are questioned under C.|

## B. My own code (no repo imports)

### B1. F022, (4,2), full t grid (`own/f022_own.py`; output `own/f022_own_4_2_full_g8_g16.jsonl`)

Expected before running: patterns `SSrrrrrrr` and `SSSSrrrrrrrrrrrrr`, with A = 7/256 at both g. **Result: as expected.**
Every branch loss on the x2 branch is printed in the output file. On the full grid the skip branch (best of x3 and x4)
equals the continuum value max(v/8, (1−v)/64) **exactly** at every v. The read-x1 branch is ≤ the continuum
(1−v)·3/80. It is equal only where (g − v) is a multiple of 5. That is because the two-unknown run peaks 2/5 of the way along its
interval, which is on the grid only then.

|g|θ (own)|θ (repo)|A given x2 first (own)|A (repo)|optimal threshold policy|
|---|---|---|---|---|---|
|8|1/8|1/8|7/256|7/256|unique: skip iff v < 1/4|
|16|3/16|3/16|7/256|7/256|unique: skip iff v < 1/4|
|32|7/32|7/32|57/2048|57/2048|unique: skip iff v < 1/4 (i.e. v ≤ 7/32)|

All 20 F022 cells agree between my code and the repo (θ, pattern, A); see `own/f022_sweep.jsonl`.

### B2. F023 G2 (bridge) by brute force over weight vectors (`own/f023_own.py`; `own/f023_own_G2.jsonl`)

|model|g|A (own)|N (own)|repo|
|---|---|---|---|---|
|independent weights (box)|2|1|1|1, 1|
|independent weights (box)|4|1|1|1, 1|
|fixed total weight (SUM)|2|1/2|1/2|1/2, 1/2|
|fixed total weight (SUM)|4|1/2|3/4|1/2, 3/4|
|fixed total weight (SUM)|8|5/8|3/4|5/8, 3/4|

All agree. The same code finds the SUM gain. That serves as its positive control.

### B3. Box closed form, checked exhaustively (`own/f023_box.py`, `own/lattice_check.py`)

The closed form leaf = min_r max_r′ [Σ_{r∖r′} hi − Σ_{r′∖r} lo] is exact for independent intervals. The proof is one
line: for a fixed pair r, r′, the worst weights are hi on r∖r′ and lo on r′∖r. Checked against brute force on **every**
probe state with 0/0 mismatches in each case: G1 at g = 2 and 3 (256 and 625 states), G2 at g = 2 and 3 (1024 and 3125
states), and the 3×3 lattice at g = 2 (631 states, probe sets of size ≤ 2).

## C. Attack points

### 1. Is c derived correctly, and is the branch-local comparison the right analogue? **PASS (with one note)**
- The derivation follows Definition 4.3 (parity reader). For K = 2, c = 8y/(1+8y) with y = g(n−2,0)/4 = U(n−2)/4. U(2) = 3/20
  gives y = 3/80 and c = 3/13. U(1) = 1/8 gives y = 1/32 and c = 1/5. Lemma 4.2 (Read a₂ first) supplies the branch costs. An unread a₁
  costs v·U(1) = v/8. Reading a₁ costs (1−v)·U(n−2)/4.
- **Note.** The prereg's inequality "v/8 < (1−v)g(n−2,0)/4" leaves out the second term of the skip branch,
  (1−v)·g(n−2,1)/4. That term is (1−v)/64 for (4,2) and 0 for (3,2). Since (1−v)/64 < (1−v)·3/80 for every v, it never binds and c is
  unchanged. My branch table confirms that the skip branch is exactly max(v/8, (1−v)/64). The prereg should say so.
- **Right analogue: yes.** In the continuum the skip loss increases in v and the read-x1 loss decreases. So their crossing is the
  *unique* threshold of a minimax-optimal K = 2 reader. A threshold below c makes the read-x1 branch exceed F, and one above c
  makes the skip branch exceed F. In the discrete model at g = 8, 16 and 32 the optimal threshold policy is also unique and coincides
  with θ (B1). At g = 9, 13, 22 and 26, two threshold policies are optimal (ties), so there "the" discrete threshold is not
  unique.

### 2. Is ⌊c·g⌋/g a real match or forced? **FAIL as stated: mostly automatic, and not a law**
Most of the match follows from the definitions, as F023's own list of automatic features predicts. The rest is a
coincidence of the tested g.
- **(3,2), full grid: completely automatic.** Both branch losses are single-unknown runs peaking at an interval midpoint,
  which is always on the full grid. So the discrete branch losses *equal* the continuum losses at the grid points, and θ = (⌈cg⌉−1)/g follows
  by arithmetic. The sweep in `own/f022_sweep.jsonl` confirms this for every g = 2…32. The "⌊cg⌋" form itself fails whenever cg is an integer
  (g = 5, 10, …, 30), because v = g/5 is then a tie.
- **(4,2), full grid.** The skip loss is exact, and the read-x1 loss is ≤ the continuum. So θ ≤ (⌈cg⌉−1)/g is automatic. Equality is
  content, and it **fails**. The repo's own `f022_zoom.py` gives θ(9) = 1/9, not ⌊27/13⌋/9 = 2/9: there is a tie at v = 2/9, with both losses 1/36. It also gives
  θ(22) = 2/11, not 5/22. These are genuine discretisation failures. The ⌊cg⌋ form also fails at g = 13 (θ = 2/13) and g = 26 (θ = 5/26). There cg is an
  integer, v = cg is a tie, and θ is the last grid point strictly below c. Repo outputs for g = 9, 13 and 22 are in `f022_repo_g9_13_22.jsonl`; my code agrees and covers g = 26.
  Over g = 2…32, θ is always the last or the second-to-last grid point strictly below c.
- **4 of the 10 cells are near-forced.** At g = 2 and 4, cg < 1. v = 0 is a trivial skip (a₁ = 0 is known), and v = 1/g > c is a read.
- **What is content.** In (4,2) at g = 8, 16 and 32, the read-x1 discretisation deficit (about 1/g) was too small to move the crossing.
  More generally, θ(g) → c at rate ≤ 2/g. That convergence is real but expected, as the prereg itself says.
- **"Independently confirms c in two cells" overclaims.** The discrete model has the same cost function. The θ values only bracket c:
  (4,2) gives c ∈ (7/32, 1/4] and (3,2) gives c ∈ (3/16, 7/32]. They are *consistent with* c, not a confirmation of it.

### 3. Is "no adaptive gain with independent weights" a bug? Is there a proof? **PASS (not a bug); proof per cell, general claim open**
- **Not a bug.** Two independent implementations agree: mine brute-forces the weight vectors, the repo uses the closed form. I also
  extended the computation to odd g, using my closed form, which was exhaustively checked:

|graph|K|g tested (own)|A = N?|fixed-answer certificate equals N?|
|---|---|---|---|---|
|G1|2|2,3,4,5,7,8,16,32|yes at all|even g: yes (midpoint answer). Odd g: **no** (best over all maps is 2/3, 4/5, 6/7 < 1)|
|G1|3|2,3,4,5,7,8,16,32|yes at all|yes at all (midpoint, or exhaustive for odd g)|
|G2|2|2,3,4,5,7,8,16|yes at all|yes at all (midpoint for even g; the extreme map (0,g,g,0,0) for odd g)|
|G2|3|2,3,4,5,7,8,16|yes at all|**no**: exhaustive over all answer maps at g = 3, 5 and 7 gives 2/3, 3/5 and 4/7 < 1; midpoint at even g gives 1/2|
|lattice|2|2,3,4,5,8|yes at all (A = N = 3 − (g mod 2)/g)|yes (midpoint or near-midpoint map)|

- **Proof device.** If the adversary answers every probe of edge e with a fixed value v_e, an adaptive reader's
  path is fixed. So A ≥ max over maps v of min over |S| = K of leaf(S, v_S), and A ≤ N always. When this bound equals N, A = N is
  **proved** for that cell by a finite check. That holds for the even g tested: G1 (K = 2, 3), G2 (K = 2) and the lattice (K = 2), each with the midpoint answer.
  Carrying this to real weights would need N_continuum = N(g). I show that only for G1 K = 2, by hand (weights in [0,1]):
  - *Lower bound.* Answer every probe with ½. Probing one whole route gives that route length 1, and the other route lies anywhere in [0,2]. Choosing the probed
    route then costs up to 1 − 0 = 1, and choosing the other costs up to 2 − 1 = 1, so L = 1. Probing one edge of each route gives
    ½ + 1 − ½ − 0 = 1 for either choice. So A ≥ 1.
  - *Upper bound.* The fixed pair {a₁, b₁} guarantees L = 1 − |a₁ − b₁| ≤ 1.
  - So A = N = 1. I did not derive the other cells' continuum values.
- **The packet's "extreme-value adversary" fails in general.** On G1, answering a₁ = a₂ = g lets the reader pick route b with zero
  regret. It works only in specific cells (G2 K = 2, odd g).
- **No fixed-answer certificate exists for G2 K = 3 or G1 K = 2 at odd g.** The search was exhaustive over all maps at odd g. At even g, only the midpoint was tried for G2 K = 3, and it fails. A = N there holds only because the adversary *adapts*: its
  answer depends on which edges were probed before. So "the opponent can answer a probe in a way that teaches nothing" is
  not a one-line stalling argument.
- **General claim: neither proved nor refuted.** A random search found **no** box instance with A < N, in either of two families:
  - about 390 distinct small DAGs with ≤ 7 path edges, at (g, K) = (2,2), (4,2) and (3,3) (`own/random_dags_*.jsonl`);
  - about 6,100 arbitrary set systems ("paths" = any subsets) at (g, K) = (2,2), (3,2), (4,2), (3,3) and (4,3)
    (`own/random_setsystems_*.jsonl`).

  This supports the claim. But it is a search, not a proof, and its power to find a box gain is not shown: no box instance with a gain is known to serve as a positive
  control. The same recursion does find gains under SUM (B2).
- The Ben-Tal et al. (2004) analogy concerns adjustable *decisions* under constraint-wise uncertainty, not the choice of
  *observations*. It is unverified as an explanation, and the reading flags it as "from memory, unchecked".

### 4. Amendment 1 written after the registered run: is the disclosure adequate, are the forecasts fair? **PASS, with one correction**
- **Disclosure.** It is explicit ("written after the registered run and before any amended run"). The stamp (21:19:53) predates `f023_graphs.py`
  and every amended output by mtime.
- **Forecasts.** They are fair, not tailored: T1 predicted a gain at p = .85 and failed. T2 and T4 are correctly treated as vacuous.
- **Correction.** Amendment 1's diagnosis, "With 12 unknown edges … the unprobed edges fix the worst case", is refuted by its own
  results. G1 has only 2 unprobed edges at K = 2, and 1 at K = 3, and still has A = N. READING §1 still calls the result a
  "design flaw" for that reason. It should be marked withdrawn: the absence of gain is a property of box uncertainty on
  these graphs, not of the lattice's size.
- **Minor.** The registered value "A = N = 3 at every g" holds for even g only; at odd g it is 3 − 1/g (still A = N).

### 5. The 11/13 remark. **PARTIAL**
The wording does disclaim it ("It is not a claim. No shared principle predicts it."). But the 13 is nothing more than N·g at g = 16 (N = 13/16).
At g = 8 the same ratio is 5/6. The remark carries no information and brings numerology into "What it means", which the F023 reading
rule forbids ("never by numerology"). It should be deleted, or moved to a footnote stating that the denominator is N·g.

### 6. Does either reading claim more than its files show? **FAIL (several items, listed in D)**

### Additional finding: the policy-shape comparison uses two different metrics. **PARTIAL (the contrast is not stable)**
**The two metrics.**
- F022 counts only changes between "x1" and "not x1" (S, T, r).
- F023's prereg defines a switch as "a change of that set as v increases": the set of optimal second probes. This
  includes leaving the degenerate point v = 0, where all options tie in G2 + SUM.

**F010 under F023's set-change metric** (`own/f010_setchanges.py` → `own/f010_setchanges.jsonl`, (4,2) full grid):
- g = 8 and g = 16: **1** change (x3, then x1 from v = 1/4).
- g = 32: **2** changes (x3; then the tie set {x3, x4} at v = 7/32; then x1 from 1/4).
- (3,2) at g = 32: 1 change.

**G2 + SUM under the same metric:** 2 changes at g = 4 and 8, and 3 at g = 16.

**What this means.**
- At g = 8 and 16 the contrast "more switches than F010" holds under the raw set-change count.
- But one of the G2 + SUM changes is the degenerate v = 0 tie. Another, at g = 16, is a tie band [13/16, 7/8). F010 itself acquires a tie band at g = 32.
- Treating degenerate points and tie bands alike in both domains, each has one real switch: x3 to x1 in F010, a₁ to b₁ in G2 + SUM.
- So "two cutoffs and a three-band policy, unlike F010's single cutoff" (READING §3 and item 3) is not a stable structural difference. It depends on how ties are counted, and the count changes with g in both domains.

**U4.** Scored **no**, which is correct as worded under the prereg's switch definition. But "cutoff" in U4 was not defined, and
the cross-domain comparison was never put on one metric. The reading should state this and give the Brier score both ways (.2133 as
scored, .2633 if U4 counted as yes).

### Code and forecast details
- S6 says "(all probe states)", but the check sampled 150 random 2-probe states. T5 says "(all states sampled)", but it sampled 300 random states.
  The substance holds (my exhaustive checks in B3), but the scoring should note that the check ran as sampled, not as worded.
- S5 was scored "yes (1.0; trivially)": it is a vacuous hit counted in the Brier score. This is defensible as worded, but it is inconsistent with treating
  T2 and T4 as vacuous. Say so.
- `f023_coupled.py`: ORD constrains only a₁ ≤ a₂ and b₁ ≤ b₂, not the path a₁ c b₂. This is disclosed in amendment 2. "Route order gives no
  gain" therefore means only this partial order.

## D. Wording that claims more than is shown

**F022 READING**
1. "On the full grid, θ(g) = ⌊c·g⌋/g exactly in all 10 cells: the discrete optimum is the continuum threshold rounded down to
   the grid", and "Exactly: … equals ⌊c g⌋/g (full t grid)". This is true only at g ∈ {2,4,8,16,32}. It fails at g = 9, 13, 22 and 26
   for (4,2), and at multiples of 5 for (3,2). It is automatic for (3,2) and forced for g ≤ 4. Restrict the statement to the tested g, and say that it is
   mostly automatic (C2).
2. "As a side effect, this independently confirms the manuscript's threshold c in two cells." Withdraw this. The data bracket c to one grid
   step, in the same cost model.
3. "At fine zoom the computer's best strategy is the theorem's strategy, rounded to the grid." This concerns only the K = 2 second-read rule
   on the x2 branch. The "rounded" part fails off powers of two.
4. "it was reached from below by refining alone". It is approached, not reached (θ(32) = 7/32 ≠ 3/13), and only on the full grid. The mid
   grid overshoots.
5. "the branch-local skip threshold of the discrete optimum". The minimax optimum is a set of policies. θ is a branch-loss crossing,
   which coincides with the unique optimal threshold policy only at the g tested (C1).

**F023 READING**
6. §1: "This is a design flaw: the 10 unprobed edges fix the worst case whatever is probed." Refuted by G1 (C4); mark it withdrawn.
7. Item 1: "Shortest paths with independent weights and worst-case regret show no adaptive gain at all. This holds in 3 graphs,
   at budgets 2 and 3 and at every resolution." The lattice was run at K = 2 only. "Every resolution" means g ∈ {2,4,8,16,32}. My odd-g
   runs extend it, but the general statement is unproved. Same problem in the packet's claim line ("3 graphs, K = 2 and 3") and in the
   commit messages for `ec9dc4c` and `22e61a2` ("all g").
8. Item 1: "the opponent can always answer a probe in a way that teaches nothing usable". The simple version, a fixed answer per edge,
   fails in G2 K = 3 and in G1 K = 2 at odd g (C3). The mechanism is not shown.
9. Item 2 and item 4: "ordering the edges along each route does not [create a gain]" and "route order in shortest paths has none". This was shown on
   two graphs, K = 2, g ≤ 8, with only within-route order. Qualify it.
10. Item 3: "its policy shape (two cutoffs) differs from F010's (one)". The two domains were compared on different metrics. Under one metric, F010's count varies with g (1 at g = 8 and 16, 2 at g = 32); see "Additional finding".
11. Item 3: the 11/13 remark (C5).

## E. Required corrections (owner or authoring agent; I changed nothing)
1. Commit `research/stamps/F023/`, `F023_amend1/` and `F023_amend2/`. They are untracked, against the stamps README. Record that the F022 receipts
   entered git with the results rather than before them. Consider closing-manifest stamps for F022 and F023.
2. F022 READING: replace the post-hoc rounding-law paragraph. Suggested text: "At g = 2…32 on the full grid, θ is the last or second-to-last grid point
   below c. For (3,2) this is automatic (the branch losses are exact on the grid). For (4,2) it equals the last grid point
   strictly below c except at g = 9 and 22 (one lower); the ⌊cg⌋ form also fails at g = 13, 26, where cg is an integer and v = cg is a tie." Withdraw "independently confirms c". Fix items D3–D5.
3. F022 prereg (by a note, not an edit of history): the comparison omits the non-binding skip-branch term (1−v)·g(n−2,1)/4.
4. F023 READING §1 and amendment 1: mark the "unprobed edges fix the worst case / design flaw" diagnosis withdrawn (G1
   refutes it). Note that A = N = 3 holds for even g, and 3 − 1/g for odd g.
5. F023 READING item 1, packet and commit-message scope: "3 graphs (lattice K = 2; G1, G2 K = 2, 3), g = 2…32 powers of
   two". Present the explanation as a hypothesis. Cite the proof device (fixed-answer certificate) and where it fails.
6. F023: delete the 11/13 remark from "What it means".
7. F023: redo the policy-shape comparison with one counting convention for both domains and several g. Note that "cutoff" in U4 was undefined, and give the Brier score both ways (.2133 and .2633).
8. F023: note that S6 and T5 were sampled checks, not "all states"; the exhaustive check now exists in this review's scratch. Note S5 as a
   vacuous hit.
9. If "independent weights ⇒ no adaptive gain" is to be used as a general statement, it needs a proof. The random search here
   (about 6,500 instances, no gain) is support only.

## Scratch inventory
`scratch/review_f022_f023/`: replays `f022_replay.jsonl`, `f023_*.json(l)`; repo code at g = 9, 13, 22 in
`f022_repo_g9_13_22.jsonl`. `own/`: `f022_own.py`, `f022_sweep.py` → `f022_sweep.jsonl` (g = 2…32, both grids, both cells);
`f023_own.py` → `f023_own_G2.jsonl`; `f023_box.py` → `f023_box.jsonl` (closed-form checks, odd g, certificates);
`lattice_check.py` → `lattice_check.json`; `f023_random_dags.py`, `f023_random_setsystems.py` → `random_*.jsonl`;
`f010_setchanges.py` → `f010_setchanges.jsonl`; `brier.py` → `brier.json`.
Error files are all empty.
