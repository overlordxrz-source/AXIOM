# Derivation: 119,040 possible links, 12 domains, about 1,870 questions
*For independent scrutiny. Self-contained: needs no other file. 24 December 2026. The figures were computed twice before (once by an independent reviewer); the closed forms and the correction below are new and not yet reviewed.*

> **Correction found while deriving this.** The earlier summary said "about 1,900 questions against about 4,200 without old rules" and credited the difference to old rules. That is true but misleading. **A system told only "each half of the key is some line", with no stored rule at all, needs 2,938.** So of the roughly 2,300 questions saved, about 1,260 come from knowing the *form* and about 1,070 from the stored *numbers*. The second part shrinks as the store grows: with 465 old rules the list is as long as the list of all pairs of lines.

## 1. The world and the policy
- p = 31, K = p² = 961 keys. A domain shows two names (u₀, u₁); each coordinate runs through distinct values within a life, uniformly.
- An object is B = 12 fair bits. A question is (key, position): "yes" only if the key is right and that bit is 1. A proposal of 12 bits costs one question and is answered right or wrong. 12 domains, one object each.
- **Old rules:** s stored pairs of lines, rule j sends (x₀, x₁) to (a₀x₀+b₀, a₁x₁+b₁) mod p, a₀, a₁ ≠ 0, drawn uniformly.
- **A link** = (old rule j; which name is x₀, 2 ways; a re-coding x = c·u + t with c ≠ 0, *the same (c, t) for both halves*). There are L = s · 2 · 930 links. For s = 64: L = 119,040. The true key is given by one link, drawn uniformly from the list. **Assumptions that carry the result: the right link is on the list, and both halves share one re-coding.**
- **Beliefs:** half on "no link, every key equally likely in every domain", half spread evenly over the L links. After a solved domain the key is known; links that predicted another key are dropped.
- **Policy:** ask the key with most remaining weight at its next position. A "no" halves that key's weight. A solved domain always reveals the key, so no question is worth asking for the sake of later domains.

## 2. Cost of one domain
Let R be the place of the first 1 in the object (0, 1, …): P(R = r) = 2^-(r+1); the last place takes the rest, including the all-zero object. Truncated at 12 places E[R] = 1 − 2^-11.
Question number r+1 on key k is asked at weight w_k · 2^-r. So the first "yes" comes at the rank of w_k* · 2^-R among all numbers w_k · 2^-r (ties: average). After a "yes" at place R there remain 11 − R unknown bits, which cost 11 − R + ½ (ask all but one, then propose; a wrong proposal costs one more), or 1 if none remains. On average 10.50.
- *Key known:* E[R] + 1 + 10.50 = **12.50**.
- *N keys equally likely:* N·E[R] + (N+1)/2 + 10.50. For N = 961: **1,452.03**. For N = 900: **1,360.5**.

## 3. First domain: the list says almost nothing
**Lemma.** If u₀ ≠ u₁, then (c, t) → (c·u₀+t, c·u₁+t) is a bijection from the 930 re-codings to the 930 ordered pairs of distinct residues. *Proof.* From (x₀, x₁) one gets c = (x₀−x₁)/(u₀−u₁) ≠ 0 and then t. ∎
A rule is a bijection of the 961 keys. So each block (rule, matching) predicts every key exactly once, except the 31 keys that come from x₀ = x₁. The number of links n_k on a key is 2s minus the number of blocks that miss it: for s = 64 on average 123.9, with a spread of about 2. The weights differ by a few percent, far less than the factor 2 of a "no". So keys are still asked level by level and the first domain costs practically what a fresh one costs: **about 1,452**.
If u₀ = u₁ (chance 1/31), each block hits only 31 keys, 30 times each, and the domain is cheaper.

## 4. Links left after the first domain
Given u₀ ≠ u₁: the true link's block and the same rule with swapped names cover the same keys, so both contain the true key; each of the other 2s − 2 blocks contains it with chance 930/961. Given u₀ = u₁: 60 links of the true rule survive, and each other rule contributes 60 with chance 1/31.
E[M₁] = (30/31)·[2 + (2s−2)·930/961] + (1/31)·[60 + (s−1)·60/31].
For s = 1, 8, 64, 465: 3.9, 17.4, **125.8**, 902.

