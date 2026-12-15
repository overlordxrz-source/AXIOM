# Design review: H2-E1 v2 (pre-registration draft)

- **Reviewer:** an independent agent that shares no context with the author. Written 2026-12-15, before any tuning
  or confirmatory data.
- **Under review:**
  - `research/preregistrations/H2E1.md` (v2 draft);
  - `axiom/h2/modvec.py`, `experiments/h2e1_modvec.py` and `configs/h2e1v2.json`;
  - the helpers reused from `experiments/h3e1_hrlr.py`;
  - `axiom/universe/ops.py`, with `h2_metaval`.
- **Context read:** `H2E1_draft_v1.md`, `PROGRAM_002.md`, `HYPOTHESES.md` (H2-R), the H3-E1 report and its review.
- **Computation done.** Everything is in `scratch/design_review_h2e1/`. All of it ran on 1 thread, with nothing heavy
  and no test split of any H2-E1 model evaluated.
  - The unit tests: `test_h2_modvec`, `test_h2_modular`, `test_ops_universe` and `test_leakage`. All 21 passed.
  - `data_check.py`: disjointness and composition of the full-size split on data seed 0.
  - `adam_consolidation.py`: whether consolidation and the Adam reset do anything under AdamW.
  - `b5_smoke.py` (log `b5_smoke.log`): B5 as implemented for 1,500 steps on seed 0, about 90 s. It logs the module
    utilities, which module is regrown, and the update size around each reset. It evaluates val only.
  - `verdict_mc.py` (log `verdict_mc.log`): a Monte Carlo of the §4 verdict rule under stated noise assumptions.
  - A read of H3-E1's committed V-TP run logs for per-domain T_enc. These are existing evidence, not new runs.

## Summary

- **Leakage: clean.** The design is sound in outline.
- **The implementation does not test the stated rule.** Three defects, all cheap to fix:
  1. B5 scores modules on an **arr-only** batch.
  2. The "consolidation" (reuse) step is **inert** under AdamW.
  3. Every regrowth resets the **whole** optimiser state, a B5-only perturbation of every parameter.
- **Two smaller schedule defects** bias the comparison:
  - evaluation coincides with topology updates;
  - tuning uses a different topology schedule from the confirmatory runs.
- **The power section overstates sensitivity.**
  - At the final budget, T_enc's remaining headroom is roughly the same size as the smallest detectable effect.
  - Choosing the best of five baselines makes CONTRADICTED anti-conservative.

## Findings

### 1. BLOCKER: B5 scores utility on an arr-only batch, the domain where T_enc has no headroom

**Evidence.**
- `train()` and `mechanism()` use `mvb = take(D["metaval"], arange(1000))`.
- `build_splits` appends the metaval items domain by domain (arr, then bits, then graph, 1,000 each). The first
  1,000 items are therefore **all arr**. `data_check.py` confirms this: `Counter({'arr': 1000})`.
- H3-E1's V-TP logs give T_enc by domain at 10k and 20k steps:
  - arr is 1.00 in 9 of 10 seed-checkpoints;
  - graph is 0.92–1.00;
  - bits is 0.47–0.89.

  All of the seed variance, and all of the headroom, is in **bits**.
- The rule is therefore tuned to the one domain where the primary outcome cannot move at the later budgets.
- This contradicts §1's alignment argument and the reading of "a fixed 1,000-item metaval batch" as representative.
- **Smoke run, scored both ways at each of 5 scorings:**
  - The arr-only batch and a stratified batch (334/333/333) chose a **different** lowest-utility module every time.
  - Their utilities differ by an order of magnitude: min U about −0.002 on arr-only against down to −0.05 stratified.

**Fix.** Use a fixed, stratified 1,000-item batch (about 333 per domain, drawn with a fixed seed) for scoring and
for H2-M. Add a unit test that asserts the batch's domain counts.

### 2. BLOCKER: consolidation ("gradient × 0.1") is a no-op under AdamW, so the "reuse" part of H2-R is absent

**Evidence.**
- Adam divides each coordinate's update by √v̂. Multiplying a slice's gradients by 0.1 multiplies m by 0.1 and √v by
  0.1, so the update is unchanged apart from ε.
- B5's reset (finding 3) clears the moments at every scoring. The moments are then rebuilt entirely from scaled
  gradients, so not even a transient survives.
- `adam_consolidation.py` trains ModVec for 60 steps, with and without ×0.1 on two module slices:
  - the consolidated slice differs between the two runs by 1.53e-3, after moving 5.5e-2 from initialisation;
  - an untouched slice differs by the same amount, 1.51e-3. That difference is only chaotic divergence.
  - A real ×0.1 learning rate would leave the slice about 5e-2 apart.
