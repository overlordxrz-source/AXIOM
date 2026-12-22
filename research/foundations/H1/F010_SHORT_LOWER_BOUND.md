# F010: a shorter proof of the lower bound (22 December 2026)

*22 December, later: worked out, generalised and [independently reviewed](../../reviews/REVIEW_F010_SHORT_PROOF.md) as [a self-contained note](../../papers/F010/short_proof/F010_SHORT_PROOF.md). Use that version. This one is kept as first written; the stamped bytes are the file in commit 80bc5e0 (receipt checked).*

**Status:** found by the independent reviewer of the [pair-witness assessment](../../reviews/REVIEW_PAIR_WITNESSES.md) (finding F10) while testing a suggestion of mine; proved again by me below; exact arithmetic for all 45 cases 2 ≤ K < n ≤ 11 ([code](../../../experiments/pairs/p8_after_review.py), [output](../../../results/PAIRS/p8d.txt)). The pair-of-lists view comes from the [note](../../external/pair_witnesses_2026-12-20/AXIOM_pair_witnesses.md) of ChatGPT and the owner. **Not yet read by a third party. The paper is unchanged; whether to use this is the owner's decision.**

Notation of the [paper](../../papers/F010/adaptive_reading.tex): λ_k = 2^{−(k+1)}, F = F(n,K), s = 8F, worst input w*_k = s·J_{min(k−1,K)}, w*_0 = 0. From its Lemma "Facts" only these are needed: (i) J_k − J_{k−2} = 2^{k−1}; (iii) 1/s = J_{K−1} + 2^{K−3}/U(n−K); (iv) w* is an admissible list.

**Claim.** There are K+1 pairs of lists such that every reader with at most K reads fails to separate one of them, and every pair costs at least F (exactly F in all 45 computed cases). So A(n,K) ≥ F(n,K).

**The pairs.** For k = 1, …, K: the two lists that equal w* except that a_k is lowered to w*_{k−1} or raised to w*_{k+1}. And one more: the two lists that equal w* up to position K and are then constant, at w*_K or at 1. All are sorted and lie in [0,1] by (iv).

**Every reader leaves one.** Follow the reader while it sees the values of w*. It reads a set S of at most K positions. If some k ≤ K is not in S, both lists of pair k agree with everything it saw. Otherwise S = {1, …, K}, and both lists of the last pair agree with everything it saw. Either way it must choose one slot for both.

**Each costs at least F.**
- *Pair k ≤ K.* The lists differ at one position by w*_{k+1} − w*_{k−1} = s(J_k − J_{k−2}) = s·2^{k−1}. At the threshold halfway between, inserting before or after it costs one of the lists at least λ_k times half that difference: 2^{−(k+1)}·s·2^{k−1}/2 = s/8 = F.
- *Last pair.* Let D = 1 − w*_K = 1 − sJ_{K−1}. The lists differ by D on the m = n−K last positions, whose weights are 2^{−(K+1)}·2^{−i}, i = 1, …, m. Write P_j for the sum of the first j of them and T_j for the rest. At threshold w*_K + θD, slot j costs D·max(P_j(1−θ), T_jθ). Take θ = P_1/(P_1+T_0). Slot 0 costs D·T_0θ, and every slot j ≥ 1 costs at least D·P_1(1−θ), which is the same number. (Slots before position K+1 cost at least as much as slot 0.) So the cost is at least D·P_1T_0/(P_1+T_0) = D·2^{−K}U(m), and by (iii) this is s/8 = F. ∎

**What it saves.** The paper's proof goes through all sets of K positions in two cases and three sub-cases and needs fact (ii). Here one line covers all sets, and (ii) is not needed.

**K+1 is the least possible:** any K pairs can be separated by reading, for each, one position where its two lists differ.