## 5. Second domain
After one solved domain "no link" has weight ½/961 and the surviving links together ½·M₁/L. Since M₁ ≈ L/961, **it is again about half and half.** The survivors predict about N ≈ 961(1 − e^(−124/961)) ≈ 116 different keys. One predicted key has 1 + 961/124 ≈ 8.75 times the weight of an unpredicted one, so it is asked at 4 places (8.75/8 > 1) before unpredicted keys start. Hence
E ≈ N·(E[R] + ½) + (961 − N)·Σ_(r≥4) 2^-(r+1)·(r−3) + 10.5 ≈ 174 + 106 + 10.5 ≈ **290**
(the sum is 1/8). The exact average is a little lower, 276, because keys predicted by several links come first.

## 6. From the third domain on
Each wrong survivor predicts the right key again with chance about 1/961, so about 1.15 links are left: about 12.6 questions per domain.
**Total ≈ 1,452 + 290 + 10 × 12.6 ≈ 1,870.**

## 7. The comparison that was missing
*Told only the form:* each half is one of 930 lines. First domain 1,452. Two names differ, so two keys differ in both halves: 30 × 30 = 900 keys left, 1,360.5. Two points fix a line: 12.5 from then on. **Total 1,452 + 1,360.5 + 125 = 2,937.6.**
*In bits:* a pair of lines is one of 930² (19.72 bits), a link one of 119,040 (16.86 bits). The difference, 2.86 bits, is all that the stored numbers add over the form, and it is earned entirely in the second domain (1,360 → about 280). For s = 465 the list has 930² entries. It still costs 2,500, not 2,938, because a random list of that length has repetitions, and because "no link" was given half the weight while form-only was given none; these two effects were not separated.
*Why:* a line of a re-coded name is again a line, a(c·u+t)+b = (ac)·u + (at+b). A single half is therefore free after re-coding. What an old rule adds is only how the *two halves* go together.

## 8. Exact computation
Averages over the object and over ties are exact, over names and rules sampled (240 lives; 95% about ±35 to ±50):
|old rules s|links|total|domain 1|domain 2|domain 3|links left after domain 1|formula, section 4|
|---|---|---|---|---|---|---|---|
|1|1,860|1,532|1,388|19|13|3.5|3.87|
|8|14,880|1,599|1,411|63|13|16.8|17.42|
|64|119,040|1,866|1,465|276|13|124.5|125.81|
|465|864,900|2,500|1,432|942|13|900.7|902.0|
|*none, form told*|–|2,938|1,452|1,361|13|–|–|
|*none, fresh start*|–|17,424|1,452|1,452|1,452|–|–|
|*none, forms its own rule from expressions of up to 5 words*|–|about 4,140 to 4,280|1,514|1,746|755|–|–|

(The last line comes from other runs, 1,200 and 60 lives; that system also does not know that the rule is a line.)

**Calculation.** Every link is evaluated once in domain 1, the survivors again: about 119,175 evaluations. Per question saved: about 50 against the system that forms its own rule, **about 110 against form-only**. Form-only needs 930 evaluations per half.

## 9. What this does not show
Nothing about natural domains. Nothing about finding the family of re-codings, or the form "line": both are supplied. Answers are exact, so a wrong link cannot survive long.

## 10. Where to attack
1. Section 3: is the level-by-level argument right although the weights are not exactly equal?
2. Section 5: the approximation of N and the order of the first places.
3. Is form-only the right rival, or is there a stronger one without stored numbers (for example one that knows that both halves share a re-coding)?
4. The unexplained gap at s = 465 (2,500 against 2,938).
5. Is the policy really optimal over a whole life, as claimed at the end of section 1?

