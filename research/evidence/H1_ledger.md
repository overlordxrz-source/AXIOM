# Evidence ledger — H1 (Universal Optimality)

Verdict scale: SUPPORTED WITHIN SCOPE · REVISE · INCONCLUSIVE · CONTRADICTED · FALSIFIED WITHIN SCOPE.
Entries are append-only. A withdrawn entry stays, marked WITHDRAWN with the reason.

| date | form | source | claim tag | verdict | note |
|---|---|---|---|---|---|
| 2026-12-14 | H1-S | `research/counterexamples/audit_001.md` items 1, 2, 4, 5 | PROVED (standard results; some citations UNVERIFIED) | FALSIFIED as stated (undecidable classes); equivalent-or-stronger than P = NP under the uniform reading; empty under the per-instance reading | Kept only as motivation |
| 2026-12-14 | H1-S | Hutter 2002 (arXiv:cs/0206022, verified) | PROVED (by Hutter) | — | A universal-optimality theorem with huge additive constants already exists; AXIOM cannot claim novelty for existence |
| 2026-12-14 | H1-R1 control | E001 (`results/E001/`, report `research/experiment_reports/E001.md`) | MEASURED | — (harness calibration) | 2-SAT→SCC never beat DPLL on random 2-CNF up to n = 4096 (A1/A0 ≈ 1.45 SAT, ≈ 2.0 UNSAT; oracle never selects translation). Positive-control framing WITHDRAWN in HYPOTHESES.md. |
| 2026-12-14 | H1 (general) | E001 | MEASURED, within scope | — | Translation into an explicit structure loses when the direct solver already exploits that structure implicitly (unit propagation = implicit implication-graph walk with early stopping). |
| 2026-12-14 | H1-R2 | E001 arms A3/A3s | MEASURED | INCONCLUSIVE | Untestable on the E001 library: no route beats direct on its distribution. Blind walk overhead with shared parse is ≤ 6% (graph_shortest), but "applicable" ≠ "beneficial": the first-applicable walk takes the harmful hop→SAT route and costs 1.8–4.3× direct. |
| 2026-12-14 | H1 negative control | E001 graph_hops | MEASURED | — | k-hop reachability → SAT costs 1.7× (n = 8) to 4.3× (n = 512) direct BFS, CIs exclude 1; ex-parse 4× to 16×. |
| 2026-12-14 | H1-R1 control | E001b (`results/E001b/`, report `research/experiment_reports/E001b.md`) | MEASURED | SUPPORTED WITHIN SCOPE (as a known fact reproduced) | CNF → GF(2) on UNSAT Tseitin formulas, all costs charged: 0.79× direct at V = 4, 0.0027× at V = 26, ≤ 0.00085× at V ≥ 30 (direct censored, upper bounds). Harness positive control fires. |
| 2026-12-14 | H1 (general) | E001b tseitin_even | MEASURED, within scope | — | The same translation costs 1.06–1.15× direct on *satisfiable* parity formulas: the benefit depends on the instance (here, on satisfiability), not only on the problem's structure. A selector must predict instance hardness, not just recognise structure. |
| 2026-12-14 | H1 (general) | E001b tseitin_broken | MEASURED | — | Deleting one clause makes exact structure recognition refuse the whole instance (264/264). Exact mappings are brittle; approximate/partial mappings are an open question (relevant to H3 Module 4). |
