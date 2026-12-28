# FARORDER independent review · 29 December 2026

**Established with caveats. The registered transfer test fails.** Sharing a model and a set of steps between two already studied corpora did not produce the required improvement from the BRIDGE29 learner. The popularity correction helps some metrics on this corpus. No inference about solving problems, absent partners, new observations or novelty.

## Reproduction

- **PASS, direct replay.** From repository root, `python3 -B experiments/bridge29/transfer.py` matched results/FARORDER/transfer.log byte for byte. Its final line was `reference batch29 ratios [1.01399911 1.00108897] gate False`. Zero stderr bytes. The three original .npy files under the local cache matched all SHA-256 values in source.log. I did not run snapshot.py into its exclusive output or regenerate states.
- **PASS, independent reconstruction.** Local scratch/bridge29-review/transfer/check_permutation.py uses the raw caches and THREE1 states without importing project code. I rebuilt cosine scores, fit ridge by augmented least squares with unshuffled training columns, sorted each row independently, and averaged by law. Maximum absolute differences from scores.npz were 8.0 × 10^−14 batch and 4.7 × 10^−15 prior. All sixty displayed metrics match to their printed precision. Independent query and candidate permutations left learned and discounted scores unchanged after undoing permutations within 10^−10. Zero stderr bytes on check and permutation runs. Local scripts, logs and additional input hashes are under scratch/bridge29-review/transfer/. The SHA-256 of scores.npz is `6f1f48902904b126961648ce12d9ea0f41a4f4e1954f92522688bb99b0b2d8b6`.
- **PASS, indices.** The 210 merged entries agree as whole records with 210 distinct union entries (indices 0 through 209 out of 219). Steps 0,8,15,29 correspond to positions 0,1,2,4. The last snapshot loop iteration therefore leaves step 29 in a,b for prior scaling. The 553 old scale indices are distinct. I used the archived list, without rederiving its selection. Parsing reviewer marks keyed by law number rather than line order gave exactly the stored low mask. Four of the five told indices are in the merge, leaving 206 questions from 48 laws. The strict 110 cover 42 laws.
- **PASS, controls.** Perfect ranking gave (1,1,1). Reversal gave (182.43187,182.29095,0) on all eligible queries. A single scrambled prior gave geometric 34.80463 and 38.68790 for all and strict. With the old answer-dependent mask I got 6.618056 and 9.386678 arithmetic versus targets 6.6 and 9.4. The current mask removes 326 directed pairs relative to that archive across 210 rows. Historical means are not today's prior baseline.

## Scope and attacks

**PASS, label use within the specified design.** Both ridge fits use only BRIDGE29 training pairs. The wrong fit cyclically changes every match within kind, retaining coarse topic information. On INNER5 the current pool uses only fields and the name stems of *both* items. The old mask depends on law agreement and is confined to the archive check. The scorer sees no target-law membership feature. The labels define correctness and evaluation groups. The target collection and the merge were curated with knowledge of the laws. All fields, names and the whole collection are assumed available. The score matrices include all 210 question and library rows before filtering. The adjustment uses each candidate's ten highest similarities among field- and name-compatible questions, including the current question where applicable. This is a batch procedure. Each question has a same-situation library record excluded by field, and **every question has 1–7 valid true partners**. There is no one-to-one assignment, but no test of recognizing a missing match either.

**PASS, registered decision.** Entries below are law-balanced. First average within each represented law, then across those laws. Geometric tries exponentiate mean log rank. For words only, 26 eligible rows (20 strict) had ties at the best true score. The log is taken after averaging rank within a random tie order. That differs in principle from averaging log rank over tie orders. No main hidden score had such ties.

| Score | Geometric all | Geometric strict | Arithmetic strict | Top one strict |
|---|---:|---:|---:|---:|
| Prior 29 | 3.15457 | 4.43330 | 9.11383 | .21298 |
| Batch 29 | 3.12600 | 4.37603 | 9.14949 | .21298 |
| Learned | 3.16976 | 4.38079 | 9.37766 | .25743 |
| Wrong training | 3.17843 | 4.33020 | 8.58526 | .22846 |
| Discount prior 29 | 3.04405 | 4.27907 | 9.28719 | .28543 |
| Discount learned | 3.09110 | 4.33270 | 9.82341 | .30408 |

Batch 29 is the best fixed geometric reference on both sets. Learned is slightly worse on both, far from 10% lower strict tries. It also loses to wrong training on strict. A higher strict first-place rate does not meet the gate. The secondary discount improves geometric tries and top one for each underlying score on each set. Strict arithmetic tries worsen for both. The discount on step 29 uses **prior** scaling. This comparison does not establish a general gain in mean cost.

No external action, timing verification of registration, new corpus, refit of the underlying language model or publication search.
