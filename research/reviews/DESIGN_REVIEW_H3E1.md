# DESIGN_REVIEW_H3E1: independent review of the H3-E1 design

- **Reviewer:** an independent subagent with no shared context. It did not write this design.
- **Date:** 2026-12-14.
- **Scope:** the experiment design and code, before any confirmatory result. Read:
  - `research/preregistrations/H3E1.md`, including §9 and A1;
  - `axiom/universe/ops.py` and `tests/test_ops_universe.py`;
  - `axiom/hrlr/models.py`;
  - `experiments/h3e1_hrlr.py` and `experiments/h3e1_mechanism.py`;
  - `research/observations/OBSERVATIONS_001.md` §O4.
- **What was run:** the unit tests and four scripts of a few seconds each, under `scratch/design_review_h3e1/`. No
  training was run. Nothing under `results/H3E1/` was read or touched. While I reviewed, the grid's tune jobs were
  running (PIDs 51753 and 51754, started 23:12).

Scripts and their outputs, all in `scratch/design_review_h3e1/`:
- `leak.py` → `leak.out`: leakage, duplicates and trivial-heuristic floors on the real splits (data seed 0).
- `retr.py` → `retr.out`: retrieval at random initialisation, parameter counts, a check of `paired()`, and the TP
  gradient path.
- `extra.py` → `extra.out`: data identity across commits, word classes, and the ceiling-variant overlap.
- `slotperm.py` → `slotperm.out`: the slot-permutation symmetry of H.

Every number below comes from one of these.

```
$ .venv/bin/python -m pytest -q tests/test_ops_universe.py
5 passed in 0.48s
```

---

## 1. Leakage: PARTIAL

**No literal leakage.** No test item outside T_iid appears in train, and no held-out combination appears in the TP
targets.

**Some splits are largely solvable by trivial non-compositional strategies.** This is a shortcut problem, not
leakage. It matters because the floor rule (A1.3) is set *below* these strategies (see §3).

Command: `nice .venv/bin/python scratch/design_review_h3e1/leak.py`

The heuristic columns assume the state is parsed perfectly. They are floors for T_comp, T_len3 and T_xdom, where the
state comes in a trained encoding. They are not floors for T_enc, where parsing is the thing tested.

```
[1] held rt/sr/tR: equal seen words: []          (the held pairs are new group elements)
    length-3 words whose permutation equals a seen (<=2, non-held) word: 32/64
split   dom       n  dupTok pairInTr  ident lastOp firstOp  drop1 anySeenW
val     bits   1000   0.998    0.898  ...
T_iid   arr    1000   0.383    0.412  ...
T_iid   bits   1000   1.000    0.890  ...
T_iid   graph  1000   0.263    0.107  ...
T_enc   *         -   0.000        -
T_comp  arr    1500   0.000    0.000  0.000  0.000   0.000  0.000    0.000
T_comp  bits   1500   0.000    0.824  0.129  0.347   0.202  0.486    0.824
T_len3  arr    1500   0.000    0.494  0.000  0.237   0.241  0.000    0.495
T_len3  bits   1500   0.000    0.957  0.235  0.362   0.363  0.541    0.957
T_xdom  graph  3000   0.000    0.340  0.269  0.067   0.058  0.104    0.387
[3] split-level floors (pooled): identity / last-op-only / first-op-only
 T_comp  identity 0.064  last 0.173  first 0.101
 T_len3  identity 0.118  last 0.299  first 0.302
 T_xdom  identity 0.269  last 0.067  first 0.058
[4] T_enc state-token sequences appearing as train input states: 0, in TP targets: 0 of 3000
[G] T_xdom identity-permutation words: ['Rr','rR','ss','tt'] 764/3000 = 0.255
[H] T_len3 arr/bits: items whose word reduces to a trained word's permutation: 0.495 / 0.497
```

Column meanings:
- **dupTok:** the exact token sequence occurs in train.
- **pairInTr:** the pair (state, answer) occurs in train under a different op word.
- **ident / lastOp / firstOp:** the answer obtained by applying no op, only the last op, or only the first op.
- **drop1:** an oracle that drops the best single op.
- **anySeenW:** some trained word gives the right answer on this state.

**Findings, split by split.**

