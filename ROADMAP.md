# Roadmap

| stage | content | status (2026-12-14) |
|---|---|---|
| AXIOM-001 | Charter, hypotheses (strong/restricted/falsifiable), dependency graph, counterexample audit, prior-art matrix | v0.1 done; prior-art section C not yet searched |
| AXIOM-002 | Universe: generators, renderers, parsers, oracles, verifiers, splits, leakage tests | v0 done for graph traversal and constraint satisfaction (3 encodings each); 4 further families not started |
| — E001 | Harness calibration: does translation give net savings? | done: harness sound; 2-SAT control withdrawn |
| — E001b | Parity positive control (CNF → GF(2)) | done: fires; harness calibrated both ways |
| AXIOM-003 | Baselines: symbolic (done for 2 families), learned algorithm selection, small neural (transformer, GNN) | next |
| AXIOM-004 | HRLR v0 | not started (blocked on 003) |
| AXIOM-005 | Adaptive structure (H2) | not started |
| AXIOM-006 | Unified evaluation | not started |
| AXIOM-007 | LLM integration | only if 004–006 warrant it |
| AXIOM-008 | Recursive meta-optimisation | only after 004–006; read `~/rsi-harness` first |

## Next executable steps (in order)

See `HANDOFF.md` §6 for the ranked work order with gates and kill criteria. Summary:

1. **E002: learned route selection under blind conditions (H1-R2).** Replace the first-applicable blind walk by a
   cost model trained on a *train* split (features computable from the surface text only), evaluated on held-out
   encodings and larger n. Success: regret vs the oracle arm below a preregistered bound while never losing to direct
   by more than the recognition overhead.
2. **Unknown-encoding test.** Add a 4th encoding per family that no parser knows; measure how many observations a
   learner needs to induce a parser/mapping (few-shot structure identification). This is the first point where
   "discovery" rather than "dispatch" is measured.
3. Add families: conservation (flows), symmetry (permutation groups), so that cross-family translations other than
   2-SAT→SCC exist (e.g. bipartite matching ↔ max-flow).
