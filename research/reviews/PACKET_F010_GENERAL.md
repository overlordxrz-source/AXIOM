# Review packet · F010 adaptive reader for every budget (F010j Claim 2 and F010k), replacing the K4 review lost at the account switch

The earlier review of [F010j](../foundations/H1/F010_ADAPTIVE_K4.md) ([packet](PACKET_F010_K4.md)) was started in the previous account's session. It never wrote research/reviews/REVIEW_F010_K4.md; its scratch outputs are not a review. This packet covers F010j and its generalisation.

**Claims under review** ([note](../foundations/H1/F010_ADAPTIVE_GENERAL.md)):
1. Theorem 1: A(n,K) ≤ F(n,K) for every 2 ≤ K < n, where 1/F = 1/B + 8J_{K−3} and J is A000975 (parity reader; induction via R1 and F010j's R2).
2. Theorem 2: A(n, n−1) = F(n, n−1) for every n (explicit equaliser world).
3. Computation 3: A(n,K) = F(n,K) for every 2 ≤ K < n ≤ 16 (explicit world w*, exact rationals).
4. F010j Claim 1 and 2 (A(5,4) = 1/168; the recursion), which are special cases.

|Step|File|Replay|Expected|
|---|---|---|---|
|Divide-and-conquer table, controls|experiments/f010k_dc.py|`PYTHONPATH=. .venv/bin/python -m experiments.f010k_dc SCRATCH/dc.jsonl` (≈4 min)|= results/F010k/dc.jsonl|
|One-world search n ≤ 9|experiments/f010k_search.py|`... f010k_search SCRATCH/s.jsonl` (≈1 min)|= results/F010k/search.jsonl|
|Explicit world to n = 16|experiments/f010k_family.py|`... f010k_family SCRATCH/f.jsonl` (≈1 min)|= results/F010k/family.jsonl|
|Checks (D at n = 15, 16; vertex evaluator; finer grids)|experiments/f010k_checks.py|`... f010k_checks SCRATCH/c.jsonl`|= results/F010k/checks.jsonl|
|Forecasts, scoring, disclosed smoke runs|results/F010k/FORECAST.md|read|forecast before code|

**Attack points.**
1. *Separation at a read price.* For t < a_r is a slot j < r always optimal, with tail cost exactly 0? For t ≥ a_r, is the tail exactly the (n − r) problem with weights /2^r scaled by (1 − a_r)? Edge cases: t equal to a read value, ties among prices, a_r = 0 or 1.
2. *F010j R2.* One unread a₁ ∈ [0, a₂] costs at most a₂/8. Can sub-readers be composed (adaptive, deterministic, rescaled by values already read)? Do the base cases A(m,m) = 0, A(m,1) = U(m,1), A(m,0) = U(m,0) hold?
3. *Induction algebra.* Check the identities J_{K−3} = 2J_{K−4} (K odd), J_{K−3} = 4J_{K−5} + 1 (K even), the expansion of the quadratic, and that x ≤ F at every n (including n = K + 1).
4. *Run lemma behind OW.* Does an interior run between read neighbours, and a run touching 0 or 1, cost exactly (hi − lo)·2^(−i)·U(m,0)? Is U(m,0) the no-information value (REVIEW_F010_BLOCK)? Recompute OW(w*) at several pairs with code you write yourself, not the repo's run formula. Note: the worst t of an m-run lies at fraction 2^(m−1)/(3·2^(m−1) − 1) of the gap (2/5, 4/11, 8/23 for m = 2, 3, 4; author's derivation, check it), so a coarse t grid underestimates.
5. *Theorem 2's world and the telescoping remark.*
6. *Overclaims.* "Optimal exactly for K ≤ 3", "independent of n", "12/13", "certification", and the scope (deterministic readers, worst case, λᵢ = 2^(−i−1)). Anything contradicting the reviewed K = 2, 3 theorem?
