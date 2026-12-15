# Independent replay · 2026-12-15 · inherited evidence at 525b130

1. H2: read research/preregistrations/H2E1.md §§4–5 including R2.
   `.venv/bin/python -m scripts.h2e1v2_audit` on results/H2E1v2 should
   recover 70 runs, INCONCLUSIVE, REVERSED, P1,2,6,7,8,9 hits.
   Recompute from raw records independently; check for missing pairs,
   selection bias, source changes, ablation sign, and test attribution.
2. HRLR: compare experiments/h3e2_size.py and results/H3E2_size with
   research/preregistrations/H3E2_size.md. Inspect logs (no retraining).
   Expect all three gates pass. Attack matching, test leakage and stop rules.
3. F005: derive research/foundations/H1/F005.md from F004. Check limits,
   uniqueness, omitted prefixes, arithmetic and OR exchange. Independently
   enumerate the tiny witness or calculate by hand. Expect L<U.

Premises: authentic logs, existing training/data pipeline, F004 finite
threshold theorem. Not a hardware replay, novelty check or test of universality.