- **T_comp, arr: clean.** The three held pairs are group elements that no trained word reaches. S5 acts freely on
  arrangements, so no (state, answer) pair of T_comp/arr occurs in train, and every trivial heuristic scores 0.
- **T_comp, bits: badly contaminated.**
  - 82.4% of the items have their (state, answer) pair in train under another word.
  - Applying only the last op scores 0.347.
  - The cause: bits has 32 states and large stabilisers.
  - Pooled over both domains, T_comp has a trivial floor of 0.173. The §9 probe value of T on T_comp (0.136) is
    *below* that floor.
- **T_len3: half of it does not test length-3 composition.**
  - 32 of 64 length-3 words reduce to the permutation of a trained word of length ≤ 2, for example `srR` = `s`.
  - About 49.5% of items in each domain use such a word.
  - Applying only the first op scores 0.30 pooled. The probe's T value of 0.187 is below that.
- **T_xdom: a quarter of it is the identity.**
  - 25.5% of the items use an identity word (`ss`, `tt`, `rR`, `Rr`). Copying the input scores 0.269.
  - The probes' 0.03–0.05 is therefore far *below* copying the input. "Near zero" means the 2-step graph latent
    leaves the decodable manifold, not merely that composition did not transfer.
- **T_enc: no token-level leak.**
  - 0 of 3,000 T_enc state sequences occur as a train input or a TP target. The guard works, and the unit test
    passes.
  - Bits contributes only **12** half-B states to T_enc and to retrieval.
- **T_iid and val are largely memorisation.**
  - Exact token duplicates of train make up 38% of arr items, 26% of graph items and 100% of bits items.
  - So Q1 and Q2 test fitting, not generalisation (this is acceptable for a positive control).
  - Choosing lr by val CE rewards fitting speed. This applies equally to every arm.
- **Val vs tests:** they are disjoint by construction in what they test. Val is used only by `cmd_tune`
  (`chosen_lr`), and no test split is evaluated during tuning (`train(..., ["val"])` in `cmd_tune`). PASS.
- **Data provenance across commits:**
  - `ops.py` changed at 23:13:33, after the tune jobs started at 23:12. The change is the H2-E1 reserve, off by
    default.
  - I checked that the data are identical: `[F] split hash current 779d31b3  at 9c73087 779d31b3`.
  - The tune rows and the run rows will record different commits. That is harmless, but the analysis should state
    it.
  - The repo is being edited while the grid runs (for example, an untracked `axiom/h2/`). `dirty` ignores untracked
    files.
- **Ceiling variant (A1.2):** 8.6% of its "T_xdom" items occur verbatim in its train (`[I]`). This is a fitting
  reference, as intended.

## 2. Confounds in the arm comparison: PARTIAL

### a. Same input?

- **T** reads `tokens` in full, including the op tokens, through its position embeddings.
- **H and V** read only `tokens[:k]` (the state), plus op ids from a separate embedding table. The number of
  transitions is fixed by `olen`.

So the iterated arms receive the op list already segmented and counted. The recurrence is wired to apply one shared
transition per op. This is the "iteration" ingredient by design, not a hidden leak. Still, the §2 sentence "all arms
read the same token sequence" overstates the parity.

Consequences:
- **H vs T (Q8, Q3) mostly tests the hard-wired recurrence.** In T_len3, T must place an "arr op" token at a position
  (14) that only ever held graph tokens in training. Train max op positions are arr 12/13 and bits 9/10
  (`leak.out [7]`).
- **Q3 is close to true by construction**, and Q8 is already probe-informed (A1.6).
- **No truncation:** the maximum length is 40 against `MAXLEN` 48.
- A negligible fraction of T_xdom (complete graphs in e2) puts T's second op at position 39, which T never saw in
  training (training max 38).

### b. H vs V (Q7, the clean test)

- Parameters are matched: H 174,533, V 177,650, T 173,637 (`retr.out [A]`).
- Steps and lr trials are matched.
- **Compute is not.** From the §9 probe, H costs 48.7 ms per step and V about 27 ms per step, so H gets about 1.8× V's
  compute.
- A1.5 adds a compute-matched pair only for H vs T. Q7, "the only test of the slot component", has no
  compute-matched counterpart. This can be added in analysis (H@10k vs V@20k), because accuracies are logged per
  checkpoint.

### c. Tuning

