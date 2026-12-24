# Derivation, version 3: 119,040 possible links, 12 domains, about 1,850 questions
*For independent scrutiny. Self-contained: needs no other file. 24 December 2026. Version 3 replaces versions 1 and 2, sent earlier the same day. One independent reviewer replayed version 1 with own code; the changes below were then checked again with a second program (section 11b).*

> **What changed since version 2 (24 December, later).** Points 1 and 2 are ChatGPT's corrections, both confirmed; it also supplied the two bounds in point 3.
> 1. ~~"2,938 is the best possible for someone told only the form."~~ 2,935.05 is reachable. The optimum is not known.
> 2. An all-zero object (1 in 4,096) never shows its key. The count here overlooks that; the effect is about one question per life.
> 3. **New, proved by ChatGPT, checked by us and by a fresh reviewer:** without stored rules every learner needs at least 2,470.625 questions on average, and with the 64 rules 1,787.583 are enough. Averages, domains one at a time.
> 4. A fresh start can be played better: 14,616 instead of 17,424.

> 5. **Later the same day, after Astra's second reading** (wording only, no total changes): a solved domain shows its key *unless the object is all zeros* (section 1); the tables in section 8 give the cost of **approximate policies**, which overlook that case; the stored numbers add 3.86 bits if the 64 kinds are all different and **3.928 bits on average if they are drawn with replacement**, as they are here (recomputed: log₂930 − 6 + E[log₂(1 + Bin(63, 1/930))]); "about 260 calculations" counts chosen candidate operations only.

> **What changed since version 1.** The total stands. Five statements around it were wrong:
> 1. ~~"More than half of the saving is the form of the rule."~~ It depends on the rival. The form is worth 1,200 to 1,340 questions against the system that forms its own rules from up to 5 words, but only 845 against the one with up to 7 words (3,783). The stored numbers are worth about 1,090 in both cases. *Roughly half each.*
> 2. ~~"The stored numbers add 2.86 bits."~~ It is **3.86 bits**: the form-only system had been told which name belongs to which half, the list had not.
> 3. ~~"With 465 rules the list beats form-only because of repetitions and because of the half weight on 'no link'."~~ The half weight makes the list *dearer* (by about 180). It is cheaper because 465 random rules contain only 39% of the 930 different kinds of rule.
> 4. ~~"119,175 link evaluations, about 110 per question saved."~~ About **260** small calculations do the same: solve for the re-coding instead of trying all of them.
> 5. ~~"The policy is optimal over a whole life."~~ Only if the domains come one at a time.

## 1. The world and the policy
- p = 31, K = p² = 961 keys. A domain shows two names (u₀, u₁); each coordinate runs through distinct values within a life, uniformly.
- An object is B = 12 fair bits. A question is (key, position): "yes" only if the key is right and that bit is 1. A proposal of 12 bits costs one question and is answered right or wrong. 12 domains, one object each.
- **Old rules:** s stored pairs of lines, rule j sends (x₀, x₁) to (a₀x₀+b₀, a₁x₁+b₁) mod p, a₀, a₁ ≠ 0, drawn uniformly.
- **A link** = (old rule j; which name is x₀, 2 ways; a re-coding x = c·u + t with c ≠ 0, *the same (c, t) for both halves*). There are L = s · 2 · 930 links. For s = 64: L = 119,040. The true key is given by one link, drawn uniformly from the list. **Assumptions that carry the result: the right link is on the list, and both halves share one re-coding.**
- **Beliefs:** half on "no link, every key equally likely in every domain", half spread evenly over the L links. After a solved domain the key is known; links that predicted another key are dropped.
- **Policy:** ask the key with most remaining weight at its next position. A "no" halves that key's weight. ~~A solved domain always reveals the key~~ *A solved domain reveals the key unless its object is all zeros (1 in 4,096; overlooked in the count)*, so no question is worth asking for the sake of later domains. *Assumption: the domains come one at a time.* If all 12 are visible at once, starting with a domain that shows two equal names is better (reviewer: 130 ± 42 questions in the third of lives that have one).

## 2. Cost of one domain
Let R be the place of the first 1 in the object (0, 1, …): P(R = r) = 2^-(r+1); the last place takes the rest, including the all-zero object. Truncated at 12 places E[R] = 1 − 2^-11.
Question number r+1 on key k is asked at weight w_k · 2^-r. So the first "yes" comes at the rank of w_k* · 2^-R among all numbers w_k · 2^-r (ties: average). After a "yes" at place R there remain 11 − R unknown bits, which cost 11 − R + ½ (ask all but one, then propose; a wrong proposal costs one more), or 1 if none remains. On average 10.50.
- *Key known:* E[R] + 1 + 10.50 = **12.50**.
- *N keys equally likely:* N·E[R] + (N+1)/2 + 10.50. For N = 961: **1,452.03**. For N = 900: **1,360.5**.

