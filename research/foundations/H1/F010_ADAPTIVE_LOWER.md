# F010 · Addendum: the lower bound for every n, so A(n,K) = F(n,K) for all 2 ≤ K < n (author's proof, written while the review of the main note ran; not yet reviewed)

This turns Conjecture 4 of [F010_ADAPTIVE_GENERAL](F010_ADAPTIVE_GENERAL.md) into a theorem, if it survives review. Notation as there: J_k = ⌊2^(k+1)/3⌋ with J_{−1} = 0, F = F(n,K), s = 8F, and U(m,0) = (2^m − 1)/(2(3·2^m − 2)), the no-information value of m prices (1/8, 3/20, 7/44, …, increasing in m toward 1/6).

**Theorem.** For every 2 ≤ K < n, the world w* = s·(J₀, J₁, …, J_K, J_K, …, J_K) (the chain on coordinates 1..K+1, ties after) has OW(w*) ≥ F. With Theorem 1 of the main note, A(n,K) = F(n,K).

**Facts used.** (i) J_k − J_{k−2} = 2^(k−1) for k ≥ 1 (from J_k = 2J_{k−1} + [k odd]). (ii) J_a − J_b ≥ (2^(a+1) − 2^(b+1) − 1)/3 (J_k is (2^(k+1) − 1)/3 or (2^(k+1) − 2)/3). (iii) The identity 1/s = J_{K−1} + 2^(K−3)/U(n−K,0), which is the formula for F rewritten: with x = 2^(−(n−K)), 1/U(n−K,0) = (6 − 4x)/(1 − x). By (i), the difference from 1/(8F) = 2^(K−2)(4 − 3x)/(1 − x) + J_{K−3} is 2^(K−2) − 2^(K−2) = 0. (iv) The run formula of the one-world lemma. A maximal run of unread coordinates i+1..i+m between values lo and hi costs (hi − lo)·2^(−i)·U(m,0). Dividing by s, a run "costs ≥ F" iff (ĥ − l̂)·2^(−i)·U(m,0) ≥ 1/8, where ĥ, l̂ are the values divided by s (and the right end 1 becomes 1/s).

**Proof.** Fix a K-set S of read coordinates. The chain has K + 1 coordinates, so some of them are unread. Let u ≥ 1 be their number. Then exactly u − 1 reads fall in the tail K+2..n.
1. *Some unread chain run has its right neighbour read and inside the chain* (an interior run i+1..i+m with i + m + 1 ≤ K + 1). Its cost over s is (J_{i+m} − J_{i−1})·2^(−i)·U(m,0). For m = 1 this is exactly 2^i·2^(−i)/8 = 1/8 by (i). For m ≥ 2, (ii) gives at least ((2^(m+1) − 2)/3)·U(2,0) ≥ 2·3/20 > 1/8.
2. *Otherwise* the unread chain coordinates form one block K+2−u..K+1, and every chain coordinate before it is read.
   * u = 1: there are no tail reads, so the run is K+1..n, with l̂ = J_{K−1} and ĥ = 1/s. Its cost over s is (1/s − J_{K−1})·2^(−K)·U(n−K,0), which is exactly 1/8 by (iii). (If n = K + 1 the run is the last coordinate alone, and the same identity applies.)
   * u ≥ 2: there is at least one tail read. The run starts at K+2−u and ends just before the first read tail coordinate. So i = K+1−u, ĥ = J_K, l̂ = J_{i−1} and m ≥ u. For u = 2, J_K − J_{K−2} = 2^(K−1) by (i), so the cost over s is U(m,0) ≥ 3/20 > 1/8. For u ≥ 3, (ii) gives (J_K − J_{i−1})/2^i ≥ (2^u − 2)/3 ≥ 2, so the cost over s is ≥ 2·3/20 > 1/8.
In every case some run costs at least F, so OW(w*) ≥ F. And w* lies in [0,1] (s·J_K ≤ 1 follows from (iii) since 2^(K−3)/U ≥ 6·2^(K−3) > J_K − J_{K−1}). ∎

**What binds.** Equality comes from exactly two kinds of read sets: those leaving one isolated unread chain price, and the one that reads a₁..a_K and leaves the whole tail. This matches the computed witnesses. It also explains the missed control P2: the tied tail values never enter a binding run with their own value, so moving the last tie to 1 changes nothing.

**Exact check** ([script](../../../experiments/f010k_lower_check.py), exact rationals). The three inequality families hold for every K ≤ 40, all i, m (and m up to u + 24 in case 2), and n up to K + 29: 11,479 + 20,475 + 1,131 cases, no failure. Equality in case 1 holds exactly when m = 1. This checks the algebra, not the case split; the case split is the part to attack.

**Dependencies.** One-world lemma and run formula (main note; U(m,0) from REVIEW_F010_BLOCK); Theorem 1 (main note, F010j R2). Scope: deterministic readers, worst-case regret, λᵢ = 2^(−i−1).
