# Review packet: F010 manuscript (self-containment and correctness)

**Claim.** `research/papers/F010/adaptive_reading.tex` proves, from first principles and with no appeal to other repo notes: for every 2 ≤ K < n, A(n,K) = F(n,K), where 1/F = 2^{K+1}(4−3x)/(1−x) + 8·J_{K−3}, x = 2^{−(n−K)}, J = A000975 with J_{−1} = 0 (Theorem 2.5). Also Corollary 2.6 (K = n−1) and Proposition 2.7 (the prefix reader has regret exactly B; 12/13 < A/B ≤ 1). Model: Definitions 2.1–2.2 (closed order simplex, deterministic adaptive readers with arbitrary index functions, best decoder, worst-case regret, λᵢ = 2^{−(i+1)}).

**Dependency chain.**
|step|where|claims|replay|expected|
|---|---|---|---|---|
|1|Lemma 3.2|no-information value U(m) = 1/(4+1/W); sup over open t-intervals|`.venv/bin/python experiments/f010_paper_check.py` (copy to scratch first if you edit it)|exit 0, "checks run: 10790; failures: 0"|
|2|Lemma 3.3|run formula: ρ(S,a) = max over unread runs of 2^{−i}(hi−lo)U(m)|same script (used, not tested independently)|—|
|3|Lemmas 4.1, 4.2, Def 4.3, Prop 4.4|composed readers; parity reader regret ≤ g(n,K)|same script: g = F for n ≤ 40|—|
|4|Lemma 4.5, Thm 4.6|g ≤ F by induction (algebra incl. quadratic Q)|same script (sympy)|—|
|5|Lemma 5.1, Thm 5.2|OW(w*) ≥ F by case split|same script: OW = F, n ≤ 13|—|
|6|Section 6|K = n−1 formula; prefix reader = B; 12/13 bound|same script|largest B/F printed < 13/12|

**Premises not proved here.** None intended. The model (Defs 2.1–2.2) is a choice; Appendix A's origin story is not used by any proof. Earlier repo notes and reviews (research/foundations/H1/F010_ADAPTIVE_GENERAL.md, F010_ADAPTIVE_LOWER.md, research/reviews/REVIEW_F010_GENERAL.md, REVIEW_F010_LOWER.md) reviewed the same mathematics in a scattered form; you may read them, but judge the manuscript on its own.

**Attack points.**
1. Lemma 3.3: the product structure of information sets; Case A (t in no open run interval, including t equal to a read value or a run end); Case B's domination of slots outside the run; degenerate runs (lo = hi).
2. Lemma 3.2 Step 2–3: the covering equivalence, and that the supremum is reached over t in an OPEN interval (needed because Case B only uses t strictly inside (lo,hi)).
3. Lemmas 4.1–4.2: rescaling and composition of sub-readers, the v = 1 edge case, and whether "budget K−1 reader on Δ_{n−2}" is always well defined (K−1 ≤ n−2).
4. Theorem 5.2: exhaustiveness of Cases 1/2; boundary conventions w*_0 = 0 = sJ_{−1}, run ending at n with hi = 1; facts (ii)–(iv).
5. Proposition 2.7 lower half (new in this form): restriction to inputs with zero prefix and the claim that leaf regrets scale exactly by 2^{−(K−2)}.
6. Model: does Definition 2.2 match how the bounds are used (decoder sees t and read values only; readers read exactly K distinct indices; Remark 2.8's claims (iii) strict chamber and (iv) fewer reads)?
7. Self-containment: any step that silently relies on a result not proved in the manuscript; any statement that claims more than its proof gives; any LaTeX that would not compile.
