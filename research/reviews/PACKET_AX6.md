# AX6 independent attacks

1. Derive research/foundations/H1/F006.md from F004/5. Attack truncation,
   continuity, tie handling, induction and shared variables. Expect crossing,
   no continuous scalar locally, sorted disjoint chains. Try a separate tiny DP.
2. `.venv/bin/python -m experiments.ax6` should reproduce results/AX6/run.jsonl.
   Check H2_timing.md against raw records independently including leave-one-out,
   labels and interpretation. Expect seven changed sets, residual includes zero.
3. Check H2E2_pilot.md report against registration and code. Replay
   `python3 -B experiments/h2e2_pilot.py` stdout only. Attack family separation,
   controls, estimand, cost accounting, randomness and interval units.
   Recompute a key result without scorer. Expect T fails, M passes.

Premises: finite exact F004 model, authentic H2-E1 logs, synthetic
families as specified. No claim of biological transfer, priority or causality.
