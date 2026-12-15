# H3-E1b preregistration: why the transformation-prediction loss destabilises HRLR training

Status: **PREREGISTERED**. Written 2026-12-14, **before any H3-E1 confirmatory result was seen**. The only
observation behind it is H3-E1's lr-tuning trials (val only, seed 100, 6,000 steps):

| arm | lr 3e-4 | lr 1e-3 | lr 3e-3 |
|---|---|---|---|
| H (TP on) | val exact 0.63 | 0.42 | 0.02 |
| H-TP (TP off) | 0.91 | **0.99** | 0.65 |
| V (TP on) | 0.18 | 0.67 | (pending at commit) |

The V row was seen **after** B7 was first drafted and **before** this file was committed. It suggests that the
impairment is not specific to slots: B7's prior of 0.6 is now too high, and I would put it at about 0.35. The prior
is left as drafted, and the shift is recorded here.

The H3-E1 sizing probe (seed 0, lr 1e-3) had H at 0.97 at 6,000 steps. So H is seed-sensitive, and on at least one
seed the TP loss slows or breaks in-distribution learning.

This is a **separate experiment**, as the PI asked. H3-E1 is not modified.

## 0. Question

Why does adding transformation prediction (TP) to the slot workspace slow or destabilise learning? Each candidate
mechanism has one intervention that should remove the impairment if, and only if, that mechanism is the cause.

| id | mechanism | intervention (cell) | expected if the mechanism is the cause |
|---|---|---|---|
| M1 | **gradient conflict.** The TP gradient reaches the encoder and pulls it toward latents that are easy to predict, not easy to decode | C3: the TP prediction uses `encode(x).detach()`, so only the transition learns from TP | C3 behaves like H-TP |
| M2 | **moving target.** The target is the current encoder under stop-gradient, and it moves every step | C4: the target comes from an EMA copy of encoder and slots (decay 0.99), as in BYOL/JEPA | C4 behaves like H-TP |
| M3 | **normaliser blow-up.** The loss is divided by the batch's target variance; early, or under collapse, that is small and the loss scale explodes | C5: divide by a running (EMA 0.99, detached) estimate of the variance | C5 behaves like H-TP |
| M4 | **plain weight.** TP is an extra objective that competes for capacity or steps | C2: λ = 0.1 | C2 behaves like H-TP, and C1 is only slower, not failing |

**Controls:**
- C0 = H-TP (λ = 0);
- C1 = H (λ = 1, as in H3-E1);
- C6 = V (vector latent, λ = 1) and C7 = V-TP: is the impairment specific to slots?

## 1. Protocol

- **Data:** OPS-1, the same config as H3-E1 (`configs/h3e1.json`), data seed 0.
- **Learning rate:** 1e-3 for every cell. This is the lr at which H-TP succeeded and H failed in tuning, so it holds
  lr fixed while the mechanism varies.
- **Seeds:** 11–16, six per cell.
- **Checkpoints:** 1,000, 2,000, 4,000 and 8,000 steps. Otherwise as in H3-E1 A2, including same-encoding TP targets.
- **Gradient diagnostics** (C1–C5, C6), at steps 250, 500, 1,000, 2,000 and 4,000, on one batch:
  - the cosine between ∇CE and ∇TP restricted to the encoder parameters;
  - the norms of each;
  - the TP loss;
  - the target-variance denominator.

## 2. Outcomes

- **Failure:** val exact-match < 0.90 at 8,000 steps.
- **Speed:** the first checkpoint with val ≥ 0.90, or "never".
- **Also reported per cell:** val CE, and T_comp and T_len3 primary-subset accuracy at 8,000 steps (exploratory: TP
  may help generalisation even if it slows learning).
- **Decision rule for a mechanism:** a mechanism is **implicated** if its cell's failure count is ≤ C0's + 1, and C1's
  failure count is ≥ C0's + 2. If C1 does not fail at least 2 more seeds than C0, the impairment did not replicate.
  That is reported, and no mechanism is scored.

## 3. Predictions (priors)

| id | prediction | p |
|---|---|---|
| B1 | The impairment replicates: C1 fails ≥ 2 more seeds than C0 | 0.6 |
| B2 | M1 implicated (C3) | 0.4 |
| B3 | M2 implicated (C4) | 0.35 |
| B4 | M3 implicated (C5) | 0.25 |
| B5 | M4: C2 (λ = 0.1) fails no more than C0 + 1 | 0.6 |
| B6 | In C1, the mean encoder gradient cosine (CE vs TP) over steps 250–1,000 is negative | 0.45 |
| B7 | Slot-specific: C6 (V, λ = 1) fails no more than C7 + 1 | 0.6 |

