# AXIOM handoff — live (2026-12-14)

This is the single live handoff. It supersedes nothing (first session).

## 1. Read first

1. `HYPOTHESES.md`: what H1, H2, H3 mean in falsifiable form, and the withdrawn 2-SAT control.
2. `research/experiment_reports/E001.md` and `E001b.md`: the only measurements so far.
3. `experiments/registry.json`: preregistrations, amendments, scoring, verdicts.
4. `research/reviews/REVIEW_001.md`: the independent review of the above; acted on (see addenda in the reports).

## 2. Status in ten lines

- AXIOM-001 (foundations) v0.1 is done. AXIOM-002 (universe) v0 is done for 2 of 6 families: graph traversal and
  constraint satisfaction, with 3 surface encodings each, plus Tseitin parity.
- The measurement harness is calibrated both ways. A harmful translation is measured as harmful (E001: hops→SAT
  costs 1.7–4.3× direct). A beneficial one is measured as beneficial (E001b: CNF→GF(2) on unsatisfiable parity
  formulas costs 0.73× direct at V=4 and ≤ 1/700 at V ≥ 30 under complete accounting; r2: 1/990 at V=30, 1/720 at
  V=40, upper bounds because DPLL is censored).
- The first positive control (2-SAT→SCC) was mis-specified and is **withdrawn**. DPLL's unit propagation already
  walks the implication graph. Under complete accounting: no robust direction at α = 1.0; DPLL robustly cheaper on
  unsatisfiable 2-SAT at α = 1.5 (E001-r2, REVIEW_001b).
- REVIEW_001 (independent agent) is done: harness and E001b-UNSAT are established with caveats, and all caveats
  have been acted on except one: CDCL is still unmeasured. Acted on: complete per-op accounting reruns
  `results/*_r2/`, wording corrections, Tseitin leakage test, count-preserving broken twin. REVIEW_001b verified
  the r2 counts.
- H1-S (universal optimality, unrestricted): false or ill-posed (audit). H1-R2 (blind route selection pays for
  itself): **not yet tested**, and it is the next experiment.
- H2 and H3: **no evidence of any kind yet.** No neural model has been trained.
- Honest odds: that H1-R2 holds *in this universe with a learned cost model*, about 0.6 (the parity case shows that
  big savings exist and are cheap to recognise). That this says anything beyond the universe: low until families
  and unknown encodings are added.

## 3. What is established (evidence tag, file)

| item | tag | where |
|---|---|---|
| Solvers agree with brute force / Bellman–Ford / independent oracles on small cases | computed exactly (tests) | `tests/test_solvers.py`, `tests/test_parity_route.py` |
| Verifiers reject planted errors (suboptimal path, non-edge, flipped assignment, forged/tampered certificates) | tests + mutation checks (2 planted bugs caught) | `tests/test_verifiers.py` |
| Blind routes and parsers cannot read canonical data (AST check), blind payload holds only id + text | tests | `tests/test_leakage.py` |
| E001 negative control (hops→SAT harmful, 1.7–4.3× r1, 3–14× r2) | measured; r1 reviewed; harmful under both accountings | `results/E001/`, `results/E001_r2/` |
| E001 2-SAT α=1.0: no robust direction (0.81–1.24×; sign set by the DPLL sort charge) · α=1.5 UNSAT: DPLL robustly cheaper (1.06–2.0×) | measured; reviewed (REVIEW_001b) | `results/E001_r2/` |
| E001b UNSAT parity vs DPLL **without clause learning**: translation 0.30× (V=10) → ≤0.0014× (V≥30), all costs charged | measured; reviewed (REVIEW_001, REVIEW_001b) | `results/E001b_r2/` |
| E001b SAT parity: **no robust direction** | measured; reviewed (REVIEW_001, REVIEW_001b) | `results/E001b_r2/` |
| `results/E001/`, `results/E001b/` | original runs (incomplete per-op accounting); kept as evidence, superseded for cost ratios by `_r2` | — |
| Resolution lower bound for Tseitin | **cited, primary source NOT read** | prior-art matrix §B |

## 4. Key facts worth not rediscovering

- **A translation's value is relative to what the direct solver already exploits implicitly** (E001). Check
  that before choosing a positive control.
- **Benefit is per instance, not per problem type** (E001b): parity UNSAT gives a huge saving; parity SAT has no
  robust direction. *Hypothesis for E002:* a selector must predict hardness, not only recognise structure.
