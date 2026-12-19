# DSL design notes (X8 blind design)

## Files opened

Opened (read) by me:
- `SPEC.md` (this folder)
- `train_families.py` (this folder)

Created by me in this folder (and re-read/executed only by me):
- `dsl.py`: the deliverable
- `DESIGN_NOTES.md`: this file
- `_names_probe.py`: lists each family's attribute names and shapes. It does not read `_c`.
- `_role_probe.py`: works out which attribute name plays which role, by scoring candidate rules with `F.cost` against `F.milp`
- `_selftest.py`: API self-tests
- `_extended_sweep.py`: the 40-seed reference check
- `_alt_check.py`: checks the `ALTERNATIVES` programs against the MILP and against `MINIMAL_SET`
- Logs:
  - `reference_check_hs0.log` and `reference_check_hs1.log`: the main check under `PYTHONHASHSEED` = 0 and 1
  - `reference_check_hs0_final.log` and `reference_check_hs1_final.log`: the same check rerun on the final `dsl.py`,
    with identical results
  - `reference_check_v0_hardcoded_names_WRONG.log`: first run, kept as the record of the naming problem (see below)
  - `branching_report.log`
  - `selftest.log`
  - `extended_sweep.log`
  - `alt_check.log`

I opened no file outside this folder. Running Python loaded the interpreter, numpy and scipy, but I opened none of
their files myself. I used no network and no git.

**Disclosure about my context.** The harness put two things into my context that I did not open:
- The machine owner's global working-rules files, about working method only (`~/.claude/CLAUDE.md` and
  `~/AGENTS.md`).
- Short excerpts of the user's messages to the coordinator. These are about the research goals:
  - cross-domain transfer;
  - cheap optimality certificates;
  - a relational library vs a flat library;
  - keeping held-out information out of the building blocks;
  - a mention of Smith's rule, which is T2's rule.

None of it describes any held-out family. I designed the primitives from `SPEC.md` and `train_families.py` alone.

## Types

`Scal`, `Vec` (length n), `Mat` (n×n), `Perm`, `Subset` and `Machines`. No extra types were needed.

Element-wise operators broadcast the way numpy does, with Scal < Vec < Mat.
- A Vec inside a Mat expression is broadcast as a **row**: `op(M, v)[i, j] = op(M[i, j], v[j])`.
- `col(v)` gives the column broadcast: `col(v)[i, j] = v[i]`.
- So `lt(col(a), b)[i, j] = [a_i < b_j]`. Pairwise relations need no separate "outer" primitives.

Leaves:
- `('attr', name)`: typed by the array's shape;
- numeric literals: the enumerator uses only `CONSTS = (0, 1)`;
- `('lib', frag)`: a closed subterm used as one leaf of its own type, with size 1. `expand()` inlines these leaves.

## Primitive set (14)

| # | primitive | signature | justification (one line) |
|---|---|---|---|
| 1 | `add` | (A,B)→join | basic element-wise arithmetic |
| 2 | `sub` | (A,B)→join | arithmetic; also gives negation and descending keys (`sub(0, x)`) |
| 3 | `mul` | (A,B)→join | arithmetic; on 0/1 matrices it is logical AND |
| 4 | `div` | (A,B)→join | ratios (protected: x/0 → ±1e18, 0/0 → 0) |
| 5 | `lt` | (A,B)→join | strict comparison giving 0/1; with `col`, any pairwise relation |
| 6 | `le` | (A,B)→join | non-strict comparison; keeps "≤" relations 2 nodes cheaper than `1 - lt` |
| 7 | `col` | Vec→Mat | column broadcast, the only way to build pairwise (n×n) relations from vectors |
| 8 | `transpose` | Mat→Mat | the generic matrix op (column views of an asymmetric matrix) |
| 9 | `rowsum` | Mat→Vec | aggregates a matrix to per-item values (degrees, counts, totals) |
| 10 | `row` | Mat,Scal→Vec | reads one item's row of a matrix |
| 11 | `argmax` | Vec→Scal | picks a distinguished item (index), used with `row` |
| 12 | `argsort` | Vec→Perm | sorting by a key (stable, ascending): the generic priority-rule constructor |
| 13 | `gpack` | Perm,Mat,Vec\|Scal→Subset | greedy scan with a linear packing test: accept j iff Σ_{i∈S∪{j}} M[k,i] ≤ cap[k] for every row k |
| 14 | `listsched` | Perm,Vec→Machines | Graham list scheduling: each item, in order, goes to the machine with the smallest running total |

