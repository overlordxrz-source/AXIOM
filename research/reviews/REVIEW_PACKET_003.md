# Review packet 003: E003, partial structural translation under controlled corruption

**Claims under review** (in `research/experiment_reports/E003.md`):

- **C1.** Zero wrong answers across all routes and CryptoMiniSat (CMS) configurations. Exact partial XOR recovery
  never promotes an incomplete group, and the planted promotion bug is caught.
- **C2.** On odd-charge Tseitin with exactly one corrupted group (flip or xswap), R3c costs about 0.016× / 0.010× of
  R0. R0 is DPLL without clause learning. The comparison is pooled over V, and its CI excludes 1 under ops, ops
  ex-parse and CPU. Complete translation (R1) refuses there, so it costs ≈ 1.01×.
- **C3.** On remainder-odd instances, R2 and R3b cost 0.002–0.013× R0.
- **C4.** At g ≥ 2 the advantage is not significant, and at g ≥ 4 partial routes cost 1.1–4×. Without the hard
  strata, R4 costs 1.67× R0 and the oracle 0.886×.
- **C5.** The learned selector (raw-cost target, primary) costs 5.0× [4.2, 5.7] the best static choice (always R3b)
  on held-out levels, and 4.97× with free features.
- **C6.** CMS without XOR (X2) needs 0 conflicts on every corrupted instance. X1 with defaults skips Gauss on many
  intact instances; X1f does not.
- **C7.** Prediction scores 5/10 (table in the report).

## Dependency chain

| step | file | claims | replay | expected |
|---|---|---|---|---|
| 1 | `tests/` | equivalence gate, planted-bug negative control, leakage | `.venv/bin/python -m pytest -q` | 42 passed |
| 2 | `axiom/solvers/xor_partial.py` | promotes only complete parity classes | read the code; run a brute-force check of your own on small n | model sets equal |
| 3 | `experiments/e003_partial_translation.py analyse` | all numbers | copy `results/E003/raw_*.jsonl` to scratch, then `analyse --config configs/e003.json --out <scratch>` | summary.json identical to `results/E003/summary.json` |
| 4 | `results/E003/meta_*.json` | data from commit b2dbb8b, clean tree | read | `dirty: false` |
| 5 | `experiments/registry.json` (E003 amendments A1, A2) | which choices were made after the pilot | `git log` / `git show b2dbb8b` | A2 precedes the confirmatory data |

## Premises not proved here

- The ops unit is a fair cost model across Python routes: one primitive memory touch.
- R0 is a reasonable "direct" baseline: it has no clause learning, by design.
- The arms are composed offline from per-route measurements. In particular, R1, R2 and R3c fall back to R0 by
  adding R0's measured cost to the refusal cost.
- Ground truth: SAT by an exact model check; UNSAT by CMS X2, an independent external solver.

## Attack points

1. **Composition arithmetic.** Is the fallback cost (refusal plus R0) added correctly? Is any stage cost
   double-counted or dropped? Is R3c's decomposition cost charged when it refuses?
2. **R4 thresholds.** These were frozen on pilot data after a bug fix in the residual-fraction formula. Was that
   rule applied as stated, and is R4's reported performance on test leaking any test information?
3. **Learned stage.** The raw-cost target was chosen after the pilot. Is the train/held-out split by level correct,
   and are held-out levels that coincide with train levels excluded? Is "best static" chosen on train only? Are
   features charged?
4. **The g = 1 effect** may be driven by a few censored R0 runs (7 censored R0 runs at g = 1). How large is the
   effect if censored runs are excluded or the budget is changed?
5. **Correctness.** Can an R3c "UNSAT" ever come from a cap or projection error? Check the reconcile step and the
   UNSAT certificate path. Recheck several UNSAT answers yourself with an independent brute force, or a different
   method, on small V.
6. **Wording.** Do the report's prose claims match summary.json (strata CIs, pooled ratios, scores)?
