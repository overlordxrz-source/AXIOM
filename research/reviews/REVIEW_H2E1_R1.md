# Review of H2-E1 v2 revision R1 (commit 65c3ab5)

- **Reviewer:** an independent agent that did not write R1 and shares no context with its author. Written 2026-12-15,
  before any tuning or confirmatory run.
- **Under review:** `git show 65c3ab5`, which changes `axiom/h2/modvec.py`, `experiments/h2e1_modvec.py`,
  `configs/h2e1v2.json`, `tests/test_h2_modvec.py` and `research/preregistrations/H2E1.md` (section R1 and the inline
  (R1) edits in §1, §2 and §4). Each change is checked against `research/reviews/DESIGN_REVIEW_H2E1.md`. The
  reused helpers in `experiments/h3e1_hrlr.py` (`exact`, `take`, `val_ce`, `item_acc`, `primary_masks`,
  `chosen_lr`, `T975`) were also read.
- **Computation.** Everything ran on 1 thread. No test split of any trained model was evaluated, and no
  probe, tune or run command was used. The scripts and logs are in `scratch/review_h2e1_r1/`.
  - `pytest tests/test_h2_modvec.py`: **8 passed** (8.8 s).
  - `mech_checks.py` (`mech_checks.log`), on real data, about 1 min:
    - (A) a negative control for the consolidation test;
    - (B) update sizes after the per-module Adam reset;
    - (C) an instrumented `train()` for B5 over 760 steps, with checkpoints at 750 and 760.
  - `analyse_synth.py` and `analyse_synth_h2m.py` (their `.log` files): `cmd_analyse` run on **synthetic** run logs
    in 9 scenarios. `ROOT` is redirected to `scratch/review_h2e1_r1/synth_root`, and no real result is read or
    written.
  - `verdict_mc_r1.py` (`verdict_mc_r1.log`): the first reviewer's Monte Carlo, rerun with the R1 verdict rule. Its
    old-rule column reproduces the first review's table: P(CONTRADICTED) at a null is 0.066 / 0.111, and at −0.05 it
    is 0.525 / 0.837.
- **Working tree after the review:** `git status` shows only `results/H3E1b/`, the H3-E1b job's output. No tracked
  file was changed.

## Summary

- All three blockers are fixed correctly, and the fixes are confined to B5.
  - The scoring batch is stratified (333 per domain).
  - Consolidation now scales the update, weight decay included. A negative control shows the unit test can fail.
  - The Adam reset now touches only the regrown module's W1 rows, W1 biases and W2 columns, and keeps the step
    counters.
- Checkpoint timing, the absolute schedule, the B2/B3 moment reset, the selection-free CONTRADICTED rule and the
  P1 gate are also correct. SUPPORTED and CONTRADICTED are now mutually exclusive.
- **One new design defect (MAJOR).** Attribution to data is tested only at 15,000 steps. R1 itself says that budget
  has no headroom. On the path R1 calls realistic, a gain only at 2k and 6k, a SUPPORTED verdict is therefore
  *always* labelled "attributed to data", even when B0mv equals B0.
- **One labelling defect (MAJOR).** The new H2-M rule writes "FALSIFIED WITHIN SCOPE" when B5's targeted-ablation
  effect is large but equal to B0's. Under HYPOTHESES that outcome is not a falsification.
- **§8 still shows the pre-R1 probe.** It must be replaced by the R1 probe, which is running now, before
  registration.

## Per-finding check (findings 1–11 of DESIGN_REVIEW_H2E1)

### 1. Arr-only scoring batch: FIXED

- `mv_batch()` draws `cfg["mv_batch"] // 3` = 333 items per domain with `default_rng(0)`, without replacement, and
  sorts them. The batch is **999 items**.
  - Each domain has 1,000 metaval items (logged), so 333 per domain is feasible.
  - The batch is the same on every call, because the rng seed is fixed and the data seed is fixed.
- The same batch is used for scoring in `train()` and for B0's top-2 in `mechanism()`.
- **Nothing assumes 1,000 items.**
  - `ce_on` takes a mean, so the size is not used.
  - The test asserts 333/333/333 and equality across two calls. A real data load in `mech_checks.log` confirms
    `{'arr': 333, 'bits': 333, 'graph': 333}`, size 999.
- **Residual text mismatches (MINOR, see N5):**
  - the config key `mv_batch: 1000` yields 999;
  - §2's "Compute charged" line still says "17 forward passes on 1,000 items".
  - The §2 table and R1 state 999 and 333 correctly.

### 2. Consolidation inert under AdamW: FIXED

