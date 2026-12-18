# Independent review: X7 G2 (untold baselines) and G3 (told ceiling)

Reviewer: a fresh agent with no shared context. Packet: `research/reviews/PACKET_X7_G2_G3.md` (HEAD f9cb930).
Scratch: `scratch/review_x7_g2g3/`. No existing file was modified, and nothing was committed. There were no network
actions. At most 2 heavy jobs ran at once. Memory was not measured. The longest job ran about 16 minutes.

## Headline

1. **Every replay reproduced exactly.** This covers the G3 rerun, the G2 search replay at .06/.075/.10, and the
   repair replay. All records match apart from `secs`.
2. **My own decision procedure settles all 14 G2 instances on which z3 timed out.** It enumerates all 15 groups
   of order 24 and the labellings consistent with the givens. A second solver (z3 with a fixed group table)
   confirms it on one .04 instance.
   - **All 10 open instances (told unique, z3 timeout) are unique as a group.**
   - The other 4 (told multiple) are multiple, as logic already forces.
3. **No non-O group fits the givens at f ≥ .04,** in all 90 instances (50 from G2 and 40 from the G3 grid at .04
   and .05). So the told and untold solution sets are **identical** there, not just their verdicts. At f ≤ .03
   non-O groups fit in 55 of 60 instances. Exactly one instance (grid .03, draw 14) is unique as O but multiple
   as a group. That is the **only observed case where "which group" carries information.**
4. **The z3 timeouts come from the solver, not from contention or the problem.**
   - z3 was rerun with at most one other reviewer job beside it: 4 of 4 still timed out. Rerun truly alone, 2 of 2 still timed out. Both times the first solve found T and the blocked solve ran out of the shared budget.
   - My classification-based solver decides each of these instances in ≤ 0.1 s, and every instance in ≤ 1.3 s.
   - So the speed gap between told and untold depends on the untold solver. It is ≥ 240 s against z3, and about
     1 s against classification-based enumeration (the told counter takes about 0.02–0.2 s).

Predictions written before my own runs (`scratch/review_x7_g2g3/PREDICTIONS.txt`):
- P1 (controls pass, .9): hit.
- P2 (at least one .04 open instance is untold-multiple, .7): **missed**. All 7 are unique.
- P3 (.05 open instances unique, about .7 each): hit, 3/3.

## Dependency table

|step|verdict|evidence (exact output)|
|---|---|---|
|1 protocols before runs|**PASS**|`openssl ts -verify` against `/etc/ssl/cert.pem`: `Verification: OK` for DigiCert and Sectigo on both X7_G2 and X7_G3. The tokens give `Time stamp: Dec 18 03:38:41 2026 GMT` (G2) and `Dec 18 04:18:38 2026 GMT` (G3). The SHA-256 values in the request tokens equal `shasum` of the current preregistrations (6a725bbd…dbb2, c1963226…8362). G2 began after its stamp (stderr created 22:38:45 EST, which is 03:38:45 GMT), and so did G3 (aborted run 23:18:47 EST, final run 23:56). The driver hashes match the registered values (ed1de2ce…, 2cee2b72…). Note: the G3 protocol was written while G2 was running, after its .04 timeouts were visible. This does not leak any told result.|
|2 x7_smt.py encoding|**PASS (with two fragilities, see attack 1)**|The current file's first 58 lines are byte-identical (`cmp`) to `git show f8ad8e5:experiments/x7_smt.py`, which hashes to 82a591db…df571. Only `_told`, `solve_told` and `_givens_only` were appended. Run through the copy (`exp/g2_subset.py`), it reproduces G2.|
|3 G2 run.jsonl|**PASS**|Replay of f = .06, .075, .10 (30 instances) plus all 20 repair records: `G2 subset records 50 diffs (excluding secs): []`. The z3 times are about 30% lower than in the original at .06, for example 92.01 → 68.13 s. The .06 draw 1 case, where z3's first table is not T, reproduces deterministically.|
|4 told counter + G3 driver|**PASS**|Full G3 rerun: `G3 rerun identical apart from secs: True 150 150`, and `aborted 7 == first 7: True`. Rerun wall time 3:37.|
|5 READINGs vs jsonl|**PASS on numbers; PARTIAL on reading** (see corrections)|Recomputed: z3 statuses per f; deduction counts; G2 solver time `4361.16` s over 70 records; G2 Brier .0770 and G3 Brier .331; T2 = 42/50; grid 0/0/1/10/16. Every check dict passes, and the deduction outcomes in G2 and G3 are identical. A minor error: the reported repair median of 121 is the upper middle value. The true median of 10 is **107.5**.|

