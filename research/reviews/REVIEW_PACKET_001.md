# Review packet 001: AXIOM-002 harness, E001 and E001b

## Claims under review (exact scope)

1. **Harness soundness.** In the AXIOM universe v0 (graph-traversal and CNF families, 3 surface encodings each), the
   routes in `axiom/baselines/routes.py` give answers that independent oracle verifiers (`axiom/verifiers/oracle.py`)
   accept. Blind routes cannot read canonical structure. Op counts are deterministic.
2. **E001.** On random 2-CNF (α = 1.0 and 1.5, n ≤ 4096), translating to an implication graph + SCC never costs less
   than direct DPLL (A1/A0 ≈ 1.45 SAT, ≈ 2.0 UNSAT in counted ops). Translating k-hop reachability into SAT costs
   1.7–4.3× direct BFS. The 2-SAT "positive control" is withdrawn as mis-specified.
   *(Revised after review: under complete per-op accounting the 2-SAT direction is not robust, 0.8–1.4×; see the
   E001 addendum.)*
3. **E001b.** *(Scope corrected after review: UNSAT only.)* On Tseitin parity formulas over random cubic graphs, the CNF → GF(2) route (XOR recovery + Gaussian
   elimination) costs less than direct DPLL, by a factor that grows with V. See `research/experiment_reports/E001b.md`
   for the exact registered predictions and their scoring.

## Dependency chain

| step | file | claim | replay command | expected |
|---|---|---|---|---|
| 1 | `tests/` | solvers match brute force / Bellman–Ford; verifiers reject planted errors; renderings parse to isomorphic structures; no canonical leakage | `.venv/bin/python -m pytest -q` | `33 passed` |
| 2 | `experiments/e001_translation_savings.py` | E001 numbers | `.venv/bin/python experiments/e001_translation_savings.py --config configs/e001.json --out <scratch>/E001` | `summary.json` matching `results/E001/summary.json` in op ratios (ops are deterministic; CPU-ns will differ) |
| 3 | `experiments/e001b_parity_control.py` | E001b numbers | `.venv/bin/python experiments/e001b_parity_control.py --config configs/e001b.json --out <scratch>/E001b` | op ratios matching `results/E001b/summary.json` (takes several minutes) |
| 4 | `experiments/registry.json` | predictions were registered before the main runs | `git log --format='%h %ad %s' -- experiments/registry.json results/` | registration commits precede result commits |

## Premises not proved here

- Ops (one primitive memory touch) are a fair common unit across DPLL, SCC, Gaussian elimination and BFS.
  Gaussian elimination is charged per 64-bit word per row XOR.
- The direct DPLL (watched literals, static branching, no clause learning) is a reasonable "generic direct solver".
- Tseitin formulas on random cubic graphs are hard for resolution, and so for DPLL/CDCL (cited, primary source not read).
- 24 instances per cell are enough for the reported CIs (bootstrap over instances, geometric mean).

## Attack points

1. **Leakage.** Can any route or parser read canonical data or generator metadata? The parity route's recognition
   relies on clause grouping. Is there any surface cue (clause order, naming) that hands it the structure for free?
2. **Cost accounting.** Is any stage of a translated route left uncharged (e.g. XOR recovery, certificate
   extraction, the reverse graph in SCC)? Is DPLL charged fairly (decision scanning, watch-list visits)? Is
   `ceil((n+1)/64)` per row XOR an undercount for Gaussian elimination?
3. **Verifier independence.** Do the oracle verifiers share code or logic with the routes in a way that could make a
   wrong answer pass? Check `_check_xor_certificate`'s polarity-flip arithmetic (`s_i = x_i ⊕ flip_i`) independently.
4. **Censoring.** At large V the direct DPLL hits its 5e6-op budget. Is censoring handled so that it cannot
   *exaggerate* the translation's advantage? (Claimed: censored A0 is a lower bound, so A1/A0 is an upper bound.)
5. **E001 interpretation.** Is "unit propagation already walks the implication graph" the right explanation for
   the 2-SAT result, or is there a bug in the SCC route's cost (e.g. double-charged encode)? Recompute one instance's
   costs by hand or with your own counter.
6. **Selective reporting.** Do the reports and ledgers claim more than the summaries show? Do any registered
   predictions get re-scored generously?
