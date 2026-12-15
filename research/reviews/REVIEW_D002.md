# Independent agent review of D002 · 93f747e

**Established as stated** for this finite pilot. Prior art differs from D001 by testing bounded expression search. Prediction of matching replay (.95) hit. PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1, .venv/bin/python, 60 s and 512 MiB RSS guard sampled every 50 ms. No observed overruns. Both rows exited 0 with zero errors or warnings.

## Replay

PASS Toy, -m pytest -p no:cacheprovider -q tests/test_expressions7.py

```
..                                                                       [100%]
2 passed in 0.21s
```

PASS Pilot, -m experiments.d002. Exact 73 lines in scratch/review_d002/replay (SHA256 55a8c547627e97b4e51f7beccc755cabe76b7afd0c0a2dfc9bf52d33fcb060d1). First and last lines follow. All 73 JSON objects equal results/D002/run.jsonl after recursive removal of *_ns.

```
{"setup_ns": 20370000, "sizes": [3, 18, 108, 759]}
{"seed": 9271, "group": 5, "d001": {"program": null, "reason": null, "hits": 0, "status": "abstain", "fit_ns": 3604000, "check_ns": 26000}, "d002": {"program": null, "reason": "no fit", "hits": 0, "status": "abstain", "fit_ns": 29976000, "check_ns": 43000}}
```

Independent scratch/review_d002/check.py (stdlib only, zero errors or warnings) generated all ordered trees without intermediate pruning, used explicit inverse lookup, rebuilt randomized public tables via coordinate-to-symbol indexing and evaluated reversed postfix recursively. Exact initial output (cost, raw trees, newly distinct functions)

```
matched 73
0 3 3
1 30 18
2 570 108
3 13530 759
```

## Attacks

1. PASS Grammar and ties. 888 distinct functions × 5040 = 4,475,520 pairs. Replacing a subtree by a cheaper equivalent preserves all pointwise operations, so a minimum tree has minimum subtrees. Search filters all permutation columns at each cost, decodes with inverse maps, and compares complete tables before choosing a survivor. Single diagonal example triggers disagreement. Every Latin challenge failed independent membership across all 5040 relabelings per table.
2. PASS Leakage. Public lexicographic pair order precedes shuffle. Only JSON of the first 16 triples and empty metadata reach fitting. The group derived from seed affects generation only. This assumes the actual code and RNG, without hostile seed lookup.
3. PASS Baseline. affine7.py unchanged from registration. D001 exact 12/12/0/0/0/0, wrong 0/0/6/3/2/6, remaining 31 abstain. Independent prefix recheck rejects precisely 17 wrong proposals, retaining 24 exact. Filtering a singleton further cannot create another candidate. Wrong rates depend on freezing.
4. PASS Reconstruction. Independent evaluation matches every proposal's suffix hit count and full-table correctness. All 77 exact proposals disagree with cyclic last-cell mutants. Replay would raise on mutant acceptance or certificate disagreement. D002 exact 12/5/12/12/12/0, zero wrong, 19 abstentions. Thus P1–6 hit.
5. PASS Scope. The 36/36 versus 0/36 difference concerns three supplied forms under fresh encodings. It cannot establish extrapolation to new grammars, performance on arbitrary Latin tables, unique private coordinates, or speed.

PASS Additional post-hoc check. All 12 group 4 programs independently evaluated as yx* over all 49 cells. The shift x ↦ x+1 takes xy+x+y to multiplication. Composing with inversion also works. The extra working-tree script failed by direct path once (ModuleNotFoundError for axiom). Use -m scripts.d002_audit from root (zero errors or warnings), final lines

```
D001 rechecked {'exact retained': 24, 'no proposal': 31, 'rejected on prefix': 17}
group 4 maps {(1, 4, 5, 2, 3, 6, 0): 7, (1, 2, 3, 4, 5, 6, 0): 5}
```

Unverified premises include no prior data inspection before registration, statistical independence beyond deterministic replay, and general representativeness of these hand-selected families. No timing inference.