- **Order in the training step:** `clip_grad_norm_` → `snapshot(consolidated)` → `opt.step()` →
  `blend_update(snaps, 0.1)` → mask re-zeroing.
  - AdamW's decoupled decay (`p *= 1 − lr·wd`) runs inside `step()`, between the snapshot and the blend. So the
    decay is scaled by 0.1 too, as §2 states.
  - B5's masks are all ones, so the re-zeroing after the blend is a no-op. The order would also be correct for a
    masked arm.
- **When it applies.** `consolidated` is set only in the B5 branch, so it applies to B5 only.
  - It is first set at the step-500 scoring and takes effect from step 501.
  - In the instrumented run, `blend_update` was called **260 times in 760 steps**, exactly once per step from 501
    to 760, with factor 0.1.
  - The regrown module (the minimum) can never be in the top-2 consolidated set.
- **The unit test discriminates.**
  - Ratio as tested: 0.05–0.2.
  - With the old gradient scaling instead, the same 20-step setup gives a ratio of **1.06** (`mech_checks.log`
    A). That would fail the test.
- **Side effect not stated (MINOR, see N3).** After the last scoring at 11,250, `consolidated` is never cleared. The
  final top-2 therefore move at 0.1× for the last 3,750 steps, and through to 6,000 in tuning. §2 says "until the next
  scoring", and there is none. The code is consistent across modes, but the text should say this.

### 3. Global Adam reset: FIXED, with a disclosed side effect (N2)

- **Slices.** `module_slices` returns:
  - W1 weight rows `[k·w:(k+1)·w]`;
  - W1 bias `[k·w:(k+1)·w]`;
  - W2 weight columns `[:, k·w:(k+1)·w]`.

  For `nn.Linear(d, ff)` and `nn.Linear(ff, d)`, these are exactly the module's input rows, its biases and its
  output columns. The layout is the same whether or not a layer is masked, because the masks are separate buffers.
- **Empty optimiser state.** `opt.state.get(p)` returns `None` or `{}`, and `if st:` skips it. The first reset
  happens at step 500 in any case, when state exists.
- **Evidence.**
  - The unit test checks that only the module's `exp_avg_sq` rows are zeroed, that other parameters keep their
    state, and that `step == 1`.
  - In the instrumented run, the step counters were 500 and 750 at the two resets, so they were kept.
- **Side effect (N2).** Keeping the step counter while zeroing the moments makes the regrown module's first updates
  larger than the normal step, because Adam's bias correction no longer matches the zeroed moments.

### 4. Evaluation coincided with topology updates: FIXED

- The checkpoint block now runs after `opt.step` and the mask re-zeroing, and before B1, B2/B3 and B5 updates.
- **Evidence.** In the instrumented B5 run, the step-750 checkpoint logged `scorings = 1` (only the step-500
  scoring), and the step-760 checkpoint logged 2. So evaluation precedes the scoring at the same step.
- **B1 still prunes.** Its schedule is `500 ≤ step ≤ 1500, step % 100 == 0` and runs after the checkpoint block, so
  it is unaffected because no checkpoint falls in that window. Its target reaches 0.5 at step 1,500.

### 5. Tuning schedule differed from confirmation: FIXED

- `train()` reads `cfg["topo_until_step"]` (11,250). `cmd_probe`, `cmd_tune` and `cmd_run` all call `train(cfg, …)`
  with the same config, so the key is the same in every mode.
- With `tune_steps = 6000`, tuning applies topology through step 6,000, after the evaluation at 6,000. That is the
  same schedule the confirmatory runs follow up to 6,000.
- The old key `topo_until` is gone from `h2e1v2.json`. Only the superseded v1 script and config still use it.
- If the key were missing, the code would fail with a `KeyError`. That is the right behaviour.

### 6. Power, headroom and an anti-conservative CONTRADICTED: FIXED in code; the text is mostly fixed

**Code.** CONTRADICTED now requires all three conditions at every budget:
1. the upper CI of B5 − best is below δ;
2. the upper CI of B5 − B0 is below δ;
3. the mean of B5 − B0 is ≤ 0.

This matches §4. The B5 − B0 comparison pairs B5 and B0 seeds, and B5 and B0 share architecture and
initialisation: the same `ff`/`n_mod` and the same `torch.manual_seed`.