- Clipping does not change this.
- So B5 as implemented "prunes and regrows" but does not "reuse". PROGRAM_002 and HYPOTHESES name reuse as part of
  the rule.

**Fix.** Scale the **update**, not the gradient. For example:
- snapshot the consolidated slices before `opt.step()`;
- afterwards set `W = W_old + 0.1·(W_new − W_old)` on those slices, weight decay included.

A per-module learning rate would do the same. Add a unit test: over N steps, a consolidated slice moves about 0.1×
as far as an unconsolidated one.

### 3. BLOCKER: every regrowth resets the Adam state of *every* parameter, a B5-only perturbation

**Evidence.**
- `for st in opt.state.values(): st.clear()` clears the moments and step counters of the embeddings, attention, the
  transition and the decoder, not only those of the regrown module.
- B5 regrows at every scoring (§8: 44 times per 15k-step run), so the whole network takes a bias-correction "sign
  step" about 44 times.
- **Smoke run on real data, mean |update| per coordinate:**

  | point | mean \|update\| |
  |---|---|
  | the 50 steps before a reset | 1.2–2.4e-4 |
  | step +1 after | 9.7–9.9e-4 (lr is 1e-3) |
  | step +5 after | about 3e-4 |
  | step +20 after | about 1.7e-4 |

  The training loss rises by about 0.05–0.1 after several resets, for example 0.358 → 0.433/0.458 at step 1,250.
- §8 attributes B5's lag at 6k steps (val 0.83 against 0.96) to churn. This confound is an equally plausible cause.
  It biases the comparison against B5 and makes CONTRADICTED partly an artefact of the optimiser.

**Fix.** On regrowth, zero `exp_avg` and `exp_avg_sq` only for the regrown module's W1 rows, W1 bias and W2
columns, and keep the step counter. State this precisely in §2.

### 4. MAJOR: checkpoints at 2k and 6k are evaluated immediately after a topology update

**Evidence.**
- `topo_ok` holds at steps 2,000 and 6,000 (both are multiples of 250, ≤ 11,250), and the topology code runs before
  the checkpoint block in the same iteration. So:
  - **B2** is evaluated right after randomly deleting 10% of its active FF weights, large ones included;
  - **B3** is evaluated right after deleting its smallest 10%;
  - **B5** is evaluated right after removing a module.
- This handicaps B2 most. Because the best baseline is a maximum over five, that also helps B5 relative to the
  field.
- At 15k no update runs (the last is at 11,250), so the bias is confined to the two budgets that decide the verdict
  (finding 6).

**Fix.** Run the checkpoint evaluation before the topology update in the loop, or offset topology steps by P/2.

### 5. MAJOR: tuning runs a different topology schedule from the confirmatory runs

**Evidence.**
- The cutoff is `topo_ok … step <= cfg["topo_until"] * last` with `last = max(checkpoints)` of *the current call*.
- In `cmd_tune`, the checkpoints are `[6000]`, so topology stops at 4,500. Each tuning run has 1,500 settled steps
  before val CE is read.
- In confirmatory runs topology continues to 11,250, through the 6k checkpoint.
- The learning rate of B2, B3 and B5 is therefore chosen under conditions their confirmatory runs never have.

**Fix.** Set an absolute `topo_until_step: 11250` in the config and use it in every mode. With finding 4 fixed,
tuning at 6k then sees the same schedule as confirmation.

### 6. MAJOR: the power section overstates sensitivity, the 15k budget has almost no headroom, and CONTRADICTED is anti-conservative

**Headroom.**
- H3-E1 V-TP's T_enc was 0.82–0.96 at 10k and 0.76–0.96 at 20k, with arr and graph saturated.
- **Bits is 12 distinct input strings.** The bits third of T_enc covers 12 half-B states, and each state's e3 string
  is deterministic (`data_check.py`: 12 distinct strings among 1,000 items).
  - The residual outcome at 15k is therefore about "how many of 12 bit strings in the zeros-encoding are decoded".
  - Its granularity is about 1/12 × 1/3 ≈ 0.028.
- **Expected B0 T_enc at 15k:** about 0.85–0.90. **Maximum possible gain:** about 0.10–0.12.

**Power (`verdict_mc.py`).** Assumptions: per-seed SD 0.08, 10 seeds, 5 equal baselines, budgets correlated 0.7. The
seed effect is shared between arms at r = 0 or r = 0.5. The r = 0 column is the relevant one: the ff = 256
baselines do not share B5's initialisation.

