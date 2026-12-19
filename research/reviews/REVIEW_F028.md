# Independent review of F028 (H1-F: cross-domain transfer of K = 2 reading policies, all costs counted)

Reviewer: independent agent with no shared context. Date 2026-12-18 (local), i.e. 2026-12-19 GMT. Reviewed commits
c96cc97 (prereg), f60dbce (stamps) and 78b4e06 (code, run, reading). Scratch output is in `scratch/review_f028/`:
`run.jsonl`, `posthoc.txt` (replays), `indep.py`/`indep.out`, `witness.py`/`witness.out`,
`firstleaf.py`/`firstleaf.out`, `alltrees.py`/`alltrees.out`, `costs.out`. I modified no existing file.

## Overall verdict: ESTABLISHED WITH CAVEATS

Three things stand:
- **Every registered number replays byte for byte.**
- **Q3 is negative,** even under the accounting most favourable to transfer.
- **No cross-domain signal beats a generic threshold-policy null.**

Four reported quantities are wrong or depend on a convention and must be corrected (list at the end):
- the cost multipliers ("6.7–25×");
- the witness counts and the C6 outcome;
- the Poisson p ≈ .08;
- the "20–100×" enrichment factor.

"Closes this map class" survives only in a scoped form, resting on a post hoc null.

## 1. Replay and provenance

|item|verdict|evidence|
|---|---|---|
|replay `f028_transfer.py`|**PASS**|Output into `scratch/review_f028/run.jsonl` is byte-identical to `results/F028/run.jsonl` (sha256 `0b65f5cd…57f6`). stderr is empty. Runtime 1.7 s.|
|replay `f028_posthoc.py`|**PASS**|Byte-identical to `results/F028/posthoc.txt` (sha256 `c959396d…168a`). Runtime 2.3 s.|
|stamp hashes the prereg|**PASS**|sha256 of `F028.md` in the working tree and at c96cc97 is `8a2beca0…97a1`. This equals the message imprint in `request.tsq` and in both replies. The prereg is unchanged since c96cc97.|
|stamp signatures (offline)|**PASS**|`openssl ts -verify -queryfile request.tsq -CAfile /etc/ssl/cert.pem` returns `Verification: OK` for both DigiCert (genTime 2026-12-19 03:30:12 GMT) and Sectigo (03:30:13 GMT). No network was used.|
|stamp before run|**PASS, scoped**|Commit order: prereg 22:30:12 −0500 (= the DigiCert genTime), stamps 22:30:13, code+run+reading 22:31:53. File birth times agree: the code was born 22:30:52, `run.jsonl` 22:30:52–53 (consistent with the 1.7 s runtime), `READING.md` 22:31:53. Caveats: the stamp covers only the prereg; the analysis code is unstamped and appeared 40 s after it. Git and file times are not cryptographic evidence. Nothing in the prereg needed outcome knowledge, since the A, M and N values it cites come from F024–F027.|

## 2. Independent recomputation (own code, `scratch/review_f028/indep.py`, no repo imports)

|quantity|mine|reported|verdict|
|---|---|---|---|
|T2 (G2 CAP34, g = 8): \|X\|, K = 2 adaptive A, M, N|7056, **4, 4**, 6|7056, 4, 4, (6)|**PASS**|
|T3 (F010 n = 5, full grid): \|X\|, A, M, N|1287, **28, 28**, 40|1287, 28, 28, (40)|**PASS**|
|also S_F, T1, S_S: A, M, N|14,14,18 / 5,5,8 / 5,4,6|same|**PASS**|
|canonical optimal source trees|S_F: read 1, then branch [2,2,0,0,0,0,0,0,0]; S_S: read 1, then branch [0×7,2,2]|same|**PASS**|
|(b) certified maps for S_F(4,2,8) → T2|**4 of 240**; 120 distinct trees; **2 distinct certified trees**; 236 suboptimal|4 of 240, distinct 120, worse than A 236|**PASS** (but see the duplicates point below)|
|other pairs: S_S→T2, S_F→T3, S_F→T1, S_S→T1|4 (2 distinct), 2 (1 distinct), 0, 0|4, 2, 0, 0|**PASS**|
|(c) threshold-policy (single-switch) null on T2|**exact: 10/480 = 2.083%**|2.0% (Monte Carlo)|**PASS**|
|switch null on T1, T3 (exact)|4/480 = 0.833%; 1/480 = 0.208%|0.78%, 0.19%|**PASS**|
|uniform-random-tree null (exact)|T1 0.0049%, **T2 0.117%**, T3 0.00015%|T1 0.02%, **T2 0.04%**, T3 0% (1, 2 and 0 hits in 5,000 samples)|**PARTIAL.** T2's Monte Carlo value is low: 2 hits observed against 5.9 expected. Every Q1 verdict still passes the 3× rule against the exact value (F010→T2: 1.67% against 0.117%, 14×).|

