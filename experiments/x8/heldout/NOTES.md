# X8 held-out families H1–H6: notes

## Files opened
I worked only inside `/private/tmp/claude-501/s/597973797229/scratchpad/x8_heldout/`. I listed that folder three times with `ls`. While comparing reruns I briefly created two temporary copies of the logs in the folder (`.prev_check.log`, `.prev_spec.log`) and then deleted them.

I read three files, which were already in the folder:
- `SPEC.md`
- `specialists.py`
- `train_families.py`

I wrote these files:
- `heldout_families.py`
- `check_heldout.py`
- `check_heldout.log`
- `specialists_full.py`
- `specialists_full.log`
- `NOTES.md`

I opened no other file. The scripts import `train_families` and `specialists` from this folder, plus numpy and scipy. I did not open any file named `dsl.py`, or anything under /Users/overlord. I used no network and no git. `train_families.py` and `specialists.py` are unchanged.

## Shared conventions
- I import `_wrap`, `_solve`, `_perm_ok`, `_completions` and `INF` from `train_families.py`. Each family calls `_wrap(..., fam='H<k>')`, so attribute names and their order are random per family and stable across its instances.
- `attrs` holds only per-item vectors of length n. The only global integer goes in `inst['m']`.
- Intervals are half-open, as in T5: x and y overlap iff a_x < b_y and a_y < b_x. This one test is used everywhere: in cost, the MILP, brute force and the sweep rule.
- A job is late iff C_j > d_j (strict).
- Generator ranges follow the training families:
  - p, p1, p2 and knapsack weights: `integers(1,30)`.
  - Knapsack values: `integers(1,50)`, as T7's weights.
  - Due dates d: `integers(1, Σp+1)`, as T3.
  - Interval starts a: `integers(0,100)`, with b = a + `integers(1,30)`, as T5.
  - Knapsack capacity m (no training analogue): uniform between ⌊W/4⌋ and ⌊3W/4⌋, where W is the total weight. This gives a varying tightness and never makes the instance trivial (m < W whenever W ≥ 2; the only exception is W = 1, which needs n = 1).

## Representation per family
| id | problem | sol_type | attrs | m | cost (minimise) | MILP |
|---|---|---|---|---|---|---|
| H1 | fractional knapsack | **`'fractions'` (new)**: length-n floats x_j ∈ [0,1] | v, w | capacity | −Σ v·x; inf if Σ w·x > m (+1e-9 tolerance) or any x outside [0,1] | an LP (no integer variables) |
| H2 | interval partitioning | `'machines'` | a (start), b (end) | n (rooms available) | number of non-empty rooms; inf on overlap inside a room, on a non-partition, or if len(s) ≠ m (as T6) | colouring model: x[j,r], y[r]; Σ_r x = 1; x ≤ y; x[i,r] + x[j,r] ≤ y[r] for every overlapping pair |
| H3 | 1‖ΣU_j | `'subset'` (the on-time set) | p, d | 1 | n − \|S\|; inf if S, sequenced by due date, misses any due date | z_j on-time; for each due date t: Σ_{d_j ≤ t} p_j z_j ≤ t (mirrors T7) |
| H4 | F2‖C_max | `'perm'` (one sequence, used on both machines) | p1, p2 | 1 | makespan from the flow-shop recurrence | disjunctive big-M (as T1–T3), one shared order binary per pair (permutation flow shop) |
| H5 | 1‖ΣT_j | `'perm'` | p, d | 1 | Σ max(0, C_j − d_j) | disjunctive big-M, with T_j ≥ C_j − d_j and T_j ≥ 0 |
| H6 | 0-1 knapsack | `'subset'` | v, w | capacity | −Σ v; inf if Σ w > m | binary knapsack |

Why each choice:
- **H1, new sol_type `'fractions'`.** A fractional knapsack solution is a vector of amounts. It is not a subset, a sequence or an assignment, so none of the existing types fits.
- **H2, `'machines'` with m = n.** Rooms play the role of machines, and a solution is a partition of the intervals into rooms. The number of rooms is the objective, so it cannot be given. I set m = n: that many rooms are always enough, and m reveals nothing. Setting m to the maximum overlap would have handed over the optimum. The order inside a room is irrelevant to the cost.
- **H3, `'subset'`.** This follows the project's own precedent. T7 is the unit-time weighted version of the same objective (on-time jobs), and there the solution is the on-time set, checked for schedulability. The principle: when the cost depends only on which jobs are on time, and the on-time set has a canonical schedule (due-date order), the solution is that set. Under the same principle H5 must be `'perm'`, because tardiness depends on the order. `check_heldout.py` confirms the representation: the on-time-set optimum equals the brute force over all n! sequences that counts late jobs directly (5/5 instances).
  - **Consequence (found, not designed):** under this representation the S-train rule `greedy_add(p, ascending)` already solves H3. That rule is the T7-type matroid greedy: add jobs in SPT order while the set stays feasible. It is never worse than Moore–Hodgson on 2000 random instances with n up to 40 (`specialists_full.log`), and try-and-verify accepts it before Moore–Hodgson. So for the specialist baseline, H3 is a near-transfer from T7, not a new structure. A `'perm'` representation would block this rule, because `greedy_add` exists only for subsets. I kept `'subset'` because it is the precedent. The coordinator should weigh this when interpreting H3.