## Attack points

### 1. SMT encoding: **PASS** (two fragilities to record)
- **Group axioms.** A finite associative quasigroup, which is the same as an associative Latin square, is a group.
  - Fix a. There is a unique e with ae = a.
  - Then for every b, a(eb) = (ae)b = ab, and left cancellation gives eb = b. So e is a left identity.
  - The same argument on the right gives a right identity e′, and e = ee′ = e′.
  - Inverses follow from Latin solvability.

  So "Latin + all 13,824 ground associativity equations + givens" is exactly "a group table extending the givens."
- **Blocking and parsing.** The blocking clause ("some cell differs from S") is correct. Values come back from
  `get-value` in the order requested, and the count is asserted to be 576.
- **Fragility (a).** In the second solve, any output that does not start with `unsat` is labelled "multiple",
  including a z3 `(error …)`. All 4 recorded multiples are confirmed independently (logic and my own solver), so no
  result is affected.
- **Fragility (b), undisclosed.** The protocol says "240 s per solve budget", but the code gives the two solves a
  **shared** 240 s. This matters for the .05 timeouts where the first solve had already found T: draws 4 and 8
  timed out in the blocked solve with almost no budget left. Disclose this.

### 2. Told counter: **PASS**
- **The #σ/|Aut| argument is right.**
  - Each consistent bijection σ gives T′ = σ⁻¹(σ(x)σ(y)), which is isomorphic to O.
  - Two maps σ and τ give the same T′ exactly when τσ⁻¹ preserves the product, that is, when τσ⁻¹ ∈ Aut(O).
  - |Aut(O)| = |Aut(S4)| = 24, and the code computes 24.
- **The propagation is correct.** LEFTDIV gives σ(y) = σ(x)⁻¹σ(z), and RIGHTDIV gives σ(x) = σ(z)σ(y)⁻¹. The
  final pass checks every fully assigned cell.
- **cap = 48 is sufficient.** Exhaustive counts are multiples of 24, so a count below 48 is 0 or 24, and a count
  that reaches 48 means at least 2 tables.
- **Hand tests through the scratch copy:**
  - full table → `('unique', 24)`;
  - no givens → `('multiple', 48)`;
  - Z24 givens told "O" → `('none', 0)`;
  - 5 random sparse cases agree with my own counter, which got 3/3/1/1/1 against repo multiple/multiple/unique ×3.
- **Independent replication.** On all 150 G3 instances, my own O-table count agrees with the repo's told verdict:
  `compared 150 mismatches []`.

### 3. The joint claim (36/36): **the author's correction is right but does not go far enough**
- **What logic forces.** Every O-table is a group table, and T lies in both sets. So the told solutions are a subset
  of the untold solutions. That one inclusion gives both implications: "untold unique ⇒ told unique" and "told
  multiple ⇒ untold multiple". The author is right that the 32 unique agreements are forced.
- **The 4 (multiple, multiple) agreements are not forced.** Untold-multiple allows told-unique. They carry content:
  in all 4, other O-tables fit. In fact, no non-O group fits at all in any of the 4, by my own scan.
- **Missed by the reading:** the 4 instances with (told multiple, z3 timeout) are **untold-multiple by logic**.
  These are .04 draws 0, 3 and 6, and .05 draw 0. They are decided, not open. Only the 10 (told unique, z3 timeout)
  instances were open.
