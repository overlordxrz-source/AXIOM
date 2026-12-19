# Freeze record: blind formats and rules for x10 (2026-12-19)

## What was written

- `blind.py` (numpy only), SHA-256
  `75529fb1951da5b861f6a230ea29d9ebb4351ee80e863a720c2b0df808edcd98`
  - FORMATS (8): ringdown, spot_image, epidemic_counts, leaf_outline, impedance_sweep, contact_distances,
    neuron_rates, ledger_digits
  - RULES (10): atc, mitten_lags, pandora, improvement_per_cost, patch_rate, weibull_hazard, real_option,
    scarcest_factor, meld, search_effort
- `check_blind.py`, SHA-256 `cf31fb14f806543c7fc629bcc88ea4b15a7972267eb835f321e5c09aca69ebb2`
- `check_blind.txt`, SHA-256 `679739047416f3b28fea44179094de0b2cc1439636c810c1706ade9ee6222148`

## Results

Final run: 134 checks, 0 failed. All eight negative controls (3 formats, 4 rules, 1 duplicate rule) were rejected
for the intended reason, and the small-expression search found its planted four-leaf rule.
Extra run, not in `check_blind.txt`: instance seeds 1000-1019 for every format, never used while designing, same
decoders. All 160 instances reached R2 >= 0.98 on each of u, v, w (lowest 0.9862).

This was the second run. The first had 4 failures, which were fixed by changing `blind.py`, not the thresholds:
epidemic_counts exceeded 1e3 (population reduced); leaf_outline was too close to affine (wider tilt range);
contact_distances had too many single-attribute channels (more side groups, different choice of distances);
improvement_per_cost had a numerically flat corner (minimum uncertainty raised). Between the runs the checker was also
tightened: each negative control must fail a named test, and the strongest attribute must vary between instances.

## Limits

- Thresholds the request did not fix are mine: "not affine" = median channel affine R2 < 0.9; "not single-attribute" =
  at least half of the channels respond to two or more attributes; "not a small expression" = best order agreement
  < 0.98 over the 421,782 expressions searched, on 3,000 pairs.
- No rule is exactly a small expression, but some are close to one in order: improvement_per_cost 0.977,
  real_option 0.971, patch_rate 0.962, pandora 0.960. The others are 0.947 or less. A learner with a good small formula
  could therefore score highly on these four.
- Decoders are tried in the order nearest neighbour, quadratic ridge, small network, stopping at the first that
  reaches 0.98. epidemic_counts and ledger_digits generally needed the quadratic ridge. The lowest R2 in the final run
  was 0.981 (epidemic_counts).
- contact_distances has some channels that depend on one attribute only (at least 62% are mixed).
- scarcest_factor depends weakly on v (0.07 of pair decisions change when v is resampled).
- Rule sources were cited from memory and not looked up. Constants and the mapping of u, v, w to real quantities are
  invented throughout. Several rules (atc, improvement_per_cost, meld) are heuristics or clinical scores, not optima.
- I do not know whether any of these overlap with formats or rules already used in the project.

## What I read or was shown

- The task message.
- Text placed in my context automatically, without my opening it: the owner's global working rules, the pointer file
  /Users/overlord/AGENTS.md, a one-line memory index entry giving the repository's location and its handoff file name,
  and tool and skill descriptions.
- Background from the coordinating session, also placed in my context automatically. It contained the owner's
  messages, including the outline of this experiment: the four conditions (familiar or unfamiliar structure, crossed
  with familiar or unfamiliar representation), the planned conventional and memory-based controls, the fixed-compute
  and fixed-exposure comparisons, and the question of complementary errors. So I was NOT blind to the purpose of the
  experiment. I was shown none of the existing formats, rules, model, code or results.
- Advice from one call to an automated advisor, made before writing. It saw only the context above. It gave general
  warnings and named some example rule families, among them Johnson's two-machine rule, ATC and Weibull forms.
  I had already thought of those three. It also suggested the form of some controls.
- My own files and their output.

I opened, listed and searched no project file outside this directory, read no git history and ran no git command.
One `ls -la` of this directory also printed the size and date of its parent folder, with no names from it.
No network access, no installs. Scratch was a `mktemp -d` directory.