- **Exact recognition is brittle**: one deleted clause makes the parity route refuse (E001b broken twins).
- Parse cost dominates op counts and is identical across routes. Report the ex-parse ratio as well.
- The blind walk must share parsing (arm A3s); arm A3 re-parses per route and roughly doubles the cost.
- Censored direct runs make A1/A0 an upper bound. Never let censoring exaggerate a saving.
- Op unit = one primitive memory touch; GF(2) row XOR = one op per 64-bit word. CPU time is the cross-check.

## 5. Toolbox

| script | does | usage |
|---|---|---|
| `experiments/e001_translation_savings.py` | E001 harness: generate, run all routes/arms, verify, analyse | `.venv/bin/python experiments/e001_translation_savings.py --config configs/e001.json --out scratch/X` |
| `experiments/e001b_parity_control.py` | E001b, reuses E001 harness functions | same pattern with `configs/e001b.json` |
| `scripts/e001_tables.py`, `scripts/e001b_tables.py` | markdown tables from a summary.json | `.venv/bin/python scripts/e001b_tables.py results/E001b/summary.json` |
| `axiom/baselines/routes.py` | all routes (direct, 2sat_scc, xor_gauss, hops_sat, shams); `ROUTES[name](text, Ledger())` | see module docstring |
| `axiom/verifiers/oracle.py` | `verify(rendering, answer)` → Verdict(correct, status, reason) | evaluation only, never charged |

## 6. Work order (ranked)

1. ~~Act on REVIEW_001~~ (done 2026-12-14). Follow-up REVIEW_001b done and acted on. Remaining reviewer notes: array allocations are uncharged on both routes;
   the sort charge is a formula (an upper bound, favourable to translation); r2 CPU includes counter overhead. Unreviewed premise still open: CDCL was not measured, and the
   Urquhart / Ben-Sasson–Wigderson primary sources were not read.
2. **E002: learned blind route selection (H1-R2).**
   - *Why:* it is the first test of the actual hypothesis rather than of the harness.
   - *First step:* features computable from surface text only (clause-width histogram, variable-occurrence
     statistics, a "clause groups over the same variable set" count, question kind). Train a cost-regression or
     classification selector on a *train* split; evaluate on held-out encodings and larger sizes. Include parity
     SAT/UNSAT, 2-SAT, mixed, graph kinds.
   - *Gate:* preregister a regret bound vs oracle A2 and a "never worse than direct by more than recognition overhead"
     criterion, after a pilot on separate seeds.
   - *Kill:* if the selector cannot beat "always direct" on the pooled distribution with CIs, H1-R2 is CONTRADICTED
     within scope for this library.
3. **Unknown-encoding test.** A 4th encoding per family that no parser knows. How many examples does a learner need
   to induce the mapping? This is the first test of *discovery* rather than *dispatch*, and it is where H3 starts
   to be testable.
4. **Partial translation.** Solve the XOR part by Gaussian elimination and hand the rest to DPLL, on the broken
   twins. Tests whether approximate mappings keep most of the saving.
5. **More families** (conservation/flows, symmetry/permutations, optimisation/assignment), so that more than one
   beneficial cross-family translation exists (e.g. bipartite matching ↔ max-flow).
6. **Prior-art section C** (not yet searched): neural SAT/algorithm selection, analogy systems, causal
   interpretability, 2025–26 latent-reasoning work. Required before any novelty claim.

**Parked:** AXIOM-004 (HRLR v0) until E002 and the unknown-encoding test exist; AXIOM-005 (H2) until neural
baselines B0–B3 exist; AXIOM-007/008 until 004–006 give evidence. Read `~/rsi-harness` before starting AXIOM-008.

## 7. Traps (already happened here)

- Choosing a "textbook" positive control without checking what the direct solver already does (E001).
- Logic encoding omitted symbols that appear in no clause, which made assignments look incomplete (fixed; it now
  declares all symbols).
- The leakage test checked "seed not in text" with seeds 0–14, which collide with weights. It now uses 63-bit seeds.
- `results/*/` refuse overwrite by design; reruns must go to `scratch/`.
- Incomplete per-op charging flipped the 2-SAT conclusion (REVIEW_001). Charge every op site, and treat ratios
  near 1 as non-directional unless they are robust across accounting variants and CPU time (charter robustness rule).
- The "delete" broken twin always has 3 mod 4 clauses, a surface shortcut. Use `broken_mode="flip"` in E002.

## 8. Standing rules

Predict before running (registry first, commit, then run). Positive *and* negative controls. Independent review
before a result enters the ledgers as established. Nothing leaves the machine unless the owner asks. At most 2 heavy
jobs; this work so far needs none (everything runs in seconds to minutes on CPU).