## 3. First domain: the list says almost nothing
**Lemma.** If u₀ ≠ u₁, then (c, t) → (c·u₀+t, c·u₁+t) is a bijection from the 930 re-codings to the 930 ordered pairs of distinct residues. *Proof.* From (x₀, x₁) one gets c = (x₀−x₁)/(u₀−u₁) ≠ 0 and then t. ∎
A rule is a bijection of the 961 keys. So each block (rule, matching) predicts every key exactly once, except the 31 keys that come from x₀ = x₁. The number of links n_k on a key is 2s minus the number of blocks that miss it: for s = 64 on average 123.9, with a spread of 2.8 (both matchings of a rule miss the same 31 keys). The weights differ by a few percent, far less than the factor 2 of a "no". So keys are still asked level by level and the first domain costs practically what a fresh one costs: **about 1,452** (measured 1,435 to 1,440: the right key is slightly heavier than average, and equal names are cheaper).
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
**Total ≈ 1,452 + 290 + 10 × 12.6 ≈ 1,870.** Simulated: 1,843 ± 22 (600 lives), reviewer 1,839 ± 14 (1,500 lives).

## 7. The comparison that was missing
*Told only the form:* each half is one of 930 lines. First domain 1,452. Two names differ, so two keys differ in both halves: 30 × 30 = 900 keys left, 1,360.5. Two points fix a line: 12.5 from then on. **Total 1,452 + 1,360.5 + 125 = 2,937.6.**
~~This is the best possible for someone who knows only that each half is a line (domains one at a time).~~ *Withdrawn 24 December (ChatGPT, confirmed): 2,935.05 is reachable; no learner without stored rules gets below 2,470.625 on average. Also, an all-zero object never shows its key, which the count here overlooked; harmless in size ([check](../assessments/2026-12-24_CHATGPT_PROOF_CHECK.md)).* Knowing in addition that both halves share a re-coding helps nothing without stored rules, because of the following.

**Normal form.** Re-code so that the first half becomes x itself: x = a₀(cu₀+t) + b₀. The rule (a₀,b₀,a₁,b₁) then reads (x, y) → (x, ρy + δ) with ρ = a₁/a₀ and δ = b₁ − ρb₀, whatever c and t are. So **a stored rule says exactly one thing: which of the 30 · 31 = 930 kinds (ρ, δ) it is.** The re-coding absorbs the rest. Pairs of lines (930²) correspond one to one to (kind, re-coding), 930 × 930. A single half is always free; what an old rule adds is only how the *two halves* go together.

*In bits, like for like (matching not told in either case):* pairs of lines with matching 2·930² (20.72 bits), links 119,040 (16.86 bits). The numbers add **3.86 bits** *(64 different kinds; 3.928 on average for draws with replacement)*, earned entirely in the second domain (1,361 → about 277).

*When the store grows.* All 930 kinds on the list = form-only, and the program gives 2,938 (told the matching) and 2,939 (not told). 465 *random* rules contain on average 930(1 − e^(−½)) ≈ 39% of the kinds, so they still exclude a lot: 2,350 ± 40 without weight on "no link", 2,525 ± 35 with half the weight. **So stored rules help only as long as they are few among the 930 kinds.**

## 8. Exact computation
*All rows are costs of approximate policies: they treat an all-zero object as if its last place answered "yes".*
Averages over the object and over ties are exact, over names and rules sampled (240 lives; 95% about ±35 to ±50):
|old rules s|links|total|domain 1|domain 2|domain 3|links left after domain 1|formula, section 4|
|---|---|---|---|---|---|---|---|
|1|1,860|1,532|1,388|19|13|3.5|3.87|
|8|14,880|1,599|1,411|63|13|16.8|17.42|
|64|119,040|1,866|1,465|276|13|124.5|125.81|
|465|864,900|2,500|1,432|942|13|900.7|902.0|
|*none, form told (one strategy, not the optimum)*|–|2,938|1,452|1,361|13|–|–|
|*none, fresh start (as played here; 14,616 is possible: two bits of every key, then the 1,024 strings left)*|–|17,424|1,452|1,452|1,452|–|–|
|*none, forms its own rule from expressions of up to 5 words*|–|about 4,140 to 4,280|1,514|1,746|755|–|–|

(The last line comes from other runs, 1,200 and 60 lives; that system also does not know that the rule is a line.)

