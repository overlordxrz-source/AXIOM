# H2-E1 preregistration: structural pruning, growth and reuse by transfer utility

Status: **DRAFT v1, SUPERSEDED BEFORE REGISTRATION** (2026-12-15). It was never committed as preregistered, and no
tuning or confirmatory run used it. The token-MLP substrate failed sizing (§8). The replacement is
`research/preregistrations/H2E1.md` (v2). This file is kept as the record of why the design changed.

*The status line originally read "PREREGISTERED before any confirmatory data", in an uncommitted file. That was
premature: nothing is preregistered until it is committed.*

Pre-data work: a timing and accuracy probe (§8), disclosed there.

## 0. Question

H2-R (`HYPOTHESES.md`) claims the following. Take a topology rule that scores modules by **estimated transfer
utility**, meaning utility on held-out *meta-validation* tasks and never on test tasks, and that grows, prunes and
reuses modules accordingly. It yields higher out-of-distribution structural generalisation than four baselines at
matched budgets:

- B0, dense;
- B1, magnitude pruning;
- B2, random prune and regrow;
- B3, dynamic sparse training.

This is the smallest test of that claim, on the shared universe OPS-1 (`axiom/universe/ops.py`, as in H3-E1). Three
domains (arr, bits, graph) share one hidden operator family, S5 acting on 5 indices. Each domain has three
encodings.

**Scope.**
- One architecture: a token-MLP with module-structured hidden units.
- One universe, at small scale.
- No claim about biological pruning. H2-S is outside scope (`HYPOTHESES.md`).

## 1. Data

OPS-1 with `h2_metaval: true`, data seed 0, the same held-out op pairs as H3-E1, and sizes 30,000 / 3,000 / 3,000.

- **Meta-validation reserve (`metaval`).** The e2 encodings of "quarter-3" states (a hash split independent of the
  half-A/half-B split) are removed from every other split, including the TP-target tokens. They form a 3,000-item
  meta-validation set.
  - It tests an unseen state–encoding combination, like T_enc, but on a different encoding (e2, where T_enc uses e3)
    and a different set of states.
  - It is **never** a test split.
- **Tests** (as in H3-E1):
  - T_iid, the positive control;
  - **T_enc**, e3 encodings of half-B states: **the primary outcome**, as in H2-R's falsification criterion;
  - T_comp, unseen op pairs: secondary;
  - T_len3 and T_xdom: reported, not scored.
- **Tests** (`tests/test_h2_modular.py`, `tests/test_ops_universe.py`):
  - the reserve is disjoint from every other split, including the TP targets;
  - the H3-E1 data are byte-identical when the flag is off.

## 2. Network and arms (`axiom/h2/modular.py`)

**The network.** Token embedding (16 dimensions × 48 positions) → hidden layer 1 (Hd units, grouped into 8 modules)
→ hidden layer 2 (128 units) → 10 × 5 logits. Every arm reads the same full token sequence.

| arm | topology | non-zero parameters |
|---|---|---|
| B0 | dense, Hd = 256 | about 237k |
| B0L | dense, Hd = 512, hidden layer 2 = 256 (larger capacity) | about 537k |
| B0mv | B0 trained on train **plus metaval** (the "use meta-validation data directly" control) | about 237k |
| B1 | gradual magnitude pruning of W1 and W2 to 50% (cubic, steps 500–1,500), Hd = 512 | matched to B0 |
| B2 | random prune and regrow, 10% of active weights every P steps, fixed 50% density, Hd = 512 | matched to B0 |
| B3 | SET: prune the 10% smallest-magnitude active weights, regrow at random with zero init, 50%, Hd = 512 | matched to B0 |
| **B5** | 8 dense modules of 32 units, Hd = 256. Every P steps, score each module's transfer utility on a 1,000-item metaval batch: U_m = CE(m ablated) − CE(full). **Prune and regrow** the lowest-utility module if U_m < τ: fresh input weights, zero output weights, Adam state reset. **Consolidate** the top 2 modules (gradients × 0.1 until the next scoring), so they are **reused** across domains rather than overwritten | about 237k |

- P = 250 steps. Topology updates run from step 500 until 75% of the longest budget. τ = 0.001.
- **The unit tests check:**
  - magnitude pruning reaches the target density and keeps the largest weights;
  - prune-and-regrow keeps density constant;
  - a regrown module is exactly a no-op, and its utility is 0.

**Compute charged.** B5's metaval scoring (9 forward passes per scoring) is inside its measured CPU time. All arms
report CPU seconds and non-zero parameters.

**The fairness question.** B5 consults labelled metaval data. B0mv trains on the same data directly.
- B5 beats the baselines but not B0mv: the gain is attributed to **data**, not structure.
- B5 beats B0mv: the rule uses the data better than training on it does.

## 3. Budgets, tuning, seeds

