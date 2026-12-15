# Roadmap

| stage | content | status (2026-12-14) |
|---|---|---|
| AXIOM-001 | Charter, hypotheses (strong/restricted/falsifiable), dependency graph, counterexample audit, prior-art matrix | v0.1 done; prior-art section C not yet searched |
| AXIOM-002 | Universe: generators, renderers, parsers, oracles, verifiers, splits, leakage tests | v0 done for graph traversal and constraint satisfaction (3 encodings each); 4 further families not started |
| — E001 | Harness calibration: does translation give net savings? | done: harness sound; 2-SAT control withdrawn |
| — E001b | Parity positive control (CNF → GF(2)) | done: fires; harness calibrated both ways |
| — E002 | Learned blind route selection (H1-R2) | done, reviewed: saving only from UNSAT parity; learned ≈ static |
| — E003 | Partial translation under corruption (H1-R3) | done, reviewed: pays only at one defect; learned selector misroutes on refusals |
| — E003b | Hidden structure, repair probes, guards; corruption and hardness measured separately | done, reviewed: probes restore XOR applicability where CMS loses it; repairs compose; guards not exercised |
| AXIOM-003 | Baselines: symbolic (done for 2 families), learned algorithm selection (E002–E004), small neural (transformer, GNN) | in progress |
| AXIOM-004 | HRLR v0 (H3-E1, smallest prototype) | design in `research/PROGRAM_002.md`; no longer blocked on H1 (PI); needs PyTorch (owner's yes) |
| AXIOM-005 | Adaptive structure (H2-E1: pruning, growth, abstraction reuse) | design in `research/PROGRAM_002.md`; independent of H1 |
| AXIOM-006 | Unified evaluation | not started |
| AXIOM-007 | LLM integration | only if 004–006 warrant it |
| AXIOM-008 | Recursive meta-optimisation | only after 004–006; read `~/rsi-harness` first |

## Next executable steps (in order)

The ranked work order with gates and kill criteria is in `HANDOFF.md` §6, and the PI's program is in
`research/PROGRAM_002.md`:

1. **E004: refusal-aware representation selection,** on a distribution where guards can be wrong: SAT instances,
   unrecoverable decoys, size caps. Deterministic guards are compared before learned models.
2. **E005: substantially different families:** GF(2)/Z linear algebra, flows and matchings, permutation groups,
   modular arithmetic, intervals. Each needs one exact beneficial translation and a verifier.
3. **E006: transfer** of selection and composition across families.
4. **In parallel, independent of H1:**
   - H2-E1: pruning, growth and abstraction reuse;
   - H3-E1: the smallest HRLR prototype.
5. **Unknown-encoding test:** discovery rather than dispatch.