**Calculation.** Trying every link takes 119,040 evaluations. That is unnecessary. Ask domain 1 without looking at the list (1,452 instead of about 1,440 questions). Then the known key gives, for each rule and matching, x₀ and x₁ and hence c = (x₀ − x₁)/(v₀ − v₁) and t: 2s = 128 solves, the same survivors. With domains 2 and 3 about **260 calculations** in all, and 1,854 ± 3 questions (1,200 lives). That is about 0.24 calculations per question saved against form-only. *(Reviewer's idea and count: 266 calculations, 1,858 ± 5 questions, same survivors in 400 of 400 lives.)*

## 9. What this does not show
Nothing about natural domains. Nothing about finding the family of re-codings, or the form "line": both are supplied. Answers are exact, so a wrong link cannot survive long.

## 10. Where to attack
1. The normal form in section 7: is "which of 930 kinds" really all that a stored rule can say?
2. Section 5: the approximation of N and the order of the first places.
3. Is there a stronger rival *without stored rules* than form-only?
4. Is half the weight on "no link" a fair price for doubt? Form-only with the same doubt needs 2,969.

## 11a. Program (stand-alone, numpy only)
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

## 11b. Second program: solving for the re-coding (save the first as links_exact.py beside it)
```python
"""The same lives with far less calculation: solve for the re-coding instead of trying all of them. Needs links_exact.py beside it. python links_direct.py LIVES SEED
Domain 1 is asked without looking at the list. Then each (old rule, matching) gives its re-coding c,t from two equations: 2s solves. free = weight on "no link".
'known matching' = the list holds each of the 930 different kinds of rule once and the system is told which name belongs to which half: this must equal 'told only that each half is a line'."""
import sys, numpy as np
from links_exact import P, B, D, K, cost
I = np.array([0] + [pow(i, -1, P) for i in range(1, P)])
def life(g, rules, free, match):
    a, b = rules; s = len(a); U = np.stack([g.permutation(P)[:D] for _ in (0, 1)], 1); j0, o0, c0, t0 = g.integers(s), g.integers(match), g.integers(1, P), g.integers(P)
    def pred(j, o, c, t, d): x = [U[d, 0], U[d, 1]][::-1 if o else 1]; return (a[j, 0] * (c * x[0] + t) + b[j, 0]) % P, (a[j, 1] * (c * x[1] + t) + b[j, 1]) % P
    k = pred(j0, o0, c0, t0, 0); bill = [cost(np.full(K, 1 / K), k[0] * P + k[1])]; ev = 0; L = []
    for j in range(s):
        for o in range(match):
            v = [U[0, 0], U[0, 1]][::-1 if o else 1]; x = [(k[i] - b[j, i]) * I[a[j, i]] % P for i in (0, 1)]; ev += 1
            if v[0] != v[1]:
                c = (x[0] - x[1]) * I[(v[0] - v[1]) % P] % P
                if c: L.append((j, o, c, (x[0] - c * v[0]) % P))
            elif x[0] == x[1]: L += [(j, o, c, (x[0] - c * v[0]) % P) for c in range(1, P)]; ev += 30
    left = [len(L)]; f = free / K; w = (1 - free) / (s * match * 930)
    for d in range(1, D):
        q = [pred(*l, d) for l in L]; q = [int(x * P + y) for x, y in q]; ev += len(L) if len(L) > 1 or d < 3 else 0; k = pred(j0, o0, c0, t0, d); k = int(k[0] * P + k[1])
        ww = np.full(K, f / K) + np.bincount(q, minlength=K) * w; bill.append(cost(ww / ww.sum(), k)); f /= K; L = [l for l, z in zip(L, q) if z == k]; left.append(len(L))
    return bill, ev, left[:3]
def show(name, R):
    T = np.array([r[0] for r in R]); t = T.sum(1); print(f'{name}: total {t.mean():.0f} +-{1.96 * t.std(ddof=1) / len(t) ** .5:.0f}; by domain', *(f'{v:.0f}' for v in T.mean(0)[:4]), f'| calculations {np.mean([r[1] for r in R]):.0f} | left', *(f'{v:.2f}' for v in np.mean([r[2] for r in R], 0)), flush=True)
if __name__ == '__main__':
    n, s0 = int(sys.argv[1]), int(sys.argv[2]); rnd = lambda g, s: (g.integers(1, P, (s, 2)), g.integers(0, P, (s, 2)))
    for s in (1, 8, 64):
        show(f'{s} old rules', [life(g, rnd(g, s), .5, 2) for g in (np.random.default_rng([z, s, 11]) for z in range(s0, s0 + n))])
    m = max(20, n // 5)
    for f in (.5, 0.): show(f'465 random rules, weight {f} on no link', [life(g, rnd(g, 465), f, 2) for g in (np.random.default_rng([z, 465, 11]) for z in range(s0, s0 + m))])
    C, S = (x.ravel() for x in np.meshgrid(np.arange(1, P), np.arange(P), indexing='ij')); allr = np.stack([0 * C + 1, C], 1), np.stack([0 * S, S], 1)
    for f, mt in ((0., 1), (.5, 1), (0., 2)): show(f'all 930 kinds once, weight {f} on no link, matching {"told" if mt == 1 else "not told"}', [life(np.random.default_rng([z, 5]), allr, f, mt) for z in range(s0, s0 + m)])
    g = np.random.default_rng(s0); print('share of the 930 kinds present among 465 random rules', np.round(np.mean([len({(int(a[1] * I[a[0]] % P), int((b[1] - a[1] * I[a[0]] * b[0]) % P)) for a, b in zip(*rnd(g, 465))}) / 930 for _ in range(200)]), 3))
```
