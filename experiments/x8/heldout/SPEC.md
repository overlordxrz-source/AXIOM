# Task: write six held-out problem families, using the same conventions as train_families.py

Families (fixed in advance, from a timestamped design):

|id|family|notes|
|---|---|---|
|H1|fractional knapsack|items with value and weight; a capacity; items may be taken fractionally|
|H2|interval partitioning (minimum number of rooms)|assign every interval to a room, no overlap within a room; minimise rooms|
|H3|1‖ΣU_j (single machine, minimise the number of late jobs)|processing times, due dates|
|H4|F2‖C_max (two-machine flow shop, minimise makespan)|each job on machine 1, then machine 2|
|H5|1‖ΣT_j (single machine, minimise total tardiness)|NP-hard|
|H6|0-1 knapsack|values, weights, capacity|

## Conventions (copy them from train_families.py; do not change that file)
- Write a class per family with `sol_type`, `gen(n, rng)`, `cost(inst, sol)` (minimise; inf if infeasible) and
  `milp(inst, tl)` (a natural MILP via scipy HiGHS, returning dict(obj, proven, nodes, s)). Use `_wrap(...,
  fam='H<k>')` so that names are random per family.
- `attrs` may contain only per-item vectors (length n) and n×n matrices. A single global integer (for example a
  capacity, or a count) goes in `inst['m']`.
- Use `sol_type` 'perm', 'subset' or 'machines' when the natural solution is one of these. If none fits (fractions,
  for example), define a new sol_type, name it clearly, and document why. Choose the **natural** representation of
  each problem. Do not try to make problems easy or hard for any particular solver.
- Keep generator ranges similar to train_families.py.

## Deliverables (in this folder)
1. `heldout_families.py`, with `HELDOUT = dict(H1=..., ..., H6=...)`.
2. `check_heldout.py`: for each family, MILP optimum == brute-force optimum on 5 instances at n = 6, plus one
   negative control per family (a deliberately wrong model or solution that must mismatch). Run it and save
   `check_heldout.log`.
3. `specialists_full.py`: textbook rules for H1–H6, in the same role-binding, try-and-verify style as
   specialists.py:
   - ratio greedy for H1;
   - sweep for H2;
   - Moore–Hodgson for H3;
   - Johnson for H4;
   - for H5: EDD as a heuristic, plus an exact DP if feasible at small n;
   - for H6: dynamic programming (exact), plus the ratio greedy as a heuristic.

   Expose `candidates_full(I, cost)` and `run_full(c, I, cost)`. Verify that each textbook exact rule matches the
   MILP optimum at n = 6–8, and save `specialists_full.log`.
4. `NOTES.md`: every file you opened, and your representation choice for each family.

## Rules
- Work only in this folder. Do **not** open any other file on this machine. In particular, never open any file named
  `dsl.py` or anything under /Users/overlord.
- Use /opt/homebrew/bin/python3. No network, no git.