- **Now resolved by computation:** all 10 are **unique as a group**. See attack 6.
- **"Agreement of verdicts" was the wrong statistic.** "No information" means the two solution sets are equal. That
  holds exactly when no non-O group admits a consistent labelling. My scan of all 14 non-O groups gives:

  |set|f|instances where a non-O group fits|told unique, untold multiple|
  |---|---|---|---|
  |G2 paired|.04–.10|0/50|0|
  |G3 grid|.05|0/20|0|
  |G3 grid|.04|0/20|0|
  |G3 grid|.03|15/20|**1 (draw 14: S3×Z4, A4×Z2, Dic3×Z2, Z3⋊Z8 fit)**|
  |G3 grid|.01, .02|40/40|0 (told is multiple anyway)|

  Positive control for this scan: givens planted from each of the 14 non-O groups at f = .04 and at .02 were found
  in 28/28 cases.
- **Verdict.** The claim "'which group' added no information where z3 decided" is **true but vacuous** on 32 of
  the 36 instances. The claim "only speed where z3 timed out" was **unshown when it was written** (in packet
  Claim 3, in the 128b413 commit message, and in the corrected G3 consequence bullet). It is now **established for
  these instances by this review's computation**: at f ≥ .04, told and untold have identical solution sets on
  90/90 instances. The boundary is at .03, where told information appears (1/20 decisive, and 15/20 instances
  with different solution sets).

### 4. Compute contamination: **PASS, contamination is not the cause**
- **First rerun (not isolated).** The registered `solve()` was rerun at 240 s on .04 draws 4 and 5 and .05 draws
  4 and 9. One other reviewer job ran beside it the whole time (my own non-O scan, then the z3 fixed-table check),
  so this run was within the 2-job cap but not isolated. The result was **4/4 timeout** (`240.02` s each).
- On .05 draw 4, the first solve itself timed out (`first_equals_T: null`), where the original run found T first.
  The concurrent job is the likely reason.
- **Second rerun, truly alone** (no other job of mine running), on .04 draw 4 and .05 draw 4: **2/2 timeout** (`239.33` s and `239.3` s,
  `first_equals_T: true` both times). With no load, z3 finds T and then cannot prove there is no second table in
  the remaining budget. Contention is not the cause. The binding constraint is the shared 240 s budget together
  with the hardness of the UNSAT proof for this encoding (`scratch/review_x7_g2g3/z3_alone.jsonl`).
- My own solver decides each of these instances in ≤ 0.1 s. The z3 timeouts are a solver artifact, not hardness of
  the question.

### 5. Repair at 20%: **failure is predicted by the sample size alone; the reading needs that caveat**
- Setup: 230 givens, 43-cell samples (7.5%), and a 1,500-sample budget. P(clean) is C(good, 43)/C(230, 43).
  - **10% wrong (23 bad):** P(clean) = 6.5e-3. Times G1's 7.5% completion rate (13/20), that gives 4.2e-3 per
    sample, a predicted median of about **106–164 samples**, and P(success within 1,500) ≈ 0.998. Observed: median
    107.5, 10/10 recovered. **Consistent.**
  - **20% wrong (46 bad):** P(clean) = 2.17e-5. That gives about **0.02–0.03 expected successes per instance**
    within 1,500 samples, and P(any success) ≈ 0.02–0.03. Observed: 0/10. **Predicted by arithmetic.**
- So R2's failure reflects the sampler, not the problem. The G2 reading half-says this ("clean subsets become too
  rare"). It should say plainly that the 20% failure follows from the sample size, about 3×10⁴ samples would be
  needed, and it is no evidence that the task is hard. The planned MaxSMT baseline is required before any
  "candidate target" language.

