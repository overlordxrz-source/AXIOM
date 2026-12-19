# X8 DSL freeze (2026-12-19), before any held-out generator exists

Designed blind by an independent agent that saw only SPEC.md and train_families.py (its declared file list is in dsl_frozen/DESIGN_NOTES.md).
Disclosure from the designer: the harness put the owner's global working rules and short excerpts of the owner's messages into its context. Those mention Smith's rule (T2) but no held-out family.
The designer found a defect in train_families._names: list(set) order depended on PYTHONHASHSEED. It is fixed (sorted). The reference check reran: 105/105 matches under PYTHONHASHSEED 0 and 1, identical outputs (results/X8/controls/).
The held-out generators will be written by a second agent that must not open dsl.py.

```
b83654a703bdd3614e52108712b7eca2339196c1b55b4d6c5f924ee38c207ed7  experiments/x8/dsl.py
503faeda4ac0b7af7000dc32bb689f922ad3bdc5559d29478c9b77dafa56a6cb  experiments/x8/train_families.py
4614e7b04e908196ef9e1a612115a9ba57694fe091065b294700a503ce11ba14  experiments/x8/specialists.py
```