- **Training:** AdamW, weight decay 0.01, batch 128, warm-up 500 steps, constant lr, gradient clip 1.0.
- **Budgets:** checkpoints at 2,000, 6,000 and 15,000 steps (the 3 budget points H2-R requires).
- **Tuning:** each arm gets the same 3 lr trials, {3e-4, 1e-3, 3e-3}, on tuning seed 100, selected by **val
  cross-entropy** at 6,000 steps. No test split is evaluated in tuning.
- **Seeds:** 5 (1–5).
- τ, P, the module count and the consolidation factor are fixed here and not tuned. This is a limitation: a tuned
  rule might do better.

## 4. Outcomes and criteria (H2-R's falsification criteria, made concrete)

- **The gap.** The gap at each budget is B5 − best baseline on T_enc. The best baseline is chosen among B0, B0L, B1,
  B2 and B3 by mean accuracy at that budget, which favours the baselines. It is paired by seed, with a 95%
  t-interval (df = 4).
- **SUPPORTED:** the lower CI is above 0 at ≥ 2 of the 3 budgets.
- **CONTRADICTED:** the upper CI is below the minimum effect δ = 0.02 at every budget.
- **INCONCLUSIVE:** otherwise.
- **Attributed to data:** if B5 does not beat B0mv on T_enc (mean difference ≤ 0 at the final budget), any support is
  attributed to data.
- **Attributed to compute:** any gain that disappears when compared with B0L, which has more capacity and compute.
- **H2-M (mechanism).** In each final B5 model, ablate the 2 modules with the highest metaval utility, and compare
  with the mean of 10 random 2-module ablations, as the drop in T_enc accuracy.
  - **Pass:** targeted minus random is above 0, CI excluding 0 over seeds.
  - **FALSIFIED WITHIN SCOPE:** the CI includes 0.
  - **Control:** the same measurement on B0, whose unit groups are arbitrary. If B0 shows the same targeted > random
    effect, it is a generic property of important units, not of B5's rule.
- **The floor rule.** If every arm is below 0.10 on T_enc at the final budget, the primary outcome is **NOT TESTED**.
  It is reported as such, not as support or contradiction.

## 5. Predictions (honest priors)

| id | prediction | p |
|---|---|---|
| P1 | Positive control: B0 ≥ 0.90 on T_iid at 15,000 steps | 0.8 |
| P2 | T_enc is not at the floor (some arm ≥ 0.10 at 15,000) | 0.6 |
| P3 | H2-R verdict SUPPORTED | 0.15 |
| P4 | H2-R verdict CONTRADICTED | 0.35 |
| P5 | B5 > B0mv on T_enc at 15,000 (mean difference > 0) | 0.3 |
| P6 | H2-M passes for B5 | 0.5 |
| P7 | H2-M's control: B0 also shows targeted > random (CI excluding 0) | 0.5 |
| P8 | B0L ≥ B0 on T_enc at 15,000 (capacity does not hurt) | 0.6 |

## 6. Stop conditions

- At most 2 jobs at once.
- Divergence is recorded.
- If P1 fails, the task is mis-sized for this network. Record it, amend once, and do not compare.

## 7. Relation to H3-E1

H3-E1 tests whether a structured *latent workspace* helps, at matched parameters. H2-E1 tests whether a *topology
rule* driven by transfer utility helps, at matched non-zero parameters. They share the universe and the test splits,
so their T_enc numbers are directly comparable. A plain token-MLP is expected to do worse than H3-E1's transformers
on T_enc, because it has no relational inductive bias.

## 8. Sizing probe (filled in before commit)

**Probe 1** (queued, `experiments/h2e1_structure.py probe`, 3,000 steps, lr 1e-3, model seed 0, **data seed 0 = the
confirmatory data seed**). It evaluated **every test split**, which is disclosed here.

| arm | ms/step | T_iid | T_enc | T_comp | T_len3 | T_xdom | metaval |
|---|---|---|---|---|---|---|---|
| B0 | 2.7 | 0.541 | 0.049 | 0.105 | 0.123 | 0.032 | 0.164 |
| B1 | 3.2 | 0.518 | 0.023 | 0.118 | 0.124 | 0.031 | 0.140 |
| B3 | 3.3 | 0.541 | 0.044 | 0.095 | 0.123 | 0.034 | 0.141 |
| B5 | 2.4 | 0.477 | 0.034 | 0.116 | 0.124 | 0.026 | 0.136 |

T_comp and T_len3 here are all-item accuracies, not primary subsets.

**Probes 2 and 3** (learning curves to 15,000 steps, model seed 0; val and a 3,000-item training subset only, no
test split):

| arm | lr | step | val | training subset |
|---|---|---|---|---|
| B0 | 1e-3 | 2,000 / 6,000 / 15,000 | 0.414 / 0.633 / 0.657 (arr 0.54, bits 1.00, graph 0.43 at 15k) | – |
| B0 | 3e-3 | 15,000 | 0.655 | 0.827 |
| B0L | 3e-3 | 15,000 | 0.705 | 0.934 |

**Verdict.** P1 (B0 ≥ 0.90 on T_iid) would fail. The token-MLP underfits even its training data, and T_enc sits at
the floor, so the primary outcome would be NOT TESTED. The substrate is replaced (v2).