### 6. Independent recomputation: **PASS. All open instances decided; unique as a group**
- **Method** (`own_groups24.py`, `own_decide.py`, `own_run.py`; none of the repo's solver code). My code builds
  all 15 groups of order 24 as tables:
  - Z24, Z2×Z12, Z2²×Z6;
  - S3×Z4, S3×Z2², D8×Z3, Q8×Z3, A4×Z2, Dic3×Z2;
  - S4, SL(2,3) (2×2 matrices over F3 with determinant 1), D24, Dic6, Z3⋊Z8, and Z3⋊D8 (r inverts Z3, s
    centralises it).
- **Checking the group list:**
  - Each table is verified Latin and associative.
  - The 15 are pairwise non-isomorphic by invariants (order multiset, centre, derived-subgroup size, orders of
    squares): `invariant ties: []`.
  - The exact isomorphism test returns True on relabelled controls.
  - By the classical classification there are exactly 15 groups of order 24, so the list is complete.
  - The repo's O is verified isomorphic to S4.
- **How it decides.** For each group H, it enumerates the bijections σ with H[σx][σy] = σz on every given
  (queue propagation), builds each table, and collects distinct tables up to 2. Every returned table is
  re-checked: Latin, associative, and agreeing with the givens.
- **Controls:**
  - planted Z24, SL23, A4×Z2, Z3⋊D8 and Dic6 at .10 are all recovered (`T_among True`);
  - z3-unique instances (.075 d0, .05 d3) give 1 table equal to T;
  - z3-multiple instances (.06 d1, d9) give 2;
  - told-multiple .04 d0 gives 2;
  - the O-only σ count is 24 on .04 d1, matching the repo.
- **Results on all 50 G2 instances:**
  - z3 decided 36: **0 disagreements** with my verdicts.
  - The 14 z3 timeouts resolve as follows. At .04, draws 0, 3 and 6 are multiple, and draws 1, 2, 4, 5, 7, 8 and 9
    are **unique**. At .05, draw 0 is multiple, and draws 4, 8 and 9 are **unique**.
  - Every unique table equals T. The maximum time per instance was 1.32 s, for all 15 groups.
- **Cross-check by a different solver** (`z3_fixedH.py`: z3 with the table of H fixed and σ unknown):
  - On **.04 draw 8**, a G2 timeout and the hardest instance for my code, the result is `unsat` for all 14 non-O
    groups and `sat` for S4. **This completion is unique as a group of order 24.**
  - On grid .03 draw 14, z3 gives `sat` for S3×Z4, A4×Z2, Dic3×Z2 and S4, and `unsat` for Z24, Z2×Z12, Z2²×Z6,
    S3×Z2², D8×Z3, Q8×Z3, SL23 and D24. The rerun of the last 3 groups gives `unsat` for Dic6 and Z3⋊D8 and `sat` for Z3⋊Z8. **z3 and my code agree on all 15 groups** (exactly S3×Z4, A4×Z2, Dic3×Z2, Z3⋊Z8 and S4 fit).
  - The first run was cut off by a session interruption after D24. The last 3 groups were rerun separately
    (`z3_fixedH_rest.jsonl`).

## Forecast scoring
- **G2 R1 is scored too generously.** "Recovered ≥ 18/20" cannot be evaluated on 10 draws. Report it as
  "not scorable as worded (10/10 on the 10 run)", or drop it from the Brier score. Without R1 the Brier is .085,
  with 6 of 8 true.
- **G2 S6** was met exactly at the bar (10 − 8 = 2). It is correct as scored.
- **G3 T5 and the reading.** T5 was scored "no", which is correct. But the reading then says "the told threshold is
  about .05". Under the preregistered definition (the smallest f with ≥ 19/20 unique), the threshold is **above .05
  and not measured**. Say that.
- All other scores check out, including both Brier values.

## Premises that are wrong or under-justified
1. **"Untold threshold ≈ .06–.075" (G2 and G3 readings).** This is z3's decision threshold, not the uniqueness
   threshold. Exact untold uniqueness on the G2 instances is 7/10 at .04, 7/10 at .05, 8/10 at .06 and 10/10 at
   .075. That is identical to told at every f.
2. **"The honest band where recognition matters is f ≈ .04–.06" (G3).** On these data the band is empty for
   information at f ≥ .04. For compute, the band exists only against z3, where the gap is ≥ 240 s. Against
   classification-based enumeration the gap is about 1 s, roughly 10× slower than the told counter. That baseline
   leans on heavy prior knowledge (the classification of order-24 groups), which will not carry over to orders
   without a usable classification. The only told information seen is at f = .03 (1 of 20 instances).
3. **The HRLR metric.** "(learned − untold)/(told − untold) scored in time-to-correct-answer" depends entirely on
   which untold solver is chosen. At f ≥ .04 the told − untold gap is ≥ 240 s against z3 and about 1 s against
   classification-based enumeration. State which baseline is meant. Any X7 learned-knowledge
   gate on sparse O givens needs f ≤ .03, a harder group order, or a different task, such as noisy givens after a
   MaxSMT baseline.
4. **The shared 240 s budget** (attack 1b) is undisclosed.
5. **"G2's timeouts may be slightly inflated by contention."** This has now been tested: the timeouts persist when z3 runs alone (2/2).

## Overall verdicts
|claim|verdict|
|---|---|
|1. G2: z3 decides at .06–.075 ahead of deduction; times out at .04; repair 10/10 at 10%, 0/10 at 20%; no wrong outputs|**Established with caveats.** The numbers reproduce exactly. The caveats: the shared 240 s budget is undisclosed; "z3 threshold" must not be read as "uniqueness threshold"; the 20% repair failure is explained by sample size (P(any success) ≈ .02–.03); R1 is not scorable as worded.|
|2. G3: told completion unique at about .04–.05 (grid 10/20, 16/20)|**Established as numbers.** The counter is replicated independently 150/150. The caveat: "threshold ≈ .05" contradicts the preregistered definition, under which it is above .05.|
|3. Joint: told = untold on all 36 decided instances; "which group" adds only speed where z3 timed out|**Not established as originally argued** (32/36 forced, and the timeout cases were unknown). **The conclusion is now established for f ≥ .04 by this review's computation:** told and untold solution sets are identical on 90/90 instances, including all 14 G2 timeouts. The speed gap is ≥ 240 s against z3, and about 1 s (roughly 10×) against classification-based enumeration. At f = .03 being told adds information (grid draw 14).|

## Required corrections
1. **G3 READING and packet Claim 3.** Restate the joint claim. 32/36 is forced; 4/4 is content; the 4
   (told multiple, timeout) instances are untold-multiple by logic. The 10 open instances are now decided unique as
   a group (cite this review). At f ≥ .04 the solution sets are identical (0/90 non-O fits). At .03, told
   information appears (grid d14).
2. **Commit 128b413's message** says "'which group' is a compute shortcut, not information". Correct it on the
   record, for example in the next commit message or in the G3 reading. Git history cannot be edited, so it must not
   be edited silently.
3. **Replace "untold-z3 threshold ≈ .06–.075"** with "z3's decision threshold". Report the exact untold uniqueness
   rates, which are equal to the told rates.
4. **Qualify "the honest band where recognition matters is .04–.06".** For information the band is empty at
   f ≥ .04. For compute it exists only against z3. Classification-based enumeration decides every instance in
   ≤ 1.3 s, against about 0.02–0.2 s for the told counter. Any time-to-answer credit for recognising O must name
   its untold baseline.
5. **G2 deviations:** disclose the shared 240 s budget across both solves, and record that the contention concern
   was tested (see attack 4).
6. **G2 R1:** mark it "not scorable as worded" and give the Brier with and without it. Correct the repair median
   to 107.5.
7. **G3:** replace "told threshold ≈ .05" with "above .05 by the preregistered ≥ 19/20 definition; 16/20 at .05".
8. **Repair:** state that the 20% failure is predicted by P(clean 43-sample) = 2.2e-5, so it is no evidence that
   the problem is hard. Run MaxSMT before calling it a target.
9. **Optional hardening:** make `solve()` classify the second-solve output only as `sat`, `unsat` or
   timeout/error.

## Reproduction (all under scratch/review_x7_g2g3/)
- `g3_rerun.jsonl` (G3 full rerun) and `g2_subset.jsonl` (G2 .06/.075/.10 plus repair).
- `own_controls.jsonl`, `own_all50.jsonl` and `own_nonO.jsonl` (own decision procedure, controls and non-O scan).
- `z3_unloaded.jsonl` and `z3_alone.jsonl` (attack 4) and `z3_fixedH*.jsonl` (cross-solver check).
- `PREDICTIONS.txt` (predictions written before the runs).