- Three lrs, scored by val CE at 6k steps on seed 100, then used to 20k steps.
- The rule is the same for every arm, and `chosen_lr` implements the A1.1 rule correctly: the key is
  `(-val_ce, -lr)`, and the larger key wins, so ties go to the smaller lr.
- Caveat: lr is chosen for fitting speed at 6k steps on data that is mostly memorised. Arms with different
  convergence speeds can be affected differently.

### d. TP loss as specified

- **Stop-gradient:** correct. The target is encoded under `torch.no_grad()`, so the denominator is a constant.
- **Gradient path:** the gradient reaches the encoder only through the prediction path (`retr.out [E]`:
  `grad reaches encoder: True`).
- **Scale invariance of the loss value holds:**
  ```
  c=1.0: mse/var = 3.0963
  c=0.1: mse/var = 3.0917
  ```
- **Deviation from the wording:** the code divides by the *mean* over dimensions of the per-dimension batch variance
  (one scalar). It does not divide each dimension by its own variance. Low-variance dimensions are therefore not
  up-weighted.
- **Collapse risk:** SimSiam-style, with no EMA. Total collapse is blocked by the CE through the same latent.
  Dimensional (low-rank) collapse is not blocked, and the §7 collapse ratio (total variance over mean square) would
  not detect it.
- **The guard creates a cross-encoding TP signal that only the TP arms receive.**
  - When an e3 input's post-op state is half-B, the target falls back to **e1**.
  - That is 2,012 of 26,889 TP items (7.5%). They reach 55 of 59 arr, 10 of 12 bits and 338 of 519 graph half-B
    states (`leak.out [5]`).
  - So TP arms are trained directly to map `T(E_e3(x), o) ≈ E_e1(o·x)`. This is a latent-level e3↔e1 alignment
    signal that H-TP and V-TP never get.
  - It is not a T_enc leak: e3 of half-B states never appears. But it **confounds Q10** (TP vs no-TP retrieval),
    and to a lesser degree the TP-vs-no-TP T_enc contrast.
  - It cannot be removed in analysis.

## 3. Scoring in `cmd_analyse` vs preregistration + A1: FAIL (fixable in analysis)

I read the code line by line.

**Correct:**
- Checkpoints: `last = max(...) = 20000` and `first = 3000`. The step loop is `1..max`, and a checkpoint at step k
  comes after k updates. No off-by-one.
- `paired()`: the t-interval with df = n − 1 is correct. `T975[4] = 2.776` (exact value 2.7764). A synthetic check
  reproduces the interval by hand:
  ```
  paired: ci [0.02579, 0.07021] wins True
  manual: [0.02579, 0.07021]
  ```
- Split names are correct.
- Q1–Q4 and Q9 match the preregistration.
- Q5 and Q6 use `wins` at 20k, with the floor override.
- Q11 implements A1.4 (opposite-sign CIs that exclude 0 at both 3k and 20k, over all 10 pairs).
- The compute-matched pair uses `paired(R, "H", "T", sp, 10000, 20000)` as A1.5 says.

**Defects:**
1. **Q7 and Q8 ignore the floor rule.**
   - Lines 310–311 sum `wins` over every listed split, including any split in `out["not_tested"]`. A1.3 says
     "Q7 and Q8 count only the splits that are tested".
   - A1 also does not say whether "≥ 2 of 4" becomes "≥ 2 of the tested splits", or what happens when fewer than 2
     are tested (NOT TESTED?).
   - This must be resolved by amendment before results are read.
2. **The floor rule's threshold is below the trivial baselines** (§1).
   - Every split has a trivial floor at or above 0.10: T_comp 0.173 (last op only), T_len3 0.30 (first op only),
     T_xdom 0.269 (copy the input).
   - So "every arm < 0.10" marks a split untested only when every arm is worse than a trivial heuristic. Clearing
     0.10 does not show that composition was tested.
   - Q5 and Q6 can hit on T_xdom simply because one arm learns "identity words leave the graph unchanged", which is
     25.5% of the split.
3. **Q11 rests only on T_xdom but is not floored.**
   - A1.3 names only Q5 and Q6. If T_xdom is "not tested", Q11 can still hit on tiny but consistent differences near
     zero.
   - Either floor Q11 too, or state explicitly that it is exempt.