The exact switch null is the right reference here. Averaging the orbit of a uniformly random switch tree over σ and
the flip gives the uniform distribution on switch trees, so the post hoc Monte Carlo estimates the fraction of
switch trees that are optimal.

## 3. Attack points

### 3a. Cost model: PARTIAL

- **"Exact solve = C(n,K)|X| rows": PASS as a unit count.** The memoised solver needs the leaf loss of every
  (unordered pair, value cell), and those fibres partition X once per pair. Evaluating one policy costs |X| rows. The
  same leaf rule is used in both arms. Smarter exact solvers would only make transfer look worse.
- **"Certifying through M costs as much as the exact solve": PASS.** M = max_x min_S L(fibre_S(x)) touches every
  (S, cell) that occurs, which is the full table. The prereg's follow-on phrase, "certified transfer can then save at
  most a constant factor", is loose. Through M the saving is negative: you pay the full table plus the tries.
- **The reported multipliers are not robust: FAIL as stated.** The witness term in `cost_rows` is a sequential,
  uncapped scan of one worst leaf, adding Σ_S|fibre_S(x)| per input. Recovered as `cost_rows − E_tries·|X|`, it is
  9.3× the exact table for F010→T2, 4.0× for S_C→T2 and 2.4× for S_F→T3. No rational solver keeps scanning past
  the table's cost.
- **The maps come in duplicate pairs.** The source tree uses only 3 coordinates, so 240 maps give 120 distinct
  trees, and every certified count is doubled. An agent that drops duplicates needs (121)/(c/2 + 1) tries.
- **Biases in the other direction:**
  - "Certified" is decided against the oracle M, never computed by the transfer arm.
  - Witness attempts on the uncertified maps are never charged.
  - The cost of solving the source is excluded.

  All three favour transfer.

  Recomputed (`costs.out`; ratio to the exact solve):

  |pair|reported|tries only, 240 maps|tries only, 120 distinct|tries + witness capped at the table, 120 distinct|
  |---|---|---|---|---|
  |S_C→T2 (same domain)|6.66|2.68|**2.42**|3.42|
  |S_F→T2 (cross-domain)|14.1|4.82|4.03|5.03|
  |S_F→T3 (within domain)|10.4|8.03|6.05|7.05|
  |no certified map (tries + fallback)|25|24 + 1|**12 + 1 = 13**|13|

  **Q3 = "no" holds on the tries term alone: at least 2.4× dearer everywhere.** The range "6.7–25×" is wrong at
  both ends. A defensible range is about 2.4–13× with duplicates dropped, or 2.7–25× with the 240-map count.

### 3b. Transferred-tree construction: PASS
- σ ranges over injections, and there is one flip: |Φ| = 240.
- The second read for observed target value w is σ(i1(g − w)) when flipped and σ(i1(w)) otherwise. This is "map
  the observed value back".
- The source tree is the lexicographically first optimal first read, then the lowest-index best second read, as
  registered.
- The default branch for unseen values is the lowest index ≠ i0. It never matters for the transferred sources: no
  source first-read coordinate has unseen values. On target T2, values 7 and 8 of a2 are unseen; they are simply
  skipped in the policy value, which is correct.

