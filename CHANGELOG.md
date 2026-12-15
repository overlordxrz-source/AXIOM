# Changelog

## 0.3.0 — 2026-12-14
- **E003** (partial translation under controlled corruption, H1-R3):
  - preregistration, pilot, amendment A2, confirmatory run;
  - report and REVIEW_003 (established with caveats), with corrections on the record.
- **E003b** (hidden structure, repair probes, guards):
  - `axiom/solvers/xor_repair.py`, with gates and planted bugs;
  - `generate_tseitin_hidden` (rewired ladder);
  - CMS native XOR input;
  - design probe, preregistration, amendment A1, pilot, confirmatory run;
  - report and REVIEW_003b (established with caveats), and a committed post hoc script.
- Observations O1–O3 recorded. Prior-art additions: SATzilla balance features, CMS Gauss–Jordan proofs.
- `research/PROGRAM_002.md`: the PI's program after E003b (E004, E005, E006, H2-E1, H3-E1).

## 0.2.0 — 2026-12-14
- PI input recorded: Hutter 2002 qualified (restricted asymptotic optimality); H1-R3 compositional representation
  proposed (untested).
- E002 (learned blind route selection, H1-R2): `axiom/selection/` (features, regression tree), harness, pilot,
  post-pilot amendments, confirmatory run, report, REVIEW_002 (established with caveats), corrections on the record.
- E003 (partial translation under controlled corruption) preregistered: `research/preregistrations/E003.md`.

## 0.1.0 — 2026-12-14
- AXIOM-001: `RESEARCH_CHARTER.md`, `HYPOTHESES.md`, `research/foundations/dependency_graph.md`,
  `research/counterexamples/audit_001.md`, `research/literature/prior_art_matrix.md`, evidence ledgers.
- AXIOM-002 v0: `axiom/` package — graph and CSP generators, 3 surface encodings each, parsers, routes, cost ledger,
  oracle verifiers; 28 tests (solvers vs brute force, verifier controls, structural equivalence, mapping validity,
  leakage).
- E001 preregistered, amended before main run (documented in registry), run, scored: harness sound, 2-SAT positive
  control withdrawn.
- E001b (Tseitin parity, CNF → GF(2)) preregistered, run, scored: positive control fires.
- `HANDOFF.md` (live state), review packet 001.
