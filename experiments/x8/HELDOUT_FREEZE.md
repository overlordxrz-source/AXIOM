# X8 held-out freeze (2026-12-19)

Written blind to dsl.py by a second agent; its declared files: SPEC.md, specialists.py, train_families.py (see heldout/NOTES.md). Written after the DSL freeze (FREEZE.md, stamped 04:26:30 GMT).

**Disguised-copy finding (writer's report, to be confirmed in the gate):** the training rule greedy_add(p, ascending) solves H3 (1||sum U_j, subset representation) on 2000/2000 instances. Under X8_DESIGN's criterion, H3 is therefore NOT held out. It stays in the record as a disguised copy; its representation is not changed after the fact.
**Departure:** H2–H6 MILP objectives are rounded to integers (HiGHS float noise); validated only at n <= 8. Training MILPs are not rounded.

```
713ad31b83fdabd5dc0cc1de2a49080c3d84813b2876ce99cbf8768962d15499  experiments/x8/heldout/heldout_families.py
42bd6dc83f50dac51687ea81c0f40b740651437bdbddf07699e11418f89e6eef  experiments/x8/heldout/specialists_full.py
1c574f881c04e6a93d04e5f5b64c6e99d9e95845f6caa9c0f7d127d8f7e588c4  experiments/x8/heldout/check_heldout.py
```
