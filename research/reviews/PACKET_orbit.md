# Independent results review · H3-E2 structural factorial

Read research/preregistrations/AX6.md and research/reviews/DESIGN_orbit.md.
Run `.venv/bin/python -m scripts.orbit_score` only, no training. Expect
36 paired records from revision 98eb592, not an assumed direction.
Use results/H3E2_orbit and independent arithmetic to check all predictions,
domain differences, pairing, runtime balance, floor gate and interaction
sign. Verify grid and resources, provenance, structural separation, gradient
gates and whether claims can go beyond a diagnostic. Missing-cell and
changed-batch controls should reject. Distinguish identical operation
budgets from equal wall time and independent orbits from independent rows.
Assume authentic logs; no hardware replay or general architecture verdict.
