# Review packet 003b: E003b, hidden structure, repair probes and guards

**Claims** (in `research/experiment_reports/E003b.md`):

- **D1.** 0 wrong answers. Every Gauss refutation certificate is valid. The probes Ps and Pe preserve semantics: they
  pass the gates in `tests/test_xor_repair.py`, and their planted bugs are caught.
- **D2.** Hardness, measured as X2ref conflicts, is driven by rewiring ρ (Spearman 0.65–0.81). Shortening also
  lowers hardness (0.15× at V = 60, ρ = 1, g = 16); splitting does not.
- **D3.** CMS X1's conflicts rise with the number of shortened groups within hardness bins ≥ 1e3 (Spearman 0.60
  [0.55, 0.66]). At g = 16, X1 is no better than X2. Split groups do not affect X1.
- **D4.** Pseg refutes every instance with 0 conflicts and costs a median of 2.2 ms.
  - CPU ratios against the best CMS configuration are 0.007–0.083 in every stratum, but largely reflect CMS's fixed
    per-call cost: a median of 0.033 s at 0 conflicts.
  - The representational part is limited to shorten g ≥ 8 and mixed g = 16 at h ≥ 1e4. There the ratio stays
    0.008–0.023 after a post hoc 0.025 s subtraction.
- **D5.** In mixed instances, giving CMS the XORs that Ps recovered yields 0 conflicts, because CMS repairs the split
  part itself.
- **D6.** G-applic costs 1.257× the oracle in arithmetic mean and 1.05× in median. Prediction score 6/9.

## Dependency chain

| step | file | claims | replay | expected |
|---|---|---|---|---|
| 1 | `tests/` | probe gates and planted bugs | `.venv/bin/python -m pytest -q` | 48 passed |
| 2 | `axiom/solvers/xor_repair.py` | Ps and Pe sound | read; build your own brute-force check | model sets equal |
| 3 | `axiom/universe/csp.py` (`generate_tseitin_hidden`, `rewire_graph`, `ladder_graph`) | instances UNSAT; shortened groups imply their XOR | your own check on small V | yes |
| 4 | `experiments/e003b_hidden_structure.py analyse` | all numbers | copy `results/E003b/raw_*.jsonl` to scratch, then analyse there | `summary.json` identical, except for bootstrap CI noise if any |
| 5 | `results/E003b/meta_*.json`, registry amendment A1 | data at ff5a9dd, clean; A1 before the data | git log | yes |

## Premises

- CMS 5.18.1 parses native `x` lines correctly. Checked on toys; see `research/probes/e003b_design/probe_output.txt`.
- X2ref, CMS at a different seed with XOR off, is a fair, independent hardness measure.
- Arms composed offline from per-stage measurements equal what a real pipeline would cost.

## Attack points

1. **Fixed-cost confound.** Is the report's split between "fixed per-call cost" and "representational" advantage
   correct and fair? Is 0.025 s a reasonable floor? Would a different method change which strata count as
   representational? For example, compare CMS CPU on the same instance with structure handed over against the
   original, or use conflicts only.
2. **The Ps soundness argument.** It promotes a parity class when every pattern is present or subsumed by a clause
   on a subset of the variables. Any case where this promotes something not implied? Is dropping only exact pattern
   clauses correct when duplicates or other-class clauses exist?
3. **The Pe one-pass rule and reconstruction.** Any unsoundness, for example when a variable occurs twice in one
   clause?
4. **The hardness claims.** Are the bins and the overlap counts computed as described? Is X2ref really independent
   of the compared X2 (same solver, different seed)?
5. **The Q7 interpretation** (CMS repairs split itself). Verify, for example, that X1 needs 0 conflicts on hard
   split instances, and that Psx's input really still contains hidden split groups.
6. **Wording.** Does the report's prose match `summary.json`? Check the prediction scores.
