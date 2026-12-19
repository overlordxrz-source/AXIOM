# Review packet: F024 (saddle predictor), F025 (full-shuffle fakes), F026 (local-shuffle sweep), F027 (blind test of H-robust)

**Claims.**
- F024: M ≤ A ≤ N; a saddle (M = N) forbids gain and accounts for every zero-gain shortest-path cell (16/16).
  Breaking the saddle is not sufficient (blind 2/4). Discretised F010 has A = M in 20/20 cells.
- F025: full shuffles usually create saddles; A = M in F010 is mostly carried by its observation geometry.
- F026: the F010 and CAP gains survive shuffles within 2 grid steps; SUM's does not. The "shared carrying scale" is
  closed.
- F027: H-robust is withdrawn (blind 1/4).

|step|replay|expected|
|---|---|---|
|prereg stamps F024, F024_blind, F025, F026, F027|openssl ts -verify offline; stamp before run|times as in the readings|
|experiments/f024_saddle.py S, F, B; f024_blind.py MN, A|into scratch|matches results/F024/*.jsonl|
|experiments/f025_fakes.py|into scratch|matches results/F025/run.jsonl|
|experiments/f026_local.py|into scratch|matches results/F026/run.jsonl|
|experiments/f027_blind_robust.py AMN, then shuffle|into scratch|matches results/F027|

**Attack points.**
1. Is M computed correctly (max over inputs of min over K-sets of the fibre loss)? Is the sandwich proof right for
   these losses?
2. F024 blind: were the predictions really fixed before A was computed (commit order, stamps)?
3. F025/F026: is the shuffle construction what the readings say? Does a local permutation keep the fibre structure
   and the per-input zero full-information loss?
4. Selection effects: real cells were chosen as gap cells. Are the readings honest about it?
5. Any wording that claims more than is shown, especially "accounts for every zero-gain cell".

**Amendment after review (2026-12-19).** The claim "a saddle accounts for every zero-gain shortest-path cell
(16/16)" holds only for the 16 main-run S cells and is withdrawn as general. See REVIEW_F024_F027 §4.