- **H4, `'perm'`.** For F2‖C_max, permutation schedules are optimal (Johnson's theorem). The MILP uses the permutation model, which matches the representation and is also the stronger model. `check_heldout.py` additionally solves the general F2 model, with a separate order on each machine. It equals the permutation optimum on all 5 instances.
- **H5 and H6** use the plain textbook representations.

## Numerical notes
- **Rounding of MILP objectives for H2–H6.** HiGHS returns c·x of a point that satisfies the constraints only to about 1e-6 times the big-M coefficients. For example, it returned 106.999999 for 107. Against an exact `v <= o + 1e-9` test, that made correct optimal solutions look non-optimal: before the fix, try-and-verify rejected Johnson and the tardiness DP. Every feasible solution in H2–H6 has an integer objective, so `milp()` rounds to the nearest integer when within 0.01; otherwise it leaves the value raw. H1 is an LP and is not rounded.
  - **Validated range.** The raw error grows with the big-M coefficient (about Σp, so linear in n). Rounding is validated only for n ≤ 8, where the observed raw errors were at most about 1e-6. I did not run the MILPs at large n. A value within 0.5 of an integer optimum rounds correctly; 0.01 leaves margin while still exposing a clearly non-integral value, which would signal a modelling error.
  - **This departs from the training convention.** The T1–T7 `milp()` functions return raw objectives. T1–T3 use the same big-M `_disj`, so their optima can sit about 1e-6 below the true integer. A downstream test of the form `v <= o + 1e-9` is therefore stricter on the training families than on the held-out ones. I could not change `train_families.py`; the coordinator should either round there too or compare with a tolerance.
- **"proven" means HiGHS status 0, i.e. optimal within its default relative gap.** I believe the default is 1e-4, but I did not verify that here. For an integer objective below 10^4 such a gap implies exact optimality. At large n (for example H5 tardiness above 10^4), "proven" may mean only 0.01% from optimal. The training families have the same property. Comparisons in the scripts use an absolute tolerance of 1e-4. Distinct optimum values differ by more than 1e-3: they are integers, or for H1 rationals with denominators ≤ 29·29.
- **MILP size at larger n.** The H2 colouring model has n² + n variables and about n·(#overlapping pairs) rows. The H4 and H5 big-M models are weak; H4 needed about 50–650 nodes at n = 6. These are the natural textbook models, not tuned ones.

## check_heldout.py results (`check_heldout.log`, exit 0)
- **Positive check: 5/5 instances per family at n = 6.** The proven MILP optimum equals brute force. Brute force enumerates every solution of the family's sol_type and scores it with the family's own `cost()`:
  - H1: LP vertices, i.e. a full subset plus at most one fractional item.
  - H2: all set partitions (Bell(6) = 203).
  - H3 and H6: all 2^n subsets. H3 also gets an n! sequence brute force.
  - H4 and H5: all n! permutations. H4 also gets the general F2 MILP.
- **Negative control (a): a deliberately wrong MILP must disagree on at least 1 of 5 instances.** The counts below are the instances where it disagreed.
  - H1, integrality imposed: 4/5.
  - H2, overlap rows dropped: 5/5.
  - H3, only the last due-date row kept: 1/5. This control is weak but sufficient.
  - H4, machine-1-before-machine-2 rows dropped: 5/5.
  - H5, T_j ≥ 0 dropped, so it becomes total lateness: 5/5.
  - H6, LP relaxation: 5/5.
- **Negative control (b): a deliberately infeasible solution must cost inf.** It did, 5/5 per family:
  - H1 and H6: take every item (over capacity).
  - H2: every interval in one room.
  - H3: every job declared on time.
  - H4 and H5: a sequence with a repeated job.

## specialists_full.py results (`specialists_full.log`, exit 0)
The S-train candidates come first, unchanged. The new rules follow, each tried under every ordered pair of vectors as its role binding:
- `frac_greedy` (fractions);
- `sweep` (machines);
- `moore`, `knap_dp`, `knap_ratio` (subset);
- `johnson`, and `tard_dp` (perm, offered only when n ≤ 16).

EDD for H5 is the existing S-train candidate `('sort', d, 0)`. The rules never read `_c` or a family id. The test harness reads `_c` only to name the correct binding: `_wrap` stores the canonical arrays themselves, so an identity test finds them.

| family | textbook exact rule = MILP optimum (n = 6, 7, 8; 5 each) | same rule, roles swapped, worse | heuristic | try-and-verify accepted (tries / executions) |
|---|---|---|---|---|
| H1 | ratio greedy 15/15 | 15/15 | — | frac_greedy(v,w) (1/15) |
| H2 | sweep 15/15 | 15/15 | — | sweep(a,b) (4/18) |
| H3 | Moore–Hodgson 15/15 | 15/15 | — | **S-train greedy_add(p, asc)** (3/17) |
| H4 | Johnson 15/15 | 15/15 | — | johnson(p1,p2) (10/24) |
| H5 | subset DP 15/15 | 11/15 | EDD optimal on 5/15; mean relative gap 0.187, max 0.557 | tard_dp(p,d) (12/28) |
| H6 | DP 15/15 | 15/15 | ratio greedy optimal on 11/15; mean gap 0.010, max 0.065 | knap_dp(v,w) (10/26) |

Two further checks passed:
- **Smoke test at n = 200.** The exact rules for H1–H4 and H6, and EDD for H5, each return a finite cost in under 0.01 s. `tard_dp` is not offered at that size.
- **Regression.** On T1–T7, `recognise_full` gives exactly the same candidate, tries and executions as `specialists.recognise`.
