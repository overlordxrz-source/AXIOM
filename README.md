# Project AXIOM

Controlled experiments on whether one principle connects efficient problem-solving (H1), the self-organisation of
intelligence (H2) and a relational latent-reasoning architecture (H3). The program is built so each hypothesis can
fail on its own. Start with `HANDOFF.md` for the live state.

| file | what |
|---|---|
| [H1 foundations](research/foundations/H1/README.md) | mathematical conjecture, proofs, counterexamples and boundaries |
| `HANDOFF.md` | live state, next steps, how to continue |
| `RESEARCH_CHARTER.md` | definitions (problem tuple, routes, cost model, optimality levels), evidence rules |
| `HYPOTHESES.md` | H1/H2/H3 in strong, restricted and falsifiable forms; independence table |
| `research/foundations/dependency_graph.md` | hypothesis dependency graph and critical path |
| `research/counterexamples/audit_001.md` | adversarial audit (P vs NP, NFL, Blum, Levin/Hutter, …) |
| `research/literature/prior_art_matrix.md` | verified / unverified prior art; novelty position |
| `research/evidence/H{1,2,3}_ledger.md` | separate evidence ledgers |
| `experiments/registry.json` | preregistered experiments, scoring, verdicts |
| `research/experiment_reports/` | one report per experiment |
| `axiom/` | universe (generators, renderers, parsers), solvers, transformations, routes, verifiers |
| `results/` | committed evidence (never overwritten; reruns go to `scratch/`) |

## Quick start

```bash
uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -e '.[dev]'
.venv/bin/python -m pytest -q
.venv/bin/python experiments/e001_translation_savings.py --config configs/e001.json --out scratch/E001_rerun
```

Everything runs on CPU in seconds to minutes (Apple M5, 16 GB; see `results/hardware.json`).