### 3c. `tree_value`: PASS for the value, PARTIAL for the witness leaf
- Operator precedence is right. The right-hand side uses the old `best`, so `worst` tracks the first (v, w)
  attaining the strict maximum.
- The value matches my independent implementation on every pair checked.
- **It records only one worst leaf.** The certified T2 trees have 4–9 tied worst leaves, and the witness test
  examines only the first.

### 3d. The witness shortcut and C6: FAIL as reported
- Checking every worst leaf (`witness.out`), **all 9 distinct certified trees (18 of 18 maps) have a witness
  input.**
- Using the code's first-leaf convention (`firstleaf.out`) I reproduce the reported 0 of 4 for F010→T2, 8 of 8 for
  S_C→T2 and 2 of 2 for S_F→T3. So "10/18" and "0/8 on T2 from F010 and from the wrong source" are artefacts of the
  convention.
- The prereg says "some input in the policy's worst leaf". When leaves tie, the natural reading is any worst leaf.
  Under it, C6 resolves **yes** (≥ 80%).
- The cheapest witness costs 1,528 rows on T2 and 498 on T3, about 2–4% of the table. That is an oracle minimum,
  not a search cost.

### 3e. The post hoc threshold null: PASS (fair, and honestly labelled post hoc), with additions
- `READING.md` labels it post hoc and says that C4's miss motivated it. The comparison is fair: the same map class,
  and a shape class (one switch) that all three sources share.
- **Stronger and simpler fact, not in the reading:** orbit(S_F) equals orbit(S_S) as a set of target trees
  (verified). S_F's canonical tree is S_S's tree flipped. So the cross-domain "hit" on T2 (C2) and the wrong-source
  "miss" (C4) are one object by construction, and the wrong source is not a different policy at all. This should
  head the C2/C4 discussion.
- "Entirely the generic threshold shape" is too strong. Shown: S_F→T2 certifies at 1.67%, which is
  indistinguishable from (below) the exact switch null of 2.08%. S_C→T2 certifies 4 distinct trees of 120 against
  2.5 expected under the switch null (Poisson P(≥4) ≈ .24).
- **Poisson p ≈ .08 for S_F→T3 is wrong.** The 2 certified maps are 1 distinct tree, so the count is 1 of 120
  against an exact switch null of 0.208%: λ = 0.25, P(≥1) ≈ **.22**. The ratio "4.4×" becomes 4.0× against the
  exact null.
- **"Threshold policies are 20–100 times more likely to be optimal" is wrong.** From the exact nulls it is about
  **18× on T2, 170× on T1 and 1,400× on T3**.

### 3f. Do all optimal source trees change "closes"? Checked (`alltrees.out`)
Only the canonical source tree was registered. I enumerated every K = 2-optimal tree:
- S_F has 2 optimal trees, S_C 64 and S_S 8.
- Their union orbits certify at: S_F→T1 0%, S_F→T2 0.56%, S_F→T3 0.56%, S_C→T2 2.3%, S_C→T3 0%, S_S→T2 1.7%,
  S_S→T3 0.21%.
- None exceeds the exact switch null of the target (T2 2.08%, T3 0.21%) by a meaningful factor. The cross-domain
  pairs are at or below that null, or at 0.

So the negative extends to all optimal source trees for these cells at g = 8.

### 3g. Forecast scores: PASS (with a C6 note)
- Brier: (.4² + .75² + .5² + .55² + .3² + .5² + .4²)/7 = 1.775/7 = **.2536 ≈ .254**, correct.
- "3 of 7" counts directional hits (C1, C5, C7), with the two p = .5 forecasts counted as not hit. This is
  consistent with the convention in earlier readings.
- If C6 is re-resolved to yes, the Brier is unchanged (p = .5) and "3 of 7" is unchanged. Only the outcome column
  changes.
- C1 holds trivially against a null of 0. C2 is correctly marked "yes by the rule as registered".

