# Review packet: Astra's Proposition 1 (complete opening set) and the two-batch reader, for the F010 manuscript

**Claim (exact scope).** In F010's weighted threshold-insertion game (sorted prices 0 ≤ a₁ ≤ … ≤ aₙ ≤ 1, K < n adaptive exact reads, then a threshold t is revealed and the decoder picks a slot), assume positive weights with λ_{i+1} ≤ λ_i/2.
1. The set of all optimal first reads is exactly P = {K, K−2, K−4, …} ∩ {1, …, K}.
2. Some optimal policy reads all of P non-adaptively, makes one decision from those values, and then reads a fixed set (the "two-batch reader"). The value is A = 1/W with W = b_T + L as on page 2 of the note.
3. The same opening set is optimal for weighted reconstruction (task R).

Source: [research/external/astra_2026-12-19/AXIOM-research-note.tex](../external/astra_2026-12-19/AXIOM-research-note.tex), pages 1–3 (lines 27–105), with page 4 (lines 107–124) for task R. The F010 manuscript is [research/papers/F010/adaptive_reading.tex](../papers/F010/adaptive_reading.tex). Its theorem A(n,K) = F(n,K) for the original weights λ_i = 2^(−i−1) is established and was reviewed earlier.

**Computational evidence so far** (in [REVIEW_ASTRA_NOTE.md](REVIEW_ASTRA_NOTE.md); all of it finite or discretised, none of it a proof):

| step | file | claim | replay | expected |
|---|---|---|---|---|
| 1 | experiments/astra_review/openings_repo_dc.py | openings = P for 3 ≤ n ≤ 16, original weights, via the repo's divide-and-conquer recursion | `.venv/bin/python experiments/astra_review/openings_repo_dc.py` | `TOTAL agree 105 disagree 0` |
| 2 | experiments/astra_review/openings_discrete.py | openings = P, assumption-free discrete minimax, n ≤ 6 | `.venv/bin/python experiments/astra_review/openings_discrete.py` | 8 lines, all `"extra_ties": []` |
| 3 | experiments/astra_review/two_batch_discrete.py | two-round reader with P = adaptive optimum, n ≤ 6 | `.venv/bin/python experiments/astra_review/two_batch_discrete.py` | 8 lines, `"claim_holds": true` |
| 4 | experiments/astra_review/openings_weights*.py | ratio-1/3 weights give P (after grid refinement); equal weights at n=6, K=2 give {3, 4} | see results/ASTRA_REVIEW/openings_weights*.txt | as recorded |

**Premises not proved here.**
- The block-cost formula C(I) = max_r (P_r^{-1} + S_r^{-1})^{-1} for general weights (page 1). It generalises F010 §3.
- The interval direct-sum (the recursion's independence of prefix and tail after a read) under arbitrary interleaving.
- The residual-tail bound Wr ≤ 8/9 (page 2).

**Attack points.**
1. Page 2's bounds u/2 ≤ C ≤ 2u/3, b_T ≤ 2/u, L ≤ 2/(3u), r ≤ u/3: check every inequality, including the endpoint cases K = 1, K = n−1 and d = n−K = 1.
2. Page 3's converse: every opening outside P is strictly worse, via a modified hard profile. Can a forced opening deep in the suffix (r > K) escape the argument? Check worst loss over completions separately from loss on the witness profile.
3. The two-batch policy: the widths sum to 1, so the weighted-average step needs every unread item's interval to be determined after reading P. Check this when the omitted candidate is T, and when reading T leaves part of the tail unread (the claim "whatever remains of the tail is safe").
4. "Exactly P" includes no extra ties. Is strictness proved, or only optimality of P? The discrete runs show extra ties at coarse grids that disappear when the grid is refined.
5. Task R: page 4 claims "pages 2–3 apply to both tasks". Check that the singleton costs coincide and that b_{T,I} ≤ b_{T,R}.