| true B5 − baselines | P(SUPPORTED), r = 0 / 0.5 | P(CONTRADICTED), r = 0 / 0.5 |
|---|---|---|
| −0.05 | 0 / 0 | 0.53 / 0.84 |
| −0.03 | 0 / 0 | 0.29 / 0.54 |
| 0 | 0 / 0 | **0.07 / 0.11** |
| +0.07 | **0.10** / 0.37 | 0 / 0 |
| +0.10 | 0.39 / 0.86 | 0 / 0 |

- Choosing the best baseline by T_enc mean inflates it by about **+0.03** (expected maximum of 5 noisy means).
- §3 equates the CI half-width (0.07) with the detectable effect. In fact:
  - with selection bias and paired SD √2 × 0.08 ≈ 0.11, the effect needed for 50% power is about **+0.11**;
  - that is the whole headroom at 15k.
- So SUPPORTED effectively has to be won at **2k and 6k**. Those are where headroom exists (H3-E1 V-TP at 3k:
  0.23–0.51, arr near 0), and also where findings 3 and 4 and the churn act.
- The selection bias works for the baselines in SUPPORTED, which is conservative and acceptable. It also works for
  them in CONTRADICTED, which is **anti-conservative**: about 7–11% false contradiction at a true null, and 29–54%
  at a −0.03 artefact of the kind finding 3 can produce.

**This does not by itself require a redesign.** SUPPORTED is reachable through the early budgets. The fixes:
- Rewrite §3 with the numbers above. State that the 15k budget can at most confirm, and that the verdict is
  effectively about encoding transfer early in training.
- **CONTRADICTED needs a selection-free comparator.** Also require the upper CI of **B5 − B0** to be below δ at every
  budget. B0 is fixed in advance, shares B5's architecture and initialisation, and the true best baseline is at least
  B0, so this is valid. Alternatively, pick the best baseline by mean val CE.
- Preregister reporting of **per-domain T_enc** (already logged by `exact()`), including the bits state count.

### 7. MAJOR: B5 churn is structural, not a property of τ alone

**Evidence.**
- In the smoke run the lowest utility was **negative** at all 5 scorings: ablating that module improved metaval CE.
  - arr-only batch: −0.0003 to −0.0022;
  - stratified batch: down to −0.05.
- The minimum of 16 noisy utilities therefore lies below any small τ, including τ = 0.
- The regrown module differed every time: (0,3), (0,2), (1,6), (1,1), (1,7). So this is not one permanently dead
  module. In effect, B5 is "re-initialise the module that least helps metaval, every 250 steps".

**Is it a strawman?** No.
- It is the rule PROGRAM_002 and v1 specified. "Remove the module whose ablation most improves held-out transfer" is
  a coherent, if aggressive, rule.
- Changing τ now, after the §8 probe, would be tuning on observed behaviour.

**Recommendation.**
- Leave τ, P and the schedule unchanged, with disclosure.
- Scope the verdict wording: a CONTRADICTED result refutes "this fixed rule (τ = 0.001, P = 250, top-2
  consolidation)", not H2-R generally.
- Report the regrowth count and the per-module regrowth histogram.
- Findings 1–3 are not tuning. They are implementation defects relative to the stated rule, and must be fixed.
- After fixing them, **rerun the §8 probe** (B0 and B5, val and train-subset only), because its numbers describe the
  defective B5.

### 8. MAJOR: H2-M has no preregistered discriminating test, and does not use the rule's own marking

**Evidence.**
- Ablating the top-2 modules by metaval utility will hurt T_enc more than random ablation in almost any network,
  because high-utility units are simply important. B0 is included as a control for this, which is right.
- But P6 and P7 are scored separately, and nothing in §4 turns "B0 shows the same" into a verdict.
- "The modules the rule marks as reusable" (HYPOTHESES) are the **consolidated** set at the last scoring (step
  11,250). `mechanism()` instead re-scores the final model on the arr-only batch.
- §4 does not cover a CI that lies entirely below 0.

**Fix.**
- H2-M passes only if **[B5 (top − random)] − [B0 (top − random)]**, paired by seed, has a CI above 0. Keep P6 and
  P7 as descriptive.
- Use the last consolidated set, logged by `train()`, as B5's "marked" modules, and the stratified batch (finding 1)
  for B0.
- Give an explicit result for "CI below 0".

### 9. MINOR: the "different states" wording; B0mv is a weak data control

**Evidence.**
- §1 says metaval uses "different states (quarter 3)" from T_enc (half B). The hash splits are independent, so they
  overlap:
  - bits: 4 of 12 half-B states;
  - arr: 11 of 59;
  - graph: 128 of 519.
  - 775 of the 3,000 T_enc items share a state with metaval.