- **Unused by the references:** `add` and `transpose` (`UNUSED_BY_REFERENCE`). `mul` appears only in T5, as AND.
- **`MINIMAL_SET`:** 11 primitives, which drops add, mul and transpose. It still expresses all seven rules:
  - T5 can be written without `mul` (`ALTERNATIVES['T5_coverage_by_difference']`, also 13 nodes);
  - that version matched the proven MILP optimum on 15/15 instances (`alt_check.log`).
- **Why I kept the three extras:** a generic arithmetic and matrix vocabulary should not be trimmed to fit the
  training rules. `branching_report(ops=dsl.MINIMAL_SET)` gives the branching without them.
- **Correction on the record:** an earlier draft of this file and of `dsl.py` listed `mul` as unused. That was wrong,
  and it is fixed above.

**Choices I rejected, and why:**
- **A pairwise-conflict greedy, `gindep(Perm, Mat)`** (accept j iff `C[j, s] = 0` for every accepted s). It would cut
  T5 from 13 to 7 nodes (`gindep(argsort(b), lt(col(a), b))`). But it is a special case of `gpack`, and adding it
  only to shrink one training rule is the kind of tailoring the spec warns against.
- **`neg`**: `sub(0, x)` costs one more node.
- **`deal`** (round-robin assignment): `listsched` covers more cases, for example LPT for makespan.
- **`iota` / `outer_le` / `outer_lt`**: `col` plus broadcasting gives every pairwise relation with one primitive.
- **More constants**: each Scal leaf multiplies the branching.

**Enumerator pruning** (`prune=True`, the default). Every rule removes only constants or duplicates of the same size,
so nothing expressible is lost:
- no element-wise op whose two arguments are both literals;
- one argument order only for `add` and `mul`;
- no `sub`, `div`, `lt` or `le` applied to two identical arguments;
- no `transpose(transpose(x))`.

## Reference programs

The programs below are written with role letters (p, w, d, D, a, b). `dsl.py` turns each role into the actual
attribute name separately in every process; the next section explains why.

| fam | rule | program | size | believed optimal? | vs F.milp (n=6,7,8 × 5 seeds) | extended (n=6,7,8 × 40 seeds) |
|---|---|---|---|---|---|---|
| T1 | SPT | `argsort(p)` | 2 | yes (exchange argument) | 15/15 match | 120/120 |
| T2 | WSPT (Smith) | `argsort(div(p, w))` | 4 | yes | 15/15 | 120/120 |
| T3 | EDD (Jackson) | `argsort(d)` | 2 | yes | 15/15 | 120/120 |
| T4 | sort by distance from an endpoint | `argsort(row(D, argmax(rowsum(D))))` | 6 | yes: the largest row sum is at an end of the line, and the sorted tour costs 2(max−min), a lower bound for any tour | 15/15 | 120/120 |
| T5 | earliest finish, at most one interval covering each start point | `gpack(argsort(b), mul(le(a, col(a)), lt(col(a), b)), 1)` | 13 | yes (earliest-finish greedy; the packing test is exact, since two intervals overlap iff the later start point lies in both) | 15/15 | 120/120 |
| T6 | SPT list scheduling | `listsched(argsort(p), p)` | 4 | yes (SPT is optimal for P‖ΣC) | 15/15 | 120/120 |
| T7 | heaviest first, #{i∈S: d_i ≤ d_k} ≤ d_k for every k | `gpack(argsort(sub(0, w)), le(d, col(d)), d)` | 10 | yes (greedy on the scheduling matroid; checking at every item's deadline is necessary and sufficient) | 15/15 | 120/120 |

In the extended column, every MILP was proven. The worst difference (reference − MILP) was 3e-6, which is HiGHS
tolerance noise.

How the main check works:
- A match requires a proven MILP optimum and |cost − obj| ≤ 1e-4. All costs are integers; HiGHS returned objectives
  such as 17.999999 for 18.
- Every one of the 105 MILPs was proven optimal.
- At n = 6, every MILP optimum also equals exhaustive search (35/35).
- The identical result was obtained under `PYTHONHASHSEED` = 0 and 1. The two seeds assign the attribute names
  differently.
- The 40-seed sweep ran under a random hash seed, which makes a third confirmation.

The negative controls (deliberately wrong rules) failed as expected, so the check is not vacuous. Matches out of 15:

| fam | wrong rule | matches |
|---|---|---|
| T1 | LPT | 0 |
| T2 | sort by w/p | 0 |
| T3 | SPT | 0 |
| T4 | distance from item 0 | 10 (it is right when item 0 happens to be an endpoint) |
| T5 | earliest start | 12 |
| T6 | LPT list scheduling | 0 |
| T7 | lightest first | 0 |

