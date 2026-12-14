# AXIOM research update 001 (2026-12-14)

## What was established

- **A trustworthy measurement harness**, now calibrated in both directions:
  - **Problems and encodings.** It generates problems with known hidden structure, renders each in three surface
    "languages" with randomised vocabulary, and solves them by direct or translated routes.
  - **Cost.** Every stage is charged: parsing, recognising structure, encoding, solving, decoding, self-checking.
  - **Checking.** Answers are checked by independent verifiers that use different algorithms.
  - **Status.** Reviewed by an independent agent (REVIEW_001). Every caveat it raised was acted on. The
    resulting corrections (r2 accounting) were checked by a follow-up review (REVIEW_001b). One caveat is open:
    CDCL is unmeasured.
- **Positive control (reviewed, robust).** Reading unsatisfiable parity (Tseitin) formulas as linear equations over
  GF(2) instead of as clauses costs 0.30× the direct solver at 10 vertices. At 26 vertices it costs 0.0034×. At
  ≥ 30 vertices it is ≤ 0.0014×, and these are upper bounds because the direct solver hits its budget.
- **Negative control (reviewed, robust).** Translating k-step reachability into SAT costs 3–14× the direct BFS,
  growing with size.

## What was implemented

- Charter, hypotheses (strong / restricted / falsifiable forms), dependency graph, counterexample audit.
- Prior-art matrix: 15 entries verified against primary pages, 14 not verified (publisher walls).
- `axiom/` package: graph-traversal, constraint-satisfaction and parity generators; renderers and parsers;
  solvers (DPLL, SCC, GF(2), Dijkstra, BFS); translations, including deliberately invalid "sham" mappings;
  oracle verifiers with certificates.
- 34 tests: solvers against brute force, verifier negative controls, structural equivalence by isomorphism,
  commuting-square mapping checks, leakage guards. Two planted bugs were each caught.
- Preregistered experiment registry. Experiments E001, E001b and their correction reruns (r2).

## Actual measured results (complete accounting, r2)

| comparison | result |
|---|---|
| parity UNSAT: GF(2) vs DPLL | 0.73× (V=4), 0.30× (V=10), 0.036× (V=18), 0.0034× (V=26), ≤0.0014× (V≥30) |
| parity SAT | 0.95×–1.24×: no robust direction |
| 2-SAT: SCC vs DPLL | α=1.0 (mostly SAT): 0.81–1.24×, no robust direction (the sign is set by whether DPLL's variable sort is charged). α=1.5 UNSAT: DPLL robustly cheaper (1.06–2.0×). |
| k-hop reachability → SAT | 3.3× (n=8) → 13.7× (n=512): harmful |
| blind library walk, shared parse, when nothing applies | ≤ 6% overhead; but it takes harmful routes whenever they apply |

Prediction record: E001 4/8 hits; E001b 4/5; reruns 1/2.

## What remains unproven

- H1-R2 (blind route selection pays for itself): **not tested.** Every saving so far uses hand-built recognisers
  for known encodings, so it is dispatch, not discovery.
- H2 (structural self-organisation) and H3 (HRLR): **no evidence.** No neural model has been trained.
- The Tseitin lower bound and its application to CDCL are cited from secondary sources only; CDCL was not measured.

## Which hypothesis each result bears on

All results bear on H1 only. The parity result is a reproduced known fact (H1-R1), not a discovery. The XOR+Gauss
technique already exists in CryptoMiniSat.

## Strongest counterargument

The structure was put into the universe by construction, and the recogniser that finds it was written by someone
who knew it was there. Everything measured so far shows that a *known* translation pays when it applies. Nothing yet
shows that a system can *find* such translations, nor that the savings survive outside a universe built to contain
them (No Free Lunch). The large saving also lives only on part of the distribution (unsatisfiable parity). Elsewhere,
the ratios have been too close to 1 to survive accounting choices.

## Next executable step

E002: a learned route selector using surface-only features, trained on a train split and tested on held-out
encodings and larger sizes. Preregister a regret bound against the oracle arm. Use count-preserving broken twins
(`broken_mode="flip"`), so the clause count cannot give away the answer.