- **This is not leakage.**
  - Training already contains those states in e1 (and in e2 for states outside quarter 3).
  - No e3 token sequence and no T_enc item enters metaval.
  - `data_check.py` on the full-size data: zero e2 & quarter-3 items in any other split, zero TP targets in reserved
    combinations, and zero exact token-sequence overlap with metaval.
- B0mv's extra data only restores the e2 views of quarter-3 states that the reserve removed. It should be about equal
  to B0 on T_enc, so "attributed to data" will almost never trigger.
- `attributed_to_data` and P5 use the mean only.
- B0mv's logged metaval accuracy is in-sample, which is harmless because it is not scored.

**Fix.**
- Correct the wording to "a different encoding, with partly overlapping states (no e3 exposure)".
- Make it: attributed to data unless the lower CI of B5 − B0mv is above 0.
- Note B0mv's expected equivalence to B0.

### 10. MINOR: the verdict logic does not match the falsification criterion and the stop rules

- **Overlapping conditions.** SUPPORTED (lower CI > 0 at ≥ 2 budgets) and CONTRADICTED (upper CI < 0.02 at every
  budget) can both hold for a tiny positive effect with a tight CI. The code silently gives precedence to SUPPORTED.
- **A missing clause.** HYPOTHESES' CONTRADICTED also requires a gap ≤ 0, and the code omits this.
- **No minimum effect for support.** SUPPORTED has no minimum effect. Specify both, for example SUPPORTED also needs
  mean ≥ δ, and CONTRADICTED needs mean ≤ 0.
- **The P1 stop rule is not enforced.** §6 says to compare nothing if P1 fails, but `cmd_analyse` prints a verdict
  regardless. Gate the verdict on P1, and report P1's failure as the outcome.
- **Edge case.** The NOT TESTED floor includes B0mv and B5 in "every arm". This is fine, but state it.

### 11. MINOR: other notes

- **Stale optimiser state in B2 and B3.** Regrown weights keep their decayed Adam moments. RigL-style
  implementations reset them. Disclose this, or zero the moments at the grown positions.
- **Compute matching.** CPU time is reported but not used. B5's scoring and B0L's width add compute, and HYPOTHESES
  asks for matched training compute. Disclose that compute is reported, not matched.
- **The SD estimate.** The per-seed SD of 0.08 comes from 5 H3-E1 seeds, on different data (no reserve) and at 20k.
  Its uncertainty is large. The Monte Carlo in finding 6 is indicative only.
- **Checks of the code against the design.** These are correct:
  - non-zero matching (B1/B2/B3 at 50% of ff = 256 equal B0's FF weights, plus 256 biases);
  - masks are re-applied after every AdamW step;
  - B1's cubic schedule from 500 to 1,500;
  - B2/B3 regrowth (zero init, constant density, no immediate re-growth of just-dropped weights);
  - B5's regrowth is an exact no-op;
  - lr selection by val CE, with ties to the smaller lr;
  - primary masks rebuilt from the same `h2_metaval` config;
  - CI with df = n − 1.
- **What is scored.** Nothing is scored that is not preregistered. T_comp and metaval appear in the table but are
  outside the verdict, as stated.

## Overall verdict

**Register after fixes.** No redesign is needed: leakage is clean, the arms are well defined, and SUPPORTED stays
reachable through the early budgets. But as coded, the experiment would test a rule that scores the wrong domain,
does not reuse, and perturbs the whole network, so neither a SUPPORTED nor a CONTRADICTED verdict could be
interpreted.

Required before registration:
1. Stratified scoring batch (finding 1).
2. Consolidation as update scaling (finding 2).
3. Adam reset only on the regrown module's slices (finding 3).
4. Evaluate before topology updates (finding 4).
5. Absolute topology cutoff shared by tuning and confirmation (finding 5).
6. Rewrite §3 with the headroom and power numbers. Add the selection-free B5 − B0 condition to CONTRADICTED.
   Preregister per-domain T_enc reporting (finding 6).
7. Scope the verdict wording to the fixed rule, and log the regrowth histogram (finding 7).
8. Make the H2-M test the B5 − B0 difference, using the consolidated set (finding 8).
9. Make the verdict conditions mutually exclusive and consistent with HYPOTHESES, and enforce the P1 gate
   (finding 10).
10. Add unit tests for items 1–4, and **rerun the §8 sizing probe** after the fixes, still with no test split.

Findings 9 and 11 may be handled by disclosure. A second, short design review of the diff is advisable, because
fixes 1–3 change B5's behaviour materially.
