# Task: design a small, generic program language (DSL) for solving optimisation problems

`train_families.py` (in this folder) defines 7 problem families, T1–T7. Each instance exposes:
- `inst['attrs']`: named arrays, either per-item vectors of length n or an n×n matrix (names are meaningless);
- `inst['n']` and `inst['m']`;
- `inst['sol_type']`: 'perm' (an ordering of items 0..n−1), 'subset' (a 0/1 list of length n) or 'machines' (a list
  of m item sequences).

`F.cost(inst, sol)` is minimised; it returns inf if `sol` is infeasible. `inst['_c']` is hidden scoring data:
**programs must never read it.**

Write `dsl.py` in this folder providing:
- **Programs** as nested tuples `(op, *args)`. Leaves are `('attr', name)`, small integer or real constants, or
  library fragments (any closed subterm, used as a leaf of its type).
- **Types:** Vec, Mat, Scal, Perm, Subset, Machines (add more only if needed). `typeof(prog, inst)`.
- `run(prog, inst)`: returns a solution of `inst['sol_type']`, or raises.
- `enumerate_programs(inst, max_size, library=())`: yields well-typed programs whose output type matches
  `inst['sol_type']`, in nondecreasing size. Library fragments may be used as leaves.
- `size(prog)` and `subterms(prog)`: a list of (subterm, type) pairs.
- `REFERENCE`: a dict from family id to a program, the best rule you know for each training family, written in the
  DSL. State its size and whether you believe it optimal. Check its cost against `F.milp` at n = 6–8 using
  /opt/homebrew/bin/python3.
- `branching_report()`: the number of programs of each size up to 6, for one instance of each family.

## Rules
- **Primitives must be generic**: element-wise arithmetic, comparisons, sorting by a key, greedy scans with a
  feasibility test, and the like. No primitive may encode one family's rule. A primitive "solve T2" is forbidden;
  "argsort a vector" is fine.
- Keep the primitive set small (about 10–20). Smaller is better if it still expresses all 7 reference rules.
- Work **only** in this folder. Do not read any other file on this machine. Library documentation for numpy and
  scipy is allowed.
- Write `DESIGN_NOTES.md` listing every file you opened, your primitive set with one line of justification each,
  and the reference program sizes.
