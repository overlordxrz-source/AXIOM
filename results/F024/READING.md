# F024 reading: does a saddle point predict where adaptive reasoning pays? (NOT reviewed)

Prereg stamped 23:37:29 GMT. Blind predictions stamped 23:38:47 GMT, after computing M and N only. Code:
`experiments/f024_saddle.py`, `f024_blind.py`. Summary in `summary.txt`.

M (hardest single input met with its best fixed set) ≤ A (adaptive) ≤ N (best fixed set). M = N forbids a gain
(proved; standard min–max).

## Main run
|family|cells|sandwich violations|no-gain cells with a saddle|no-saddle cells with a gain|gap cells with A = M|
|---|---|---|---|---|---|
|S: shortest paths, G1 and G2 × BOX/ORD/SUM|18|0|16/16|2/2|1/2 (G2 SUM g=8: M 4/8 < A 5/8 < N 6/8)|
|F: discretised F010, 20 cells|20|0|2/2|18/18|**18/18** (A = M in all 20)|
|B: Boolean, worst case, 10,560 instances|10,560|0|8,190/8,874|1,686/2,370 (71%)|1,686/1,686 (automatic for 0/1 loss)|

## Blind step (new couplings on G2, predictions fixed from M and N alone)
|coupling|g|M|A|N|prediction|outcome|
|---|---|---|---|---|---|---|
|PAIR (a1 = b2)|4, 8|2, 5|**4, 8**|4, 8|gain|**miss, miss** (no gain although no saddle)|
|CAP (route totals ≤ g)|4, 8|2, 5|**2, 5**|4, 8|gain|hit, hit (and A = M)|
|CROSS, NEAR|4, 8|–|= N|–|forced no gain|not predictions|

## Forecasts, scored as worded
|#|p|outcome|
|---|---|---|
|V1 sandwich, and saddle ⇒ no gain|.99|yes|
|V2 S: every no-gain cell has a saddle|.65|yes (16/16)|
|V3 S: G2 SUM has no saddle and A = M|.50|**no** (A > M at g = 8)|
|V4 F: A = M in every cell|.65|yes (20/20)|
|V5 B: A = M fails somewhere|.90|yes (684 instances)|
|V6 a missing saddle gives a gain in ≥ 90% of such cells|.55|**no** (71% overall, driven by B)|
Main Brier .135, 4/6. Blind: PAIR 2 misses, CAP 2 hits, "A = M in all four" missed. Brier .304, 2/5.

## What it means
1. **A saddle explains every "no gain" case we have seen.** Independent weights and route-order coupling (F023)
   leave a saddle: one hardest input beats every fixed plan, so adapting cannot help. In plain words: if one
   situation is worst whatever you plan to check, checking cleverly is useless. This is standard min–max, applied
   here as an explanation of F023's zero-gain cells. Proved direction plus 16/16 observed. It is **not a general
   proof** that box uncertainty always gives a saddle.
2. **Breaking the saddle is necessary but not sufficient.**
   - The blind test failed on PAIR: no saddle, yet no gain. Each input has a cheap "certificate" (the best plan for
     that input) that no adaptive reader can find in time.
   - This is the decision-tree-depth versus certificate-complexity gap known in query complexity.
   - So M and N alone do not predict a gain. **The predictor is withdrawn as a sufficient criterion** after one
     blind test.
3. **F010 is special in one exact way:** its adaptive value equals the one-input bound (A = M) in all 20 discrete
   cells, as in the continuum theorem. CAP also has A = M; PAIR and G2+SUM at g = 8 do not. Whether "A = M" marks a
   class of problems (certificates findable on the fly) is an open question. It is not a claim.

**State of the Vagalinski line.** Three framings are now tested and none gives a non-constructed cross-domain
invariant:
- the mechanism shares (F020/F021: resolution-dependent);
- the zoom limits (F022/F023: no comparable gap in the second domain);
- the saddle (F024: necessary only, which is known).

The one positive, reusable fact is item 3's question. **Do not continue with toy variants by default.**

## Correction (2026-12-19, author's own check before review returned; `experiments/f024_extend_check.py`, `extend_check.jsonl`)
**"A saddle explains every zero-gain case" is FALSE as worded.** It held only in the computed cells (K = 2,
g ∈ {2,4,8}). Beyond them:
- G1 with independent weights at K = 2 and odd g (3, 5, 7) has no gain and no saddle (M < A = N).
- G2 with independent weights at K = 3 (g = 2, 3, 4) has no gain and no saddle.
So a missing saddle neither forces a gain (blind PAIR) nor accompanies every gain-free case. Only the proved direction
survives (a saddle forbids gain). Also found: **route-order coupling gives a gain on G1 at K = 3** (g = 2 and 4).
F023's "route order gives no gain" holds only at K = 2 (corrected in the F023 reading).

## Review corrections (2026-12-19; [REVIEW_F024_F027](../../research/reviews/REVIEW_F024_F027.md): established with caveats)
- **Item 1 is withdrawn as worded, even within this packet.**
  - Zero-gain cells without a saddle: blind PAIR at g = 4 and 8 (shortest paths, 20/22 zero-gain cells have a
    saddle, not all); 684 Boolean cells (8,190/8,874); 34 F025 fakes; F027 G2 SUMA (M < A = N).
  - "Every zero-gain case" was true only for the 16 main-run S cells. The commit messages of 27518a4 and 3b7dc6a
    repeat the false wording; this note supersedes them.
  - Established: the sandwich M ≤ A ≤ N and "saddle ⇒ no gain" (proved, standard).
- **Item 3 is superseded by F025:** A = M is largely generic to F010's observation geometry, so "F010 is special"
  is withdrawn. "As in the continuum theorem" (Lemma 3.2) was not checked by the review.