## 11. Program (stand-alone, numpy only)
```python
"""Stand-alone check of the 119,040-link derivation. Needs only numpy. python links_exact.py LIVES SEED
KEYS: a domain shows two names u=(u0,u1), each uniform on 0..30, never repeated within a life (each coordinate separately). The key is (A0*u0+B0, A1*u1+B1) mod 31. An object is 12 fair bits. A question (key, position) is answered yes only if the key is right and that bit is 1. A proposal of 12 bits costs one question. 12 domains.
Policy: always ask the key with most remaining weight at its next position; a no halves that key's weight.
cost(w, k): expected questions in one domain when k is the right key, averaged exactly over the object and over ties."""
import sys, numpy as np
P, B, D = 31, 12, 12; K = P * P
def cost(w, k):
    e = 0.; lw = np.log2(np.maximum(w, 1e-300)); lv = lw[:, None] - np.arange(B)
    for r in range(B):                                     # r = place of the first 1; the all-zero object (1 in 4096) is counted with r = 11
        pr = 2. ** -(r + 1) if r < B - 1 else 2. ** -(B - 1); x = lw[k] - r; above = (lv > x + 1e-9).sum(); tie = (abs(lv - x) <= 1e-9).sum() - 1
        e += pr * (1 + above + tie / 2 + (B - r - 1 + .5 if r < B - 1 else 1))
    return e
if __name__ == '__main__':
    n, s0 = int(sys.argv[1]), int(sys.argv[2]); C, S = (x.ravel() for x in np.meshgrid(np.arange(1, P), np.arange(P), indexing='ij')); uni = np.full(K, 1 / K)
    print('fresh domain, exact', round(cost(uni, 0), 2)); a0, b0 = C, S                                       # the 930 lines
    for s in (1, 8, 64, 465):
        T = []; V = []; eq = 0
        for z in range(s0, s0 + n):
            g = np.random.default_rng([z, s]); a, b = g.integers(1, P, (s, 2)), g.integers(0, P, (s, 2)); U = np.stack([g.permutation(P)[:D] for _ in (0, 1)], 1)
            r, o, j = (x.ravel() for x in np.meshgrid(np.arange(s), (0, 1), np.arange(930), indexing='ij'))        # link = old rule r, matching o, re-coding u -> C[j]*u+S[j] used for BOTH halves
            A = np.stack([a[r, i] * C[j] % P for i in (0, 1)]); BB = np.stack([(a[r, i] * S[j] + b[r, i]) % P for i in (0, 1)])   # every link is itself a pair of lines
            t = g.integers(len(r)); alive = np.ones(len(r), bool); free = .5; h = [np.ones(930, bool), np.ones(930, bool)]; bill = np.zeros((2, D)); sv = []
            for d in range(D):
                x = np.where(o == 0, U[d, 0], U[d, 1]), np.where(o == 0, U[d, 1], U[d, 0]); k = (A[0] * x[0] + BB[0]) % P * P + (A[1] * x[1] + BB[1]) % P; key = k[t]
                w = free * uni + np.bincount(k[alive], minlength=K) * .5 / len(r); bill[0, d] = cost(w / w.sum(), key); alive &= k == key; free /= K; sv.append(alive.sum())
                q = [np.bincount(((a0 * x[i][t] + b0) % P)[h[i]], minlength=P).astype(float) for i in (0, 1)]; w = np.outer(q[0], q[1]).ravel(); bill[1, d] = cost(w / w.sum(), key)      # told only: each half is some line
                for i in (0, 1): h[i] &= (a0 * x[i][t] + b0) % P == (key // P if i == 0 else key % P)
            T.append(bill); V.append(sv[:3])
        T = np.array(T); m = T.mean(0); e = 1.96 * T.sum(2).std(0, ddof=1) / n ** .5
        print(f'{s} old rules, {1860 * s} links: total {m[0].sum():.0f} +-{e[0]:.0f}; by domain', *(f'{v:.0f}' for v in m[0]), '| links left after domains 1, 2, 3:', *(f'{v:.2f}' for v in np.mean(V, 0)), f'| told only "it is a line": {m[1].sum():.0f}; by domain', *(f'{v:.0f}' for v in m[1][:4]), flush=True)
```