Several mechanisms can be implicated at once. The report states which, and does not pick a single story.

## 4. Use of the result

The intervention that removes the impairment, if any, becomes a candidate for the next HRLR iteration (H3-E2).

**H3-E1's own predictions are scored as preregistered, whatever H3-E1b finds.**

## 5. Cost

About 48 runs × up to 8,000 steps.
- H cells: about 6.5 min each alone, about 9 min with 2 jobs.
- V cells: about 3.5 min.
- **Total:** about 3 h of 2-job wall time.
- **Order:** after the H3-E1 grid, sharing slots with H2-E1.

## Addendum N1 (2026-12-15 04:01, after H3-E1's confirmatory results and before any H3-E1b TP cell had run)

*Correction: this heading first said "~04:30", a guess. The authoritative time is commit c1c7f42 at 04:01:24. The first C1 file (`run_C1_s11.jsonl`) was created at 04:02:52, so the order is as claimed.*

**What was seen.** Only C0 seed 11 (λ = 0, no TP) had any H3-E1b data. H3-E1 had finished. A light scratch check
(`scripts/h3e1_gapcheck.py`, output `results/H3E1/gapcheck.txt`) on its saved models found the following.

- **The batch variance blows up in TP arms.** The TP denominator is the target's per-dimension variance, averaged
  over a batch that mixes all three domains.

  | arm | mixed-batch latent variance |
  |---|---|
  | H | about 5.5–7.6 × 10³ |
  | V | about 1.9–3.9 × 10⁸ |
  | H-TP | about 6 |
  | V-TP | 0.2–0.5 |

- **Within a domain, TP has not learned to predict.** For H, the within-graph variance is about 0.3. On graph
  training items, the transition's error relative to graph's own variance is about 2.0–2.4. So the normalised TP
  training loss of about 10⁻⁴ is reached without learning within-domain prediction.

**New candidate mechanism M5, normaliser exploitation.** Inflating the between-domain spread of the latent shrinks
the normalised TP loss without making the transition predict anything. The giant latent scale would then slow and
destabilise CE learning. M3 as written assumed the opposite direction (a *small* denominator). These are added
predictions only. The preregistered cells, outcomes and decision rule above are unchanged.

| id | prediction (scored at H3-E1b analysis) | p |
|---|---|---|
| N1a | In C1, the logged `var_den` grows by ≥ 100× between step 250 and step 4,000, in ≥ 4 of 6 seeds | 0.7 |
| N1b | C3 (TP cannot reach the encoder, so the encoder cannot inflate the spread) has ≤ C0's failures + 1. That is, M1's cell clears whatever the cause, because it also removes the exploit | 0.6 |
| N1c | C5 (EMA normaliser) does **not** clear: its failures are ≥ C0's + 2. The running normaliser is still a mixed-batch variance, so it is still exploitable | 0.55 |
| N1d | C6 (V, λ = 1) shows the same growth as N1a | 0.65 |

**Interpretive consequence, fixed now.** If N1a and N1b hit, a C3 "pass" is not by itself evidence for M1 (gradient
conflict). C3 removes both M1 and M5, so the two cannot be told apart in this design. A follow-up would separate
them with a per-domain-centred or scale-fixed (LayerNorm or unit-sphere) TP.

## Note N2 (2026-12-15, after REVIEW_H3E1, before any H3-E1b analysis; no H3-E1b result has been read)

REVIEW_H3E1 (Attack 3) found that N1's description of M5 is incomplete.

- **The blow-up has one shape.** In every TP model checked, ≥ 99.9% of the latent variance lies along one principal
  direction, and the blow-up hits **1–2 domains per seed**.
- **Where it lands varies.** It is mostly between domains in H s2, V s1 and V s2, but within one domain (bits) in
  H s1.

**M5 is therefore restated as: "TP's batch-variance normaliser is inflated by a rank-1 scale blow-up of one or two
domains' latents."**

- **What does not change.** N1a–N1d are unchanged and remain the scored predictions. They concern the growth of
  `var_den` and which cells clear, and do not depend on the between/within distinction.
- **What does change.** The follow-up remedy "per-domain-centred TP" would not close the within-domain form. A
  scale-fixed latent would close both forms.
