# X8 · Longitudinal structural discovery with cheap certificates: design and held-out list (stamped BEFORE any DSL primitive is written)

2026-12-19. HRLR / H1-F. Owner's brief (relayed, verbatim in the session):
- cheap certificates of optimality;
- one-time discovery cost against repeated reuse;
- exact and near-optimal separately;
- no growth in size without a reason;
- relationships that persist, interact and accumulate across genuinely different problems, including structures
  never seen;
- cumulative cost against caching, transfer and conventional solvers.

## Why this domain (from the gates, `results/X8/READING.md`)
- **Gate 1.** In classic duality domains (assignment, matching, 2-SAT), HiGHS gets the structure at node 1 or in
  presolve, so discovery can buy only constant-factor speed.
- **Gate 2.** In families whose *natural* formulation is weak (big-M orderings, subtour constraints), HiGHS hits its
  time limit from n ≈ 12–20, while a hidden rule solves them in microseconds with an instance-level certificate.
- **So the universe is families of that second kind.**

**Why size helps, and when.**
- Discovery runs once, on small instances (n ≤ 8), where HiGHS validates a candidate rule in under a second.
- The per-instance certificate is near-linear, so it stays cheap at any n.
- HiGHS's cost on these formulations grows steeply with n (Gate 2), so the saving per instance grows with n while
  the one-time cost does not.
- **This holds only if a rule validated small stays correct large.** The per-instance certificate checks exactly
  that, wherever one exists. Families without one are labelled, and get spot checks against HiGHS where feasible.

## Universe
Each family is presented only as:
- an instance generator;
- a feasibility checker;
- an objective evaluator;
- a natural MILP model.

No names are given, and attribute names are randomised per family.

**Training curriculum** (order randomised; 5 orders): textbook polynomial rules, cited from memory (Smith 1956;
Jackson 1955; standard greedy results).
- T1 1‖ΣC_j
- T2 1‖Σw_jC_j
- T3 1‖L_max
- T4 TSP on a hidden line metric (distance matrix only)
- T5 interval scheduling, maximum number of compatible intervals
- T6 P‖ΣC_j (m identical machines)
- T7 unit jobs with deadlines, maximum total weight

**Held-out families** (never trained on), each labelled in advance:
|id|family|label|optimal method (textbook, from memory)|
|---|---|---|---|
|H1|fractional knapsack|recombination (ratio key as in T2, plus a greedy fill as in T7)|sort by value/weight, fill, split the last item|
|H2|interval partitioning (minimum rooms)|recombination (endpoint sort as in T5, plus a sweep)|sort start times, sweep|
|H3|1‖ΣU_j (minimum number of late jobs)|recombination (EDD as in T3, plus "drop the longest" repair)|Moore–Hodgson|
|H4|F2‖C_max (two-machine flow shop)|novel (a split by a predicate, then two sorts in opposite directions)|Johnson's rule|
|H5|1‖ΣT_j (total tardiness)|**negative control, inexpressible exactly** (NP-hard)|none exact; near-optimal with a certified gap only|
|H6|0-1 knapsack|**negative control for exactness**; near-optimality test|none exact; ratio greedy with the Dantzig LP bound gives a certified gap|

**Disguised-copy criterion.** A held-out family counts as "never encountered" if no training program, up to renaming
attributes, solves it on the validation set. This is checked by running every training program on it **before**
scoring.

## Arms (identical costs charged to all)
1. **Conventional:** HiGHS on the natural MILP, per instance, with a time limit. Charged its nodes and time; a
   time-limited instance is charged the limit and scored by its gap.
2. **Canonical-form cache:** reuses a stored program only when the family signature matches a solved one up to
   relabelling (invariant to attribute renaming); otherwise it falls back to arm 1.
3. **Nearest-neighbour transfer:** try the programs of the most similar solved families, then single-edit
   mutations, with try-and-verify (F028 machinery).
4. **Accumulating library:** enumerative search over the DSL plus the abstractions extracted from earlier solutions
   (DreamCoder-style compression, simplified: a whole program and any subterm used at least twice).
5. **Random library:** the same number and sizes of abstractions, drawn at random (X6's random-memory control).
6. **Told oracle:** given the correct program; it pays only per-use costs.

## Costs and measures
- **One-time costs:** candidate programs evaluated; validation MILP calls (nodes); library upkeep.
- **Per-use costs:** lookup, execution, certificate check. The primary units are machine-independent (candidate
  evaluations, MILP nodes, primitive operations); wall time is secondary.
- **Exact and near-optimal are scored separately:**
  - exact = certificate gap 0, or validation-optimal where no certificate exists;
  - near = certified gap ≤ 5%.
- **Longitudinal:**
  - discovery cost of the k-th family against k, over 5 orders;
  - held-out discovery cost at checkpoints after 0, 4 and 7 training families;
  - cumulative cost over N instances per family (n = 50–200), against every arm;
  - break-even N*, using F001 §1's setup + N·per-use form.
- **Utility problem** (Minton 1988 on learned macros slowing search; from memory, unchecked): measure the search
  cost per candidate against library size.

## Forecasts to fix in the run prereg (after the count, before the run): not yet written.

**Prior art, abstract-level only:** DreamCoder (Ellis et al., PLDI 2021). Library learning (Stitch, LILO): not yet
checked. Algorithm selection (SATzilla): not checked.