The extended 40-seed sweep is in `extended_sweep.log`. It uses seeds disjoint from the main check, and its results are in the table above.

`ALTERNATIVES` in `dsl.py` keeps two alternative programs:
- T4 via `row(D, 0)`: size 7.
- T5 with coverage computed as a difference of two counts: size 13.

## A defect in `train_families.py` that affects every program using attribute names

`_names()` collects the names in a Python `set` and returns `list(set)`.
- The **set** of names per family is stable.
- Its **order** depends on Python's string-hash randomisation, so *which* name carries *which* role differs between
  processes.
- Observed: with `PYTHONHASHSEED=0`, T2 has p=`iehi` and w=`jxpc`. With `PYTHONHASHSEED=1`, T2 has p=`jxpc` and
  w=`iehi`. T3, T5 and T7 flip the same way. T1, T4 and T6 have only one attribute, so they are unaffected.

Consequences:
- Any program with hardcoded names, any library fragment, or any learned rule that refers to a 2-attribute family is
  silently wrong in about half of all processes.
- My first check run used hardcoded names found in a different process. T2, T5 and T7 failed there
  (`reference_check_v0_hardcoded_names_WRONG.log`).

What I did:
- `dsl.py` rebuilds the role→name map in-process (`role_names()`). It calls the generator's own `_names` with the
  family seed. This uses no instance data and no `_c`.
- It then checks that the reproduced names are exactly the names `F.gen` emits.
- There is deliberately no hardcoded fallback. If `train_families` cannot be imported, or the check fails,
  `import dsl` raises `ImportError`. I tested this failure path. A fallback table would be wrong in about half of all
  processes now, and in every process once `_names` is fixed.

Suggested fix for the coordinator: return `sorted(out)` (or an ordered de-duplicated list) from `_names`, or run every
process with a fixed `PYTHONHASHSEED`. Until then, any discovered fragment should be stored together with the process's
role map, or re-keyed by role.

## Branching (`branching_report()`)

One instance per family, n = 8, seed 12345, pruned. Each cell gives
`#programs of the family's solution type / #programs of all types`.

| fam (type) | s1 | s2 | s3 | s4 | s5 | s6 |
|---|---|---|---|---|---|---|
| T1 Perm | 0/3 | 1/3 | 0/24 | 23/133 | 13/882 | 746/6307 |
| T2 Perm | 0/4 | 2/6 | 0/58 | 56/338 | 46/2806 | 2384/21604 |
| T3 Perm | 0/4 | 2/6 | 0/58 | 56/338 | 46/2806 | 2384/21604 |
| T4 Perm | 0/3 | 0/2 | 1/28 | 3/117 | 45/1115 | 175/6241 |
| T5 Subset | 0/4 | 0/6 | 0/58 | 0/338 | 0/2806 | 16/21604 |
| T6 Machines | 0/3 | 0/3 | 0/24 | 1/133 | 0/882 | 46/6307 |
| T7 Subset | 0/4 | 0/6 | 0/58 | 0/338 | 0/2806 | 16/21604 |

- **Without pruning:** for T2, size 6 has 4308 Perm programs and 35924 programs of all types.
- **`MINIMAL_SET`** (11 primitives, still expresses T1–T7): for T2, size 6 has 1454 / 13090. The full table is in
  `branching_report.log`. That log calls it "minimal set"; it was run with exactly these 11 primitives.
- **Growth:** about ×8 per extra node. For T5, size 7 has 174,114 programs of all types. By that rate, a full
  enumeration to T5's size 13 would be on the order of 10^10–10^11 programs, and T7's size 10 about 10^8–10^9.
- **What this means:** without library fragments, brute-force enumeration can reach T1, T3, T2, T6 and T4 (sizes 2–6),
  but not T7 or T5.
- **With a library:** if the T5 packing matrix is a library leaf, T5 becomes a size-5 program that the enumerator finds.
  This is verified in `selftest.log`.

## Reproduce

```
cd <this folder>
/opt/homebrew/bin/python3 dsl.py sizes       # reference sizes and the role map in use
/opt/homebrew/bin/python3 dsl.py check       # REFERENCE and NEGATIVE vs F.milp (n = 6, 7, 8 × 5 seeds), plus brute force at n = 6
/opt/homebrew/bin/python3 dsl.py branching   # branching table
/opt/homebrew/bin/python3 _selftest.py       # API self-tests (0 errors)
```