### 3h. Wording: PARTIAL
- **Q1:** "no source-specific structure was found" across domains is supported, and the orbit identity strengthens
  it. Two cross-domain pairs (S_F→T1, S_C→T3) are genuine registered negatives (0/240).
- **Q2: "Yes, by try-and-verify" overstates.**
  - The map class and the source policy were fixed by hand.
  - Verification in the run used the oracle M.
  - What is found cross-domain is not source-specific.

  Better: "a certified policy can be found by enumerating a hand-chosen 240-map class and checking each candidate.
  A one-input witness exists for every certified tree (any worst leaf). But the cross-domain finds are the generic
  threshold policies, not structure carried from the source."
- **Q3:** the conclusion is right. The numbers need replacing (3a), and "the cheaper one-input certificate worked
  for 10/18" should read 18/18 (any worst leaf).
- **"It closes coordinate-plus-orientation maps of K = 2 policies between these domains" claims more than was
  registered.** Under the registered Q1 rule, one cross-domain pair passed (C2 yes), so the prereg's closure rule
  ("Q1 negative cross-domain … closes this map class") was not triggered. The closure rests on the post hoc switch
  null. A defensible wording: "Post hoc, for these cells at g = 8 and K = 2, and for all optimal source trees, no
  cross-domain pair certifies above the generic threshold-policy rate. This is strong evidence against this map class
  carrying source-specific structure; it is not a registered closure."
- **"Unchecked transfer returns a suboptimal policy for 236/240 maps" on fixed-total routes:** S_C→D3 gives 240/240.
  Write 236–240/240.
- **Note:** D3 is the same cell as S_S, so S_S→D3 is a self-transfer. Its 4 optimal maps include the identity, which
  makes it an incidental positive control for the construction.

## 4. Prior-art citations: NOT RUN
- Ravindran & Barto (MDP homomorphisms), Taylor, Kuhlmann & Stone 2008 (MASTER) and Abel, Hershkowitz & Littman
  2016 are cited at abstract level in the prereg.
- No local copies exist (searched `research/`), and network access was not permitted.
- The F001 §3 and X-series references are in-repo and were not re-reviewed here.

## Required corrections (append to `READING.md` on the record; do not edit history)
1. **Cost multipliers.** Replace "6.7–25× dearer" with: "at least 2.4× dearer in every pair on the tries term
   alone, counting 120 distinct trees. Up to 13× when nothing certifies (25× counting duplicate maps)." Also state:
   - the witness term was an uncapped sequential scan, 2.4–9.3× the full table;
   - certification used the oracle M;
   - failed-map witness attempts and the source solve were not charged.

   Q3 "no" is unchanged.
2. **Witness and C6.** "10/18 (0/8 on T2 from F010 and the wrong source)" is an artefact of checking only the first
   of several tied worst leaves. Under any worst leaf it is 18/18, and C6 resolves yes. The Brier .254 and "3 of 7"
   are unchanged.
3. **Distinct trees.** Each certified count is a doubled count of distinct trees: 4 → 2, 8 → 4, 2 → 1. The Poisson
   p for S_F→T3 is ≈ .22, not .08, and the ratio is 4.0× against the exact switch null.
4. **Enrichment.** Replace "20–100 times" with about 18× (T2), 170× (T1) and 1,400× (T3), from the exact nulls.
   Report the exact uniform null on T2 (0.117%) next to the Monte Carlo 0.04%.
5. **Orbit identity.** Add that orbit(S_F) = orbit(S_S) on every target, because S_F's tree is S_S's tree flipped.
   C2's hit and C4's miss are the same set of policies.
6. **Scope "closes".** State it as a post hoc negative for these cells at g = 8, K = 2, covering all optimal source
   trees (checked in this review), and not as the registered closure. Replace "entirely the generic threshold shape"
   with "indistinguishable from the generic threshold rate".
7. **Q2.** Rephrase as in 3h.
8. **Minor.** "236/240" → "236–240/240". Note that D3 = S_S, so S_S→D3 is a self-transfer.