4. **Q10 uses a raw comparison of means with no interval.**
   - §4 defines "A > B" as a paired CI excluding 0, but Q10 says "higher mean retrieval". As coded, a difference of
     0.001 is a hit.
   - Report both the literal reading and a paired-CI version over seeds. The per-seed retrieval values are in the
     `final` rows.
5. **Minor issues:**
   - Diverged seeds silently drop out of the means and of `paired()` (survivor bias). `n` is reported, so check it
     is 5.
   - `cpu_s` includes evaluation time at earlier checkpoints. The compute-matched pair should be checked against
     the logged `cpu_s`, not the 1.8× from the probe.
   - `summary.json` refuses to be overwritten, so a corrected analysis must write a new file.

## 4. Retrieval score (O4 visibility): PARTIAL

**Valid as a measure of "the encoder maps e3(x) close to e1(x)"**, with these problems:

- **It is not fair to H.**
  - Everything downstream of H's slots is invariant to permuting the slots: the transition is a transformer layer
    with no slot positions, and the readout is query attention over the slots.
  - Check (`slotperm.out [J]`): permuting the 10 slots changes the logits by at most `2.98e-07`, yet the flattened
    cosine is 0.805 even at initialisation.
  - So two encodings that H treats as *functionally identical* can score as far apart under flattened cosine.
  - Only the TP arms get a pressure toward a consistent slot order across encodings (from the e3→e1 cross targets in
    §2d). H-TP gets none. This biases Q9 downwards for H, and **biases Q10 (H vs H-TP) towards a hit.**
  - Use a slot-permutation-invariant similarity (Hungarian-matched slot cosine) as a co-primary measure.
- **The comparison level is not 1/|S|.**
  - At random initialisation, the e1 neighbour nearest to a graph e3 query is the **complement** graph for 40% of V
    queries, 32% of T queries and 11% of H queries:
    ```
    [C] V 0.401, T 0.324, H 0.106
    ```
  - The cause: the e3 non-edge tokens are literally the complement's e1 edge tokens.
  - Exact-state hits at initialisation are about 0 for arr and graph, and 0.03–0.06 for bits (`[B]`).
  - The graph score therefore starts from a structured anti-correct bias that differs by arm.
- **Bits has only 12 queries** (a resolution of 0.083), yet carries a third of the weight in Q9's mean.
- **T's mean-pooled latent is not what T's readout uses** (its readout attends to tokens). T's retrieval is not
  comparable. It enters no prediction, so exclude it from any claim.
- **Q10 is confounded** by the TP-only cross-encoding targets (§2d).
- **Relation to O4:** O4's visibility concerns recovering a hidden structure *S*. Here S is the S5 action, not the
  identity of the state. The retrieval score measures encoding invariance of state identity, which is a proxy at
  best.
  - A closer measure is equivariance retrieval: is the top-1 neighbour of `T(E(x), o)` among `E(all states)` equal
    to `o·x`? Also on graph after one op, the mechanism behind T_xdom.
  - It can be computed post hoc from the saved weights.

## 5. Mechanism script: PARTIAL

**The swap test computes what it claims.** The target is the ops of item i applied to the state of item perm[i].
`follows_original` excludes pairs with the same state. Because the action is a bijection, x ≠ y implies
ops(x) ≠ ops(y).

**But it is close to a tautology for these architectures.** In H and V the transitions see only W and the op id,
with no other path from the input. So "follows_partner ≈ accuracy" and "follows_original ≈ 0" hold by construction:
swapping W is the same as feeding (y, ops_i) as input. The test cannot show that the transition is generic over
states in any sense beyond the wiring.

**Minor issues:**
- `follows_partner` includes pairs with the same state.
- Partners come from one shared RNG, so they are not paired across models.
- §7's "collapse check at each checkpoint" cannot be done, because weights are saved only at 20k. The script
  computes it at the final checkpoint only.

A non-vacuous replacement is the equivariance retrieval from §4.

## 6. Other issues: PARTIAL

- **Interpretation rule for a Q7 miss.** "Q8 hits, Q7 misses → recorded as a negative result for the slot
  component" over-reads a non-significant paired t-test with n = 5 and df = 4. A miss shows only that no advantage
  was detected. Calling it a negative result needs an interval that excludes a pre-stated meaningful effect.
