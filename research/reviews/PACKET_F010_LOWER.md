# Review packet · F010 addendum: OW(w*) ≥ F(n,K) for every 2 ≤ K < n (so A(n,K) = F(n,K) for all n)

Under review: [addendum](../foundations/H1/F010_ADAPTIVE_LOWER.md) and its algebra check [f010k_lower_check.py](../../experiments/f010k_lower_check.py). Context, already reviewed: [main note](../foundations/H1/F010_ADAPTIVE_GENERAL.md) and [its review](REVIEW_F010_GENERAL.md) (Theorem 1, the run formula and Computation 3 for n ≤ 16).

**Attack points.**
1. The case split. Is every K-set S covered (case 1 interior run; case 2 one block ending at coordinate K+1, u = 1 with no tail reads, u ≥ 2 with at least one tail read)? Is "u − 1 reads fall in the tail" right? What about n = K + 1, u = K + 1 (no chain reads), a block that starts at coordinate 1 (i = 0, lo = 0), and runs whose right end is 1?
2. Facts (i)–(iii), especially the identity 1/s = J_{K−1} + 2^(K−3)/U(n−K,0), and the bounds in cases 1 and 2. The script checks the algebra only for K ≤ 40; is there a general proof gap?
3. Independently compute OW(w*) for some pairs with n between 17 and 22, with your own evaluator (not the repo's run formula), and compare with F.
4. Is w* a valid world (sorted, in [0,1]) for every n, K? Are the claims about "what binds" correct?
5. Overclaims, scope (deterministic readers, worst case, λᵢ = 2^(−i−1)), and consistency with the main note's corrected wording.