**Monte Carlo of the R1 rule** (`verdict_mc_r1.log`; the first reviewer's assumptions, r = 0 / r = 0.5):

| true B5 − baselines | P(CONTRADICTED), old rule | P(CONTRADICTED), R1 rule | P(SUPPORTED), R1 rule |
|---|---|---|---|
| −0.05 | 0.525 / 0.837 | 0.219 / 0.499 | 0 / 0 |
| −0.03 | 0.285 / 0.535 | 0.092 / 0.224 | 0 / 0 |
| 0 | 0.066 / 0.111 | **0.013 / 0.025** | 0 / 0 |
| +0.07 | 0 / 0 | 0 / 0 | 0.103 / 0.371 |
| +0.10 | 0 / 0 | 0 / 0 | 0.387 / 0.856 |

- R1's claim that the B5 − B0 condition "removes the selection bias" is **supported**. R1 did not quantify it; this
  table does.
- **The cost: CONTRADICTED becomes much less reachable.** At −0.05, P(CONTRADICTED) falls from 0.53 to 0.22 at
  r = 0. The P4 prior (0.25) and the P9 prior (0.65) were written under the old rule, and R1 keeps them without
  comment (MINOR, see N6).

**Per-domain T_enc** is reported as `T_enc_by_domain`.
- The lookup `acc["T_enc"].get(d, nan)` is safe. `exact()` writes a key per domain whenever that domain is present,
  and T_enc contains all three domains (it is present in the synthetic runs).
- The bits state count (12), which the first review asked to be preregistered, is in the R1 text but not in the
  summary output. This is a trivial omission.

**§3** keeps the old power text, marked "Superseded", and the R1 power block gives the corrected numbers. That is
acceptable.

### 7. Churn is structural: FIXED by disclosure

- τ, P and top-2 are unchanged. The scope string is written into `verdict.scope`. `min_utility` is now logged at
  every scoring.
- In the instrumented run with the stratified batch, both scorings had negative minimum utility (−0.0011, −0.0055),
  and both regrew a module. Churn persists after R1, as predicted.
- **Partial.** The per-module regrowth list (`regrown_mods`) is in each run log, but `summary.json` reports only
  counts (`regrowth`). The first review asked for a histogram. That is a one-line addition (MINOR).

### 8. H2-M had no discriminating test: FIXED as specified, but the outcome label is wrong (N4)

- **The statistic.** It is [B5: `drop_marked` − `drop_random_mean`] − [B0: `drop_top` − `drop_random_mean`], paired
  by seed over the seeds present in both arms. This is the statistic in §4.
  - B5's `marked` is `model.consolidated`, the set from the last scoring at step 11,250.
  - B0's `marked` falls back to `top`, its top-2 on the stratified batch.
  - The random pairs use `default_rng(seed)` for both arms, so they are paired too.
- **Branches checked on synthetic logs:**

  | branch | verdict |
  |---|---|
  | PASS | `h2m_pass` gives PASS, and P10 = True |
  | REVERSED | `h2m_rev` gives REVERSED |
  | CI includes 0 | FALSIFIED WITHIN SCOPE |

- **Built-in asymmetry, conservative (disclose).** B0's top-2 is chosen on the *final* model. B5's marked set is
  chosen at 11,250 and then held at a 0.1× update for 3,750 steps. Post-hoc selection favours B0, so this biases
  the statistic against PASS.
- **P6 is silently redefined (MINOR).**
  - P6 ("H2-M passes for B5", p = 0.45) was written for top-2 by utility. `cmd_analyse` now scores it with
    `drop_marked`.
  - `drop_top` is still logged for B5. Either score P6 on `drop_top`, as originally written, or say so in R1.

### 9. "Different states" wording; weak B0mv control: wording FIXED, attribution rule NOT FIXED in substance (N1)

- §1's wording is corrected, and the correction is recorded in place.
- `attributed_to_data = SUPPORTED and not (lower CI of B5 − B0mv at 15k > 0)`. This matches the §4 text, but it is
  evaluated at the one budget R1 says cannot move. See N1.

### 10. Verdict logic: FIXED

- **Mutually exclusive.** At a budget, SUPPORTED needs a lower CI above 0 and a mean ≥ δ. Then the upper CI is
  ≥ δ, so "the upper CI is below δ at every budget" fails. This is now true by construction, not merely by the order
  of the code.
- **HYPOTHESES' "gap ≤ 0" clause** is met through mean(B5 − B0) ≤ 0.
  - The best baseline's mean is at least B0's, so mean(B5 − best) ≤ mean(B5 − B0) when the seed sets are equal.
  - That fails only if divergences leave different seed sets. Adding `all(x["mean"] <= 0 for x in g)` would make
    it literal (MINOR).
- **The P1 gate** comes first and is checked: `p1fail` gives "NOT COMPARED". But the H2-M verdict and P5–P8 and P10
  are still computed and printed when P1 fails. §6 says "do not compare" (MINOR, see N7).
- **NOT TESTED** is over all 7 arms, including B0mv and B5. §4 says "every arm", which is literal enough.
- **Synthetic scenarios:**

  | scenario | verdict |
  |---|---|
  | +0.10 at every budget | SUPPORTED |
  | −0.10 at every budget | CONTRADICTED |
  | null | INCONCLUSIVE |
  | P1 fails | NOT COMPARED |
  | one B5 seed and one B0 seed diverged | CONTRADICTED, 9 paired seeds, no crash |

### 11. Other notes

- **B2/B3 stale moments: FIXED.**
  - `grow` is a set of flat indices into `m.flatten()`. `m` and `W` have the same shape and are contiguous, and the
    moment tensors are created by `zeros_like(p)`, so `st[key].view(-1)[grow] = 0` addresses exactly the grown
    weights.
  - Dropped weights keep stale moments, but they are masked. Their moments are zeroed if they are regrown later.
- **Compute disclosure: FIXED** (it is in R1).
- **SD uncertainty: not restated in R1.** The Monte Carlo is labelled with its assumptions, which is acceptable.

## New issues

### N1. MAJOR: attribution to data is tested at a budget with no headroom, so every early-only SUPPORTED is "attributed to data"

- **Evidence.** In the synthetic `support_early` scenario:
  - B5 is +0.10 at 2k and 6k and equal at 15k;
  - B0mv equals B0.

  The output is SUPPORTED with `attributed_to_data: True`, although B5 − B0mv is +0.10 at both early budgets.
- R1 (power block) says the verdict "effectively concerns encoding transfer early in training". The attribution
  control then cannot discriminate on exactly that path.
- The code matches the §4 text, so this is a design defect, not an implementation bug.
- **Fix, pre-data, so it is not tuning.** Attribute to data unless the lower CI of B5 − B0mv is above 0 at the same
  budgets that carried SUPPORTED, at least 2. Concretely:
  - let `S` be the budgets where `ci[0] > 0` and `mean >= d` for B5 − best;
  - then `attributed_to_data = SUPPORTED and sum(gap[f"T_enc@{st}|vs_B0mv"]["ci"][0] > 0 for st in S) < 2`.

  Change §4 and `cmd_analyse` together.

### N2. MINOR (disclose): keeping the step counter after zeroing a module's moments enlarges its first updates

- **Mechanism.** With the moments zeroed at global step t, the update after k more steps is roughly
  (1 − 0.9^k) / √(1 − 0.999^k) times the normal size, under a constant gradient, with no bias correction to offset
  it.
  - This is up to **about 6.5× at k ≈ 10** for resets after step 2,000.
  - It is still about 2× at k = 300.
- **Measured** (`mech_checks.log` B, reset at t = 300, where the amplification is about half the late-training
  value):

  | slices | \|update\| per step, steps 1–5 after the reset |
  |---|---|
  | regrown module | **1.6–1.8 × lr** |
  | other modules | 0.15–0.28 × lr |

  - The excess fades by about 40–60 steps.
  - The regrown W2 columns reached mean |w| 0.007 after 60 steps, against 0.047 for an untouched module. So there
    is no blow-up.
- This is what the first review prescribed, and it is standard RigL practice. B2/B3's grown weights get the same
  transient. It is local to the regrown module, unlike the old whole-network reset.
- **Fix.** One sentence in §2 stating it. No code change is needed.

### N3. MINOR (disclose): consolidation persists after the last scoring

- The top-2 from the step-11,250 scoring move at a 0.1× update until step 15,000. In tuning, the step-6,000 set
  is never applied, because training ends.
- §2 says "until the next scoring". It should say "until the next scoring, or to the end of training after the last
  one".
- This also matters for H2-M: the marked set has been near-frozen for 3,750 steps (see finding 8's asymmetry).

### N4. MAJOR (wording, cheap): the H2-M outcome mislabels a generic effect as "FALSIFIED WITHIN SCOPE"

- **Evidence.** In the synthetic `h2m_generic` scenario:
  - B5's marked − random is about 0.18;
  - B0's top-2 − random is the same.

  The output is "FALSIFIED WITHIN SCOPE (CI includes 0)".
- HYPOTHESES defines H2-M as FALSIFIED WITHIN SCOPE "if targeted and random ablations are indistinguishable". Here
  they are clearly distinguishable. The record would show a falsification that HYPOTHESES' criterion does not give.
- **Fix: three outcomes, in §4 and in code.**

  | outcome | condition |
  |---|---|
  | FALSIFIED WITHIN SCOPE | the B5 (marked − random) CI includes 0, per HYPOTHESES |
  | NOT RULE-SPECIFIC | B5 marked − random is above 0, but the B5 − B0 CI includes 0 |
  | PASS | the B5 − B0 CI is above 0 |
  | REVERSED | the B5 − B0 CI is below 0 |

  REVERSED is kept as it is now.

### N5. MINOR: text and config mismatches

- **Batch size.**
  - The config has `mv_batch: 1000`, but the batch is 999, while §2 and R1 say 999.
  - §2's "Compute charged" line still says "1,000 items".
  - Fix: set `mv_batch: 999`, which gives the identical batch because 999 // 3 = 333, or reword.
- **Schedule end.** §2's body still says "active from step 500 to 75% of the longest budget". It should give the
  absolute 11,250 used in every mode, as R1 says.

### N6. MINOR: the priors and the power text should follow the new rule

- P4 and P9 were written for the old CONTRADICTED. Under R1, P(CONTRADICTED) at a −0.05 effect is about 0.22 rather
  than 0.53.
- Keep the written priors if desired, since they are honest pre-data beliefs. But add the table above to R1, and
  either restate P4 and P9 now, before any data, or note that they are unchanged knowingly.
- R1's line "SUPPORTED is still about 0.10, which matches the power numbers" conflates a prior with power at a
  +0.07 effect. Reword it.

### N7. MINOR: the P1 gate does not gate H2-M or P5–P10

- When P1 fails, the H2-M verdict and the comparative predictions are still computed and printed.
- Either gate them as well (set them to "NOT COMPARED") or state in §4 that only H2-R is gated.

### N8. MINOR: shallow copy of `events` in checkpoint records

- `{**events, "consolidated": …}` shares the `regrown_mods` and `min_utility` lists with the running dict.
- **Evidence.** In `mech_checks.log` C, the in-memory step-750 record showed two `min_utility` entries but
  `scorings = 1`.
- Run logs are correct, because `log()` serialises immediately. But `cmd_tune` writes `res` *after* training, so B5's
  rows in `tune.jsonl` will list the step-6,000 scoring in `min_utility` and `regrown_mods` but not in the counts.
  This is cosmetic, because lr selection uses only `val_ce`.
- **Fix:** `copy.deepcopy(events)` in the record.

### N9. MINOR: crash edges in `cmd_analyse` (pre-existing)

- If every seed of an arm diverges, `ok(a)[0]` raises `IndexError`.
- With fewer than 2 paired seeds, `ci()` hits `T975[0]` or `T975[-1]` and raises `KeyError`.
- Neither occurs with real data unless runs fail en masse. Guard them, or accept a loud failure.

## Was anything tuned on observed data?

**No.**
- Every R1 code change implements a fix the first review prescribed before any confirmatory data.
- τ, P, top-2, the 0.1 factor, the lr grid and the budgets are unchanged. 11,250 equals the old 0.75 × 15,000.
- The only observed data used so far is the §8 probe's val and train-subset accuracy, and nothing in R1 is chosen
  from it.

## Registration gate

- §8 still shows the pre-R1 probe: 44/44 regrowths, val 0.83 at 6k. R1 says it describes the defective B5.
- A probe of B0 and B5 at the R1 code is running now, writing to `scratch/h2e1v2_probe_r1/`.
- §8 must be replaced with its numbers, including the regrowth count, the 6k lag and the ms/step, before the status
  changes to PREREGISTERED.

## Overall verdict

**Register after fixes:**
1. **N1.** Attribution to data at the budgets that carry SUPPORTED, in both §4 and `cmd_analyse`.
2. **N4.** The H2-M outcome labels: FALSIFIED only per HYPOTHESES, plus NOT RULE-SPECIFIC.
3. **§8 filled with the R1 probe.**
4. **Disclosures and one-liners:**
   - N2 (bias-correction transient);
   - N3 (consolidation persists after 11,250);
   - N5 (999 and the absolute schedule in the §2 text);
   - N6 (the R1-rule power table; P4/P9 restated or knowingly kept);
   - P6's definition (finding 8);
   - the regrowth histogram in the summary (finding 7).
5. **Optional:** N7, N8, N9, and the literal `mean(B5 − best) ≤ 0` clause (finding 10).

None of these needs a rerun of the probe, and none changes training. N1 and N4 change only `cmd_analyse` and §4.
After they are made, a quick diff check is enough. A further full review is not needed.