- **Ceiling (A1.2):** "if they reach high accuracy" has no number. Fix one (for example ≥ 0.8 on graph 2-op) before
  the ceiling runs finish.
- **Pooling across domains:**
  - Pooled T_comp and T_len3 mix a clean domain (arr) with a shortcut-ridden one (bits).
  - Per-domain accuracy is logged at every checkpoint (`exact()` returns `arr` and `bits`).
  - So arr-only versions of the Q7 and Q8 comparisons can be computed without rerunning.
- **No literal truncation, divergence-handling or overwrite bugs found.** The `run` refusal and the model SHA-256
  work as A1 states.

---

## Required changes before results are interpreted

All of these are **fixable in analysis**, ideally as amendment A2 written before any confirmatory row is read.

1. **Filter Q7 and Q8 by `not_tested`** (A1.3), and state the rule when fewer than 2 splits are tested.
2. **Fix the floor rule.**
   - Report the per-split trivial floors next to every accuracy: T_comp 0.173 pooled (arr 0.000, bits 0.347);
     T_len3 0.30 pooled; T_xdom 0.269.
   - Decide whether "tested" means "some arm clears the trivial floor", not 0.10. If 0.10 is kept, every claim of
     transfer must still be read against these floors.
3. **Decide whether Q11 is floored** like Q5 and Q6.
4. **Report Q10 with paired CIs over seeds** as well as the literal mean comparison. Caveat any Q10 hit as possibly
   produced by the e3→e1 TP fallback (§2d) and by slot-order pressure (§4).
5. **Report arr-only results for T_comp and T_len3** (already logged) as the primary composition evidence. Pooled
   results are secondary.
6. **Add a compute-matched H@10k vs V@20k comparison** for Q7. Check the 1.8× ratio against the logged `cpu_s`.
7. **Fix the A1.2 ceiling threshold** numerically.
8. **Rephrase the Q7-miss interpretation rule** as "no advantage detected", unless an equivalence bound is stated.
9. **Write any corrected analysis to a new file**, because `summary.json` refuses to be overwritten. Note in the
   report that tune and run rows carry different commits with identical data (hash 779d31b3).

**Post hoc from the saved 20k weights (no retraining; final checkpoint only):**
- T_len3 split into new and reducible group elements.
- T_xdom split into identity and non-identity words.
- T_iid deduplicated against train.
- Retrieval with slot matching for H.
- Equivariance retrieval.

**Needs retraining (not fixable in analysis):**
- Removing the TP cross-encoding confound: drop TP on the e3 → half-B items instead of falling back to e1, or give
  every arm the same cross-encoding targets.
- Any per-item breakdown at 3k or 10k.
- The §7 collapse check at each checkpoint.
- Confirmatory runs have not started (the grid is still tuning), so the guard could still be changed now at the cost
  of rerunning tuning. Otherwise carry it as a caveat on Q10.

## Optional suggestions

- Divide the TP loss by each dimension's own variance, or say "mean variance" in the text. Add an effective-rank
  statistic to the collapse check.
- Replace the swap test with equivariance retrieval and a mid-sequence latent check on graph.
- Report retrieval per domain with its number of queries (12 for bits), not only the mean of three domains.
- Mark Q3 as close to guaranteed by construction (T never sees a third op, or arr op tokens at position 14).

## Verdict: sound with caveats

**The deciding test:** does scoring any of Q1–Q11 need something that only a rerun can provide?

- **No.** Every scoring defect (Q7/Q8 floor filtering, the floor level, Q11 flooring, Q10 intervals, arr-only
  results, compute-matched H vs V) can be fixed from the logged per-domain, per-checkpoint accuracies and the per-seed
  retrieval values.

**The one confound that cannot be fixed in analysis** is the TP-only e3→e1 cross-encoding target. It limits what Q10
(and the TP side of T_enc) can mean, but it does not invalidate the scoring.

**Caveats:**
- (a) Required changes 1–9 must be made before results are read.
- (b) Q10 and Q9 carry the cross-target and slot-order caveats.
- (c) The pooled T_comp, T_len3 and T_xdom numbers must be read against the trivial floors (0.17 / 0.30 / 0.27),
  not against 0.10 or chance.
- (d) Q3 and Q8 mostly test the hard-wired recurrence; Q7 (best on arr only and compute-matched) is the informative
  test of slots.
- (e) The swap test is close to a tautology.
