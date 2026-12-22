# Independent review: the short proof of F010

Reviewer: fresh agent with no shared context (Claude Opus 5.6), 2026-12-22.
Under review: `research/papers/F010/short_proof/F010_SHORT_PROOF.md` (as of 2026-12-22 23:16).
Order of work: I read the short proof alone and tried to break it. Then I read `research/papers/F010/adaptive_reading.tex` and wrote my own code from section 1. Only after my scripts r1 to r7 were written did I open `experiments/f010_short/` and `results/F010_SHORT/`; r8 and r9 came later.
No file of the repository was changed except this new one. No git write, no network, nothing under `results/X16` opened.
**Disclosure on independence.** I consulted a second model twice: after reading both texts and before writing code, and again on a draft of this file. It saw all my work. It raised the following points: the decoder in the definition of A° and the 8/9–1/9 reader (finding 1); the prior 2/5, 2/5, 1/5 giving 1/40 (finding 3); the symmetry q ↔ 1/q and the advice to try q = 2/3 at larger n (finding 2); the reader that proves A ≤ 2/9 (finding 2); the missing monotonicity line (finding 4); the hand proof of the value 1/2 (finding 5); the meaning of "gap" and the word "analogy" (finding 6); most of the small repairs in finding 7; and the remark that K = 1 follows from Corollary 2.8. I had noted several of these myself before, but they should not be counted as two independent opinions. My own are the first pass through sections 1 to 6, all the code, the failure at q = 2/3, n = 7 and its lower bound, the bound 1/(16 + 1/A\*), the exact solver for K = 2 and the upper bounds in r9. I checked every point listed here by hand or by code. The second model also found no error in sections 2 to 4.

## Verdict

| section | verdict |
|---|---|
| 1. The problem | correct; two clarifications wanted |
| 2. Lemma 1 | **correct**; one asserted step should get its reason |
| 3. Lower bound | **correct** |
| 4. Upper bound | **correct**; the case v = 1 needs half a sentence |
| 5. What this does not say | the bound A\*/(K+1) ≤ A° ≤ A\* is **correct after the stated repair** of the definition of A°; "gives only" understates what the argument gives |
| 6. Why it works | duality, chain formula and 2/7 are correct (one missing line); the sentence about q = 2/3 is **misleading and must change**: the agreement fails at n = 7 |
| 7. Checks | true as far as it goes; it lists no check of the upper bound |

**The Theorem is proved for both versions.** I found no error in sections 2 to 4. Findings 1, 2 and 3 must be repaired before the note is shared. None of them touches the Theorem. Findings 4 to 8 are recommended.

## Findings, most serious first

### 1. Section 5: A° is not defined, and the natural reading of section 1 gives a different quantity
Section 1 defines regret with "the decoder does as well as it can from what was read", which is a guarantee separately for each thing that was read. For random reads the decoder must be chosen *jointly* with the reader. The two readings differ already at n = 2, K = 1, where A\* = 1/32.

- *Decoder that is best for what was read.* Read a₁ with probability p, else a₂. On the list (0,1) at t = 1/2 the expected cost is p/32 + (1−p)/16 ≥ 1/32. Random reads then gain nothing.
- *Joint choice.* With probability 8/9 read a₁ and use the optimal random slot. With probability 1/9 read a₂, choose slot 2 if a₂ < t and slot 1 otherwise. If a₁ ≥ t, only the second part can pay, at most (1/9)·(1/4) = 1/36. If a₁ < t, only the first part can pay, at most (8/9)·(1/32) = 1/36. So the regret is at most **1/36 < 1/32**.

The text's own example (1/6 for the fair coin) uses the joint definition; the other reading gives 1/4. The proof of the lower bound holds for every decoder, so it holds for both readings.

**Replace** "Let A°(n,K) be the smallest regret when the *reads* may be random too (a mixture of readers; the list and t are fixed before the draw; expected cost)." **by** "Let A°(n,K) be the smallest value of sup over (a,t) of the expected cost, over all probability distributions on pairs (reader, decoder rule). The list and t are fixed before the draw. The decoder rule is chosen together with the reader: it need not be the best guarantee for what happened to be read."

### 2. Section 6: "it held for weights q^k with q = 1/3, 1/2, 2/3, 3/2, 2" suggests something false
(a) **q = 2/3 fails, at the first size beyond the tests.** The repository's test (`results/F010_SHORT/f1_3.txt`) stops at n = 6. For n = 7, K = 2, weights (2/3)^0,…,(2/3)^6 and the first version, the bound of section 6 is 520/2471 = 0.21044 (runs {1},{2},{3..7}), but A = 2/9 = 0.22222.

*By hand, A ≥ 2/9.* A single position of weight λ costs λ/2 per unit height.
- First read a₂: answer 0. If the second read is a₃, answer 0; then {4..7} costs 0.2261. If it is a later one, answer 1; then a₃ is unread and costs at least (4/9)/2 = 2/9. If it is a₁, {3..7} stays and costs more.
- First read a₁: answer 0. The rest then costs at least 1/3.
- First read a₃ or later: answer 1. Then {1,2} with at most one more read costs at least 1/3.

My own explicit readers (r9) reach the bound for q = 1/3 and q = 2/3 at every K for n ≤ 6, which proves equality there; at n = 7 the only failure for q = 2/3 is K = 2. *By hand, A ≤ 2/9.* Read a₂ = v. If v ≤ 4/9, read a₄: {1} costs at most v/2 ≤ 2/9, {3} at most 2/9 and {5,6,7} at most 0.1341. If v > 4/9, read a₁: {3..7} costs at most 0.3634·(5/9) < 0.202.

With randomised slots the first gap for q = 2/3 at K = 2 is at n = 12 (ratio 1.0041). For K = 2, first version, gaps appear for n ≤ 18 at q = 5/8 (n = 10) and q = 31/50 (n = 12), but not at q = 3/5, 1/2, 2/5 or 1/3.

(b) **q = 3/2 and q = 2 are not separate evidence.** Replacing a_i by 1 − a_{n+1−i}, t by 1 − t and j by n − j turns weights q^k into q^{−k} up to a factor. So 3/2 is 2/3 again, and 2 is 1/2, which is the Theorem. The only independent successes were q = 1/3 and q = 2/3, and the second is an artefact of small n.

(c) The text does not say which version, n and K were tested. The tests were n ≤ 6 and the first version; q = 4/5 only n = 4.

**Replace** the last two sentences of section 6 **by** "That the third agrees as well is special to some weights. Replacing a_i by 1 − a_{n+1−i} shows that weights q^k and q^{−k} give the same problem, so take q ≤ 1. All of the following is for the first version. For q = 1/2 it holds by the Theorem. For q = 1/3 it held in every case tested (n ≤ 7, all K; K = 2 to n = 18). For q = 2/3 it holds for n ≤ 6 but fails at n = 7, K = 2 (bound 520/2471, true value 2/9). For q = 3/4, 4/5 and 1 it fails already at n = 4, K = 2. For which q it holds for all n is not known to me."

### 3. Section 5: "The proof of section 3 gives only" understates the argument
The same argument with a different list gives more. If the pairs cost D_1,…,D_{K+1}, not necessarily equal, then q_i·D_i ≤ regret for each i and Σ q_i ≥ 1. So the regret is at least 1/(1/D_1 + … + 1/D_{K+1}). For random reads the best list is not the one that makes all D_i equal. For K = 1 take w = (0,1,…,1):

  A°(n,1) ≥ 1/(1/U\*(1) + 1/A\*(n,1)) = 1/(16 + 1/A\*(n,1)), for example 1/48 instead of 1/64 at n = 2 and 3/112 instead of 3/128 at n = 3.

Three lists do better still. At n = 2, K = 1, t = 1/2, put probabilities 2/5, 2/5, 1/5 on (0,0), (0,1), (1,1). Whichever price is read, the best expected cost is 1/40. (If a₁ is read as 0, slots 1 and 2 cost (2/5)·(1/16) each; if a₂ is read as 1, slot 1 costs (1/5)·(1/8) and slot 0 costs (2/5)·(1/8).) With finding 1: **1/40 ≤ A°(2,1) ≤ 1/36 < A\*(2,1) = 1/32.**

**Replace** "The proof of section 3 gives only" **by** "The proof of section 3 gives at once", **and add** after the proof: "This is not sharp. For n = 2, K = 1 it gives 1/64, while 1/40 ≤ A° ≤ 1/36 < 1/32 = A\*, so random reads really help there. *Upper bound:* with probability 8/9 read a₁ and use the best random slot; with probability 1/9 read a₂ and choose slot 2 if a₂ < t, slot 1 otherwise. If a₁ ≥ t only the second part can cost anything, at most (1/9)(1/4); if a₁ < t only the first, at most (8/9)(1/32). *Lower bound:* take t = 1/2 and the lists (0,0), (0,1), (1,1) with probabilities 2/5, 2/5, 1/5; whichever price is read, every slot rule costs at least 1/40 on average. Whether A° < A\* for all K < n is not known to me."

### 4. Section 6: the duality needs a line that is missing
The step from "reads hit every too expensive run" to "the regret of a read set" uses that a larger run never costs less. For arbitrary weights this is not obvious from the text. It is true: a slot in the larger run has at least as much weight on each side as the nearest slot of the smaller run, and hi − lo is at least as large.
**Add** after "and runs are intervals.": "A run inside a larger run never costs more, for any positive weights, because every slot of the larger run has at least as much weight on either side and hi − lo is at least as large."

### 5. Section 6: 1/2 is exact, needs no grid, and belongs to the first version
Upper bound: always read a₂ and a₃; what remains is {1} and {4}, each at most 1/2. Lower bound: if a₁ or a₂ is read first, answer 0; positions 3 and 4 (at least) are then open on [0,1] with one read left, and one of them stays unread at cost at least 1/2. For a₃ or a₄ use the mirror image. In the second version the numbers are 1/6 against 1/4.
**Replace** "For four prices with equal weights and two reads, the bound gives 2/7, while exact play on a price grid shows that at least 1/2 is unavoidable." **by** "For four prices of weight 1 and two reads, the bound gives 2/7 in the first version, while the true value is 1/2: reading a₂ and a₃ guarantees 1/2, and whichever price is read first, the answer 0 (for a₁, a₂) or 1 (for a₃, a₄) leaves two neighbouring prices open on [0,1] with one read left. (Second version: 1/6 against 1/4.)"

### 6. Section 6: two terms and the comparison with query complexity
- "With a gap between neighbours" must mean that at least one position lies strictly between two neighbouring runs of the chain. "The cost of a run of unit height" is never given for general weights.
  **Replace** "with c(run) the cost of a run of unit height" **by** "with c(run) the cost of a run with hi − lo = 1 (first version max_j (1/T_j + 1/P_{j+1})^{−1}, second version W/4, W being the weight of the run)", **and** "in a chain with a gap between neighbours" **by** "in a chain, that is, runs with at least one position strictly between any two neighbours".
- The comparison is fair as an analogy, not as an identity. The task is a relation with a tolerance, not a function, and in a pair neither list need be w, whereas in block sensitivity a block is one changed input compared with w itself.
  **Replace** "disjoint pairs are block sensitivity, the best single list is certificate complexity, adaptive reading is decision-tree depth" **by** "disjoint pairs play the part of block sensitivity, the best single list that of certificate complexity, and adaptive reading that of decision-tree depth. This is an analogy: here a block is a place where two lists conflict with each other, not with w".
- "For every choice of weights" is **right** (for each list, hence for the best list), given finding 4.
- The Nisan and Gallai attributions are from memory in the note. I could not check them without a network.

### 7. Small repairs in sections 1 to 4 (none is a gap in the argument)
- **Section 1.** "Largest" should be "supremum". **Replace** "is the largest cost over all lists a and thresholds t" **by** "is the supremum of the cost over all lists a and thresholds t". For A\*, **add**: "If the list could depend on the draw, the value would go back to A, since the average over the draw of the worst costs is at least the least worst cost."
- **Section 2, Lemma 1.** **Replace** "Let positions i+1,…,i+m be unread" **by** "Let i+1,…,i+m be a maximal block of unread positions". **Add** "with 0 ≤ j ≤ m−1" to max_j.
- **Section 2, "So the largest value over θ is attained where…".** True, but only asserted. **Add**: "The cost of slot j falls until θ = P_j/W and rises after it. Between P_j/W and P_{j+1}/W every slot below j costs at least T_jθ and every slot above j+1 at least P_{j+1}(1−θ), so the minimum there is min(T_jθ, P_{j+1}(1−θ)), and the two curves cross inside this interval."
- **Section 2, Remark.** "For reads fixed in advance by a deterministic rule" reads as non-adaptive. **Replace by** "for reads chosen by a deterministic rule, which may be adaptive".
- **Section 3.** **Replace** "It looks at a set S of K positions" **by** "It looks at a set S of at most K positions". **Add** after "so some pair is not told apart": "The decoder then uses the same slot (or the same random slot) for both lists, and by Lemma 1(b) one of them costs at least D at a suitable t."
- **Section 4.** Rescaling to [v,1] divides by 1 − v. **Add** after "multiplied by 2^{−p}(1−v)": "(if v = 1, all later prices are 1 and nothing is left to pay)".

### 8. Section 7 omits what was not checked
The note's checks concern the lower construction and the algebra of H. Section 7 mentions no check of the upper bound. The repository has one that the note leaves out: `results/F010_SHORT/f1_4.txt` compares a recursion over readers, computed with the run formula, with the claimed values for 2 ≤ K < n ≤ 7 in both versions. The specific reader (R1)/(R2) was not executed on lists there; my check below does that. **Add**: "The upper bound was checked by a recursion over readers for n ≤ 7, and the independent review ran the reader of section 4 on about 20,000 lists per version for n ≤ 8." The remark "for K ≥ 2" is unnecessary: the closed form also holds at K = 1, where it equals U(n−1)/2.

## How I tried to break sections 2 to 5

- **Ties, prices 0 and 1, lo = hi.** A run with lo = hi has no threshold strictly inside, so it costs 0, as the formula says. If t equals a price, both sums vanish for that price. The open intervals of different runs are disjoint, so each t concerns one run only. The decoder knows t, so one rule attains the maximum over runs for all t.
- **Slots outside the run** pay the same as the nearest end plus nonnegative terms, for every list. This also holds for random slots.
- **Order of supremum and minimum.** For deterministic reads the value is sup over (what was read, t), then min over slots, then sup over lists that fit. The proof respects this in both directions.
- **w and its pairs.** Position K+1 exists because K < n. Positions after K+1 matter only for the last pair, whose lists differ from w exactly there. All lists of all pairs are sorted. For k = 1 the lowered list equals w, which does no harm.
- **K odd or even, K = 1, K = n−1, n = 2.** The sums match. H(n−2,K−1) = H(K−1,K−1) = 0 occurs only at n = K+1, and there no reciprocal is taken. In (R2), y > 0 whenever K < n, so 0 < c < 1.
- **(R2) at v = 0, v = 1 and v near c** is legal; budgets 1 + (K−1) and 2 + (K−2) are right, and K−1 ≤ n−2 holds.
- **Second version.** The adversary picks the list before the draw; this matters, and the note says so. The value is the same formula with U\* because Lemma 1 and the three facts about U are all that sections 3 and 4 use.
- **Random reads.** A random adaptive reader is a mixture of deterministic ones. For each of these, if its reads on w miss the set of pair i, its reads and answers on both lists of pair i are those on w. The sets are disjoint and at most K are hit. The pair and the threshold may depend on i, because the adversary knows the reader's distribution, not the draw. So the bound is right.
- **Honesty.** The note says plainly that A° is not known. It does not say whether A° < A\* ever happens; it does (finding 3).

## Comparison with the manuscript

- Model, weights, slots and regret are the same (Definitions 2.1 and 2.2). The manuscript's reader makes exactly K different reads; the note allows fewer, which changes nothing.
- The list w is the manuscript's w\* (w_{k+1} = 8F·J_k), and the reader is the manuscript's parity reader with the same c. What is new in the lower bound is the certificate: K+1 disjoint places, of which K reads must miss one. It replaces the case split of Theorem 5.2 over all read sets. The upper bound replaces the polynomial Q(x) of Lemma 4.5(c) by one inequality.
- **Gained:** the second version; the bound for random reads; one formula for all K ≥ 1. The value at K = 1 in the first version is not new: it is Corollary 2.8, since a reader with one read is non-adaptive.
- **Lost:** the prefix reader and the ratio 12/13, the non-adaptive value, the description of the binding read sets (Remark 5.3), and the explicit continuity statements (Remark 2.9). None is needed for the Theorem.
- The short proof does not silently use a lemma of the manuscript. Lemma 1 contains the run formula with its own proof, and the remark on information sets is argued in place.
- The Lean check covers the *old* case split and w\*. It does not carry over to the new argument.

**Fit for use.** With the repairs of findings 1 to 7 it is fit to stand beside the manuscript's proof, and sections 2 to 4 could replace the manuscript's lower bound and algebra. I recommend keeping the old proof as well, because the formal verification and Remark 5.3 refer to it. No human has checked either proof.

## What I checked by code

All in exact fractions unless marked LP (floating point). Prices restricted to a grid limit only the adversary, so a grid game gives a *lower* bound on the true value. A grid value above H would refute the Theorem; none occurred.

| check | result |
|---|---|
| Lemma 1(a), first version, leaf regret from the definition against the formula, n ≤ 4 | 279 cases, 0 mismatches |
| Lemma 1(a), second version, by LP over all slot mixtures, n ≤ 4 | 125 cases, largest difference below 1e-12 |
| Section 3: w and all pairs legal, each pair costs at least H, from the cost definition, 1 ≤ K < n ≤ 10 | 45 of 45 in each version; with 1.01·H, 45 of 45 fail, as they must |
| Section 4: the reader itself, run on 20,076 lists per version, n ≤ 8, including v = 0, v = 1, v = c and c ± 10⁻⁶ | never above H; reaches H exactly in 28 of 28 pairs (n,K); with c enlarged by 20%, H is exceeded in 12 of 12 even-K pairs |
| Best adaptive reader against all grid prices, leaves from the definition, first version | (2,1) 1/16, (3,1) 3/40, (3,2) 1/40, (4,3) 1/80, all equal to H |
| The same with formula leaves, first version | equal to H at all 16 pairs run on grids that contain w, up to (6,5) = 1/336, (6,4) = 3/440 and (7,2) = 31/1000 |
| The same, second version | equal to H at all 13 pairs run, for example (4,2) 3/176, (5,2) 7/368, (5,4) 1/336, (6,5) 1/672 |
| Grids that do not contain w, for example (3,2) on 1/7 | below H (5/224 < 1/40), as they should be |
| Single-list duality, random weights, both versions | 358 cases, 0 failures; run cost never decreased when a run grew |
| Chain formula against the best list on a grid | never exceeded in 94 cases, reached in 61; equals H for F010 weights, n ≤ 7, both versions |
| Fair-coin example of section 5 | three lists 1/6 (LP); worst pair among all lists on the 1/6 grid 1/8 |
| Weights q^k, q = 1/3, 1/2, 2/3, n ≤ 7, all K, both versions: explicit readers against the chain bound | equal in every case except q = 2/3, n = 7, K = 2, first version (ratio 1.056) |
| q = 2/3, n = 7, K = 2 | exact solver 2/9; explicit reader 2/9 (r10); brute-force grid games (10, 14 and 20 levels) also give 2/9 > 520/2471 |

Random reads, second-version slots (LP lower bounds on A°, joint decoder, against the claim of section 5):

| (n,K) | A\*/(K+1) | LP lower bound on A° | A\* |
|---|---|---|---|
| (2,1) | 0.015625 | 0.025345 | 0.031250 |
| (3,1) | 0.023438 | 0.034757 | 0.046875 |
| (3,2) | 0.004167 | 0.005826 | 0.012500 |
| (4,2) | 0.005682 | 0.007491 | 0.017045 |
| (4,3) | 0.001563 | 0.002727 | 0.006250 |
| (5,4) | 0.000595 | 0.000977 | 0.002976 |

The lower bound of section 5 is never violated. For (2,1) I can go further. If p is the probability of reading a₁, the worst lists are (0,0), (0,1), (1,1), and the regret at t is the largest of [p(1−t)/8 + (1−p)t/4]·t(1−t)/(1−t+t²), p·t(1−t)/8 and (1−p)·t(1−t)/4. Minimising the maximum over t numerically gives A°(2,1) ≈ 0.02536 (about 1/39.4) at p ≈ 0.811. That number is numerical; the bounds 1/40 and 1/36 are proved above.

## What I could not check
- The Nisan and Gallai attributions, and any novelty claim (no network).
- Whether A° < A\* for all (n,K). I proved it only for (2,1). The LP values for other pairs are lower bounds and do not show it.
- The true value for other weights in general. My exact solver covers K = 2; for K ≥ 3 I have only upper and lower bounds, which happen to agree in the cases listed.
- For large n, K the Theorem rests on the proof as read, not on computation.

## Appendix: my scripts
Run in one directory with `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 19 /opt/homebrew/bin/python3 <file>` (Python 3.14.7, numpy 2.4.4, scipy 1.17.1). Each took under a minute.

### r1_model.py
```python
"""Referee code, written from section 1 only (definition of cost and regret). Exact fractions.
Part A: definition-level leaf regret (no run formula) against the run formula, versions 1 and 2.
Part B: lower-bound list w and its K+1 pairs, checked from the cost definition.
Part C: explicit (R1)/(R2) reader run on many lists, leaf regret by definition (small n) or run formula."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cwr
import random, sys
lam=lambda i:F(1,2**(i+1))
def cost(a,j,t,L=None):
    n=len(a); s=F(0)
    for i in range(1,n+1):
        l=lam(i) if L is None else L[i-1]
        if i<=j: s+=l*max(a[i-1]-t,F(0))
        else: s+=l*max(t-a[i-1],F(0))
    return s
def runs(n,S):
    out=[];i=1
    while i<=n:
        if i in S: i+=1; continue
        s=i
        while i<=n and i not in S: i+=1
        out.append((s,i-1))
    return out
def vertices(n,S,val):
    """step lists on every run: extreme points of the set of lists that agree with the reads"""
    R=runs(n,S); lists=[{}]
    for (s,e) in R:
        lo=val[s-1] if s>1 else F(0); hi=val[e+1] if e<n else F(1)
        new=[]
        for d in lists:
            for q in range(e-s+2):
                dd=dict(d)
                for k in range(s,e+1): dd[k]=lo if k-s<q else hi
                new.append(dd)
        lists=new
    res=set()
    for d in lists:
        d=dict(d); d.update(val); res.add(tuple(d[k] for k in range(1,n+1)))
    return sorted(res)
def leaf_v1(n,S,val):
    """sup_t min_j max_lists cost, exactly: piecewise linear in t, candidates = crossings of linear pieces"""
    V=vertices(n,S,val)
    pts=sorted(set([F(0),F(1)]+[x for a in V for x in a]))
    best=F(0)
    for l,r in zip(pts,pts[1:]):
        # each cost is affine on [l,r]
        g=[]
        for j in range(n+1):
            lines=set()
            for a in V:
                y0,y1=cost(a,j,l),cost(a,j,r); lines.add((y0,y1))
            g.append(lines)
        cand={F(0),F(1)}
        al=sorted(set().union(*g))
        for (p0,p1),(q0,q1) in combinations(al,2):
            den=(p1-p0)-(q1-q0)
            if den!=0:
                u=(q0-p0)/den
                if 0<=u<=1: cand.add(u)
        for u in cand:
            best=max(best,min(max(y0+(y1-y0)*u for y0,y1 in ls) for ls in g))
    return best
def U1(m): x=F(1,2**m); return (1-x)/(6-4*x)
def U2(m): return (1-F(1,2**m))/8
def runformula(n,S,val,U):
    b=F(0)
    for s,e in runs(n,S):
        lo=val[s-1] if s>1 else F(0); hi=val[e+1] if e<n else F(1)
        b=max(b,F(1,2**(s-1))*(hi-lo)*U(e-s+1))
    return b
def H(n,K,U):
    if K==n: return F(0)
    if K==0: return U(n)
    return 1/(F(2**K)/U(n-K)+sum(F(2**(k-1)) for k in range(K-1,0,-2))/U(1))
def reader(a,n,K,U,off=0,v0=F(0),cfac=F(1)):
    """explicit recursive reader of section 4 on the sublist a[off:], rescaled; returns set of read positions"""
    N=n-off
    if K==0: return set()
    if K==N: return set(range(off+1,n+1))
    if v0==1: return set()       # nothing left to pay
    sc=lambda x:(x-v0)/(1-v0)
    if K%2==1:
        return {off+1}|reader(a,n,K-1,U,off+1,a[off],cfac)
    y=H(N-2,K-2,U)/4; c=cfac*y/(U(1)+y); v=sc(a[off+1])
    if v<c: return {off+2}|reader(a,n,K-1,U,off+2,a[off+1],cfac)
    return {off+1,off+2}|reader(a,n,K-2,U,off+2,a[off+1],cfac)
if __name__=="__main__":
    random.seed(1); err=0; cnt=0
    # A: run formula vs definition, version 1
    for n in range(1,5):
        for K in range(0,n+1):
            for S in combinations(range(1,n+1),K):
                for vals in cwr([F(0),F(1,7),F(2,5),F(1)],K):
                    val=dict(zip(S,vals)); cnt+=1
                    if leaf_v1(n,set(S),val)!=runformula(n,set(S),val,U1): err+=1; print("RF mismatch",n,S,vals)
    print("A run formula vs definition (version 1): cases",cnt,"mismatches",err)
    # B
    for name,U in (("v1",U1),("v2",U2)):
        c2=0;bad=0;neg=0;negfail=0
        for n in range(2,11):
            for K in range(1,n):
                for fac in (F(1),F(101,100)):
                    D=H(n,K,U)*fac
                    w=[F(0),F(0)]
                    for k in range(1,K+1): w.append(w[k-1]+D*2**(k-1)/U(1))
                    w=w+[w[K+1]]*(n-K-1); L=w[1:]
                    ok=len(L)==n and all(0<=x<=1 for x in L) and all(L[i]<=L[i+1] for i in range(n-1))
                    prs=[]
                    for k in range(1,K+1):
                        lo,hi=w[k-1],w[k+1]; A=L[:];B=L[:];A[k-1]=lo;B[k-1]=hi; prs.append((A,B,lo,hi,1,{k}))
                    prs.append((L[:K]+[w[K]]*(n-K),L[:K]+[F(1)]*(n-K),w[K],F(1),n-K,set(range(K+1,n+1))))
                    for A,B,lo,hi,m,D_i in prs:
                        ok&= all(A[i]<=A[i+1] and B[i]<=B[i+1] for i in range(n-1)) and max(B)<=1 and min(A)>=0
                        diff={i+1 for i in range(n) if A[i]!=L[i] or B[i]!=L[i]}
                        ok&= diff<=D_i
                        if name=="v1":
                            W=(1-F(1,2**m))/2; th=F(1,4)/(W+F(1,4))   # P_1/(T_0+P_1)
                            t=lo+th*(hi-lo)
                            forced=min(max(cost(A,j,t),cost(B,j,t)) for j in range(n+1))
                        else:
                            t=(lo+hi)/2     # equal mixture of the two lists: lower bound for every random slot
                            forced=min((cost(A,j,t)+cost(B,j,t))/2 for j in range(n+1))
                        ok&= forced>=D
                    if fac==1:
                        c2+=1; bad+=(not ok)
                    else:
                        neg+=1; negfail+=(not ok)
        print("B",name,"(n,K) pairs",c2,"failures",bad,"| negative control 1.01*H: tried",neg,"fail as they must",negfail)
    # C upper bound: explicit reader
    for name,U in (("v1",U1),("v2",U2)):
        tot=0;viol=0;tight=0;pairs=0;ctrl=0
        for n in range(2,9):
            for K in range(1,n):
                h=H(n,K,U); mx=F(0); mxc=F(0); pairs+=1
                y=H(n-2,K-2,U)/4 if K>=2 else F(1); c=y/(U(1)+y)
                special=[F(0),F(1),c,c-F(1,10**6),c+F(1,10**6),h/U(1),2*h/U(1),1-h,F(1,2)]
                special=[x for x in special if 0<=x<=1]
                L=[]
                for _ in range(700):
                    L.append(sorted(random.choice(special) if random.random()<.6 else F(random.randint(0,997),997) for _ in range(n)))
                D=h; w=[F(0),F(0)]
                for k in range(1,K+1): w.append(w[k-1]+D*2**(k-1)/U(1))
                L.append((w+[w[K+1]]*(n-K-1))[1:]); L.append([F(0)]*n); L.append([F(1)]*n)
                for z in range(n+1): L.append([F(0)]*z+[F(1)]*(n-z)); L.append([F(0)]*max(z-1,0)+([c] if z else [])+[F(1)]*(n-z))
                for a in L:
                    S=reader(a,n,K,U)
                    assert len(S)<=K or a.count(1)>0
                    r=runformula(n,S,{i:a[i-1] for i in S},U); mx=max(mx,r); tot+=1; viol+= r>h
                    S=reader(a,n,K,U,cfac=F(6,5)); mxc=max(mxc,runformula(n,S,{i:a[i-1] for i in S},U))
                tight+= mx==h; ctrl+= (K%2==0 and mxc>h)
        print("C",name,"lists run",tot,"over",pairs,"pairs; regret above H:",viol,"; pairs where H is reached exactly:",tight,"; even-K pairs broken by c*1.2:",ctrl)
```

### r2_games.py
```python
"""Referee code. (1) random-slot leaf from the definition by LP against the run formula.
(2) exact minimax over ALL adaptive readers when prices lie on a grid (a lower bound for A and A*; above H would refute)."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cwr
from functools import lru_cache
import numpy as np, sys, time
from scipy.optimize import linprog
from r1_model import cost,runs,vertices,runformula,leaf_v1,U1,U2,H
def leaf_v2_at(n,V,t):
    M=np.array([[float(cost(a,j,t)) for j in range(n+1)] for a in V])
    A=np.hstack([M,-np.ones((len(V),1))]); c=np.zeros(n+2); c[-1]=1
    r=linprog(c,A_ub=A,b_ub=np.zeros(len(V)),A_eq=[[1]*(n+1)+[0]],b_eq=[1],bounds=[(0,None)]*(n+2)); assert r.status==0
    return r.fun
cnt=0;above=0;worst=0
for n in range(1,5):
    for K in range(0,n):
        for S in combinations(range(1,n+1),K):
            for vals in cwr([F(0),F(2,5),F(1)],K):
                val=dict(zip(S,vals)); V=vertices(n,set(S),val); f=float(runformula(n,set(S),val,U2))
                pts=sorted({F(0),F(1)}|set(vals)); ts=[(a+b)/2 for a,b in zip(pts,pts[1:])]+[F(i,12) for i in range(13)]
                best=max(leaf_v2_at(n,V,t) for t in ts); cnt+=1; worst=max(worst,abs(best-f)); above+= best>f+1e-9
print("random-slot leaf by LP vs run formula: cases",cnt,"max |difference|",worst,"above formula",above)
def grid_game(n,K,G,leaf):
    """state: tuple of (pos,val index); reader minimises, prices maximise"""
    @lru_cache(None)
    def V(st):
        if len(st)==K: return leaf(st)
        rd=dict(st); best=None
        for p in range(1,n+1):
            if p in rd: continue
            lo=max([v for q,v in st if q<p],default=0); hi=min([v for q,v in st if q>p],default=G)
            w=None
            for v in range(lo,hi+1):
                x=V(tuple(sorted(st+((p,v),))))
                if w is None or x>w: w=x
                if best is not None and w>=best: break
            if best is None or w<best: best=w
        return best
    return V(())
if __name__=="__main__":
    print("grid game with DEFINITION leaves (version 1):")
    for (n,K,G) in ((2,1,4),(3,1,4),(3,2,5),(4,3,10)):
        t0=time.time(); lf=lambda st:leaf_v1(n,{p for p,_ in st},{p:F(v,G) for p,v in st})
        g=grid_game(n,K,G,lf); print(" ",(n,K),"grid",G,"game",g,"H",H(n,K,U1),"equal",g==H(n,K,U1),round(time.time()-t0,1),"s")
    print("grid game with run-formula leaves:")
    for nm,U,cs in (("v1",U1,((2,1,6),(3,1,12),(3,2,5),(3,2,7),(3,2,30),(4,1,10),(4,2,13),(4,3,10),(4,3,30),(5,2,13),(5,3,None),(5,4,21),(5,1,8),(6,1,8),(6,2,None),(6,5,42))),
                    ("v2",U2,((2,1,6),(3,1,12),(3,2,5),(3,2,7),(3,2,30),(4,1,10),(4,2,11),(4,3,10),(4,3,30),(5,2,None),(5,3,None),(5,4,21),(5,1,8),(6,1,8),(6,2,None),(6,5,42)))):
        for (n,K,G) in cs:
            t0=time.time(); h=H(n,K,U)
            if G is None:
                s=h/U(1); w=[F(0),F(0)]
                for k in range(1,K+1): w.append(w[k-1]+s*2**(k-1))
                G=1
                for x in w: G=G*x.denominator//__import__('math').gcd(G,x.denominator)
            if G>60: print(" ",nm,(n,K),"needs grid",G,"skipped"); continue
            sc=[U(m) for m in range(n+1)]
            def lf(st):
                S={p for p,_ in st}; d=dict(st); d[0]=0; d[n+1]=G; b=F(0)
                for s,e in runs(n,S): b=max(b,F(d[e+1]-d[s-1],G*2**(s-1))*sc[e-s+1])
                return b
            g=grid_game(n,K,G,lf); print(" ",nm,(n,K),"grid",G,"game",g,"H",h,"equal" if g==h else ("BELOW" if g<h else "ABOVE!!"),round(time.time()-t0,1),"s",flush=True)
```

### r3_random_reads.py
```python
"""Referee code: random reads (section 5). Joint (reader, decoder) randomisation, list and t fixed before the draw.
LP over realisation flows; price grid and t grid restrict only the adversary, so LP values are LOWER bounds on A-ring."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cwr
import numpy as np, scipy.sparse as sp, sys, time
from scipy.optimize import linprog, minimize_scalar
from r1_model import cost,H,U1,U2
def Aring_lp(n,K,prices,ts):
    lists=list(cwr(prices,n)); idx={}
    def var(key):
        if key not in idx: idx[key]=len(idx)
        return idx[key]
    states=[set() for _ in range(K+1)]
    for a in lists:
        for k in range(K+1):
            for S in combinations(range(n),k): states[k].add(tuple((p,a[p]) for p in S))
    rows=[];rhs=[]   # equalities
    for k in range(K):
        for st in states[k]:
            r={}
            rd={p for p,_ in st}
            for p in range(n):
                if p not in rd: r[var(("x",st,p))]=1.0
            if k==0: rows.append(r); rhs.append(1.0)
            else:
                for q in st: 
                    pr=tuple(z for z in st if z!=q); v=var(("x",pr,q[0])); r[v]=r.get(v,0)-1.0
                rows.append(r); rhs.append(0.0)
    for st in states[K]:
        for t in ts:
            r={var(("z",st,t,j)):1.0 for j in range(n+1)}
            for q in st:
                pr=tuple(z for z in st if z!=q); v=var(("x",pr,q[0])); r[v]=r.get(v,0)-1.0
            rows.append(r); rhs.append(0.0)
    val=var("V"); ub=[]
    for a in lists:
        for t in ts:
            r={val:-1.0}
            for S in combinations(range(n),K):
                st=tuple((p,a[p]) for p in S)
                for j in range(n+1):
                    c=float(cost(a,j,t))
                    if c: r[var(("z",st,t,j))]=c
            ub.append(r)
    N=len(idx)
    def mat(R):
        I=[];J=[];X=[]
        for i,r in enumerate(R):
            for j,x in r.items(): I.append(i);J.append(j);X.append(x)
        return sp.csr_matrix((X,(I,J)),shape=(len(R),N))
    c=np.zeros(N); c[val]=1
    s=linprog(c,A_ub=mat(ub),b_ub=np.zeros(len(ub)),A_eq=mat(rows),b_eq=rhs,bounds=(0,None),method="highs"); assert s.status==0,s.message
    return s.fun,s,idx
def harmonic(n,K):
    """best bound 1/sum(1/D_i) obtainable from the K+1 pairs by choosing the list w freely"""
    from scipy.optimize import minimize
    u=[float(U2(1))]*K+[float(U2(n-K))]
    def D(d):
        w=np.concatenate([[0,0],np.cumsum(d)]) # w0=0,w1=0,w2..w_{K+1}
        return [2.0**-(k-1)*(w[k+1]-w[k-1])*u[k-1] for k in range(1,K+1)]+[2.0**-K*(1-w[K])*u[K]]
    f=lambda d: sum(1/max(x,1e-12) for x in D(d))
    best=None
    for seed in range(6):
        x0=np.random.default_rng(seed).dirichlet(np.ones(K+1))[:K]
        r=minimize(f,x0,bounds=[(0,1)]*K,constraints=[{"type":"ineq","fun":lambda d:1-sum(d)}],method="SLSQP",options={"maxiter":500})
        if best is None or r.fun<best: best=r.fun
    return 1/best
if __name__=="__main__":
    f=lambda x:F(x)
    # hand certificate: 2/5,2/5,1/5 on (0,0),(0,1),(1,1) at t=1/2 for n=2,K=1
    t=F(1,2); Ls=[((F(0),F(0)),F(2,5)),((F(0),F(1)),F(2,5)),((F(1),F(1)),F(1,5))]
    vals=[]
    for i in range(2):
        tot=F(0)
        for v in (F(0),F(1)):
            tot+=min(sum(p*cost(a,j,t) for a,p in Ls if a[i]==v) for j in range(3))
        vals.append(tot)
    print("three-list prior at t=1/2: best reply cost when a1 is read, a2 is read:",vals,"-> A-ring(2,1) >= ",min(vals))
    # explicit reader 8/9, 1/9
    def expl(a,t,p=F(8,9)):
        c=F(0)
        if a[0]<t:
            s=(t-a[0])/(1-a[0]); c+=p*(s*cost(a,2,t)+(1-s)*cost(a,1,t))
        else: c+=p*cost(a,0,t)
        c+=(1-p)*(cost(a,2,t) if a[1]<t else cost(a,1,t)); return c
    g=[F(i,40) for i in range(41)]
    print("explicit reader (8/9: a1 + optimal slot; 1/9: a2 + biased slot): worst cost on the 1/40 grid",max(expl(a,t) for a in cwr(g,2) for t in g),"A*(2,1) =",H(2,1,U2))
    # leafwise minimax decoder: no gain
    def leafwise(a,t,p):
        c=F(0)
        if a[0]<t: s=(t-a[0])/(1-a[0]); c+=p*(s*cost(a,2,t)+(1-s)*cost(a,1,t))
        if a[1]>t: s=t/a[1]; c+=(1-p)*(s*cost(a,1,t)+(1-s)*cost(a,0,t))
        else: c+=(1-p)*cost(a,2,t)
        return c
    print("leafwise minimax decoder, list (0,1), t=1/2, p=P(read a1) = 0,1/4,..,1:",[str(leafwise((F(0),F(1)),t,F(i,4))) for i in range(5)])
    # exact characterisation for n=2,K=1 (derived in the review): V(p,t)
    def V(p,t):
        both=(p*(1-t)/8+(1-p)*t/4)*t*(1-t)/(1-t+t*t)
        return max(both,p*t*(1-t)/8,(1-p)*t*(1-t)/4)
    T=np.linspace(0.001,.999,2001)
    res=minimize_scalar(lambda p:max(V(p,t) for t in T),bounds=(0.5,1),method="bounded",options={"xatol":1e-10}); print("n=2,K=1 value from the closed characterisation: A-ring =",res.fun,"at p =",res.x," 1/value",1/res.fun)
    print("LP lower bounds on A-ring and the claims of section 5")
    q=lambda m:[F(i,m) for i in range(m+1)]
    for n,K,P,T in ((2,1,q(1),q(40)),(2,1,q(4),q(20)),(2,1,q(10),q(20)),(3,1,q(1),q(24)),(3,1,q(4),q(16)),(4,1,q(1),q(24)),(3,2,q(5),q(20)),(4,2,q(11),q(11)),(4,3,q(5),q(10)),(5,4,q(4),q(8))):
        t0=time.time(); v,_,_=Aring_lp(n,K,P,T); a=float(H(n,K,U2))
        print(f"  n={n} K={K} prices/{len(P)-1} t/{len(T)-1}: LP {v:.6f}  A*/(K+1) {a/(K+1):.6f}  best-list pair bound {harmonic(n,K):.6f}  A* {a:.6f}  LP/A* {v/a:.3f}  {time.time()-t0:.1f}s",flush=True)
```

### r4_weights.py
```python
"""Referee code for section 6. General positive weights L (list of Fractions)."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cwr
from functools import lru_cache
import random, sys, time, math
from r1_model import cost,runs,vertices
def c1(L,s,e):
    W=sum(L[s-1:e]); P=F(0); b=F(0)
    for i in range(s,e+1):
        T=W-P; P+=L[i-1]; b=max(b,1/(1/T+1/P))
    return b
def c2(L,s,e): return sum(L[s-1:e])/4
def table(L,c): n=len(L); return {(s,e):c(L,s,e) for s in range(1,n+1) for e in range(s,n+1)}
def chainmax(R,C):
    best=F(0); d=[]
    for s,e in R:
        x=1/C[s,e]+max([y for (s2,e2),y in d if s>=e2+2],default=F(0)); d.append(((s,e),x)); best=max(best,x)
    return best
def disjoint_families(n,m):
    def rec(st,m):
        if m==0: yield (); return
        for s in range(st,n+1):
            for e in range(s,n+1):
                for r in rec(e+1,m-1): yield ((s,e),)+r
    return rec(1,m)
def bound(L,K,c):
    C=table(L,c); return max((1/chainmax(R,C),R) for R in disjoint_families(len(L),K+1))
def fixed_regret(S,w,C):
    n=len(w); a=[F(0)]+list(w)+[F(1)]
    return max([C[s,e]*(a[e+1]-a[s-1]) for s,e in runs(n,S)],default=F(0))
def onelist(w,K,C): return min(fixed_regret(set(S),w,C) for S in combinations(range(1,len(w)+1),K))
def disj_value(w,K,C):
    n=len(w); a=[F(0)]+list(w)+[F(1)]
    return max(min(C[s,e]*(a[e+1]-a[s-1]) for s,e in R) for R in disjoint_families(n,K+1))
def grid_game(n,K,G,C):
    @lru_cache(None)
    def V(st):
        if len(st)==K:
            d=dict(st); d[0]=0; d[n+1]=G
            return max([C[s,e]*F(d[e+1]-d[s-1],G) for s,e in runs(n,{p for p,_ in st})],default=F(0))
        rd=dict(st); best=None
        for p in range(1,n+1):
            if p in rd: continue
            lo=max([v for q,v in st if q<p],default=0); hi=min([v for q,v in st if q>p],default=G); w=None
            for v in range(lo,hi+1):
                x=V(tuple(sorted(st+((p,v),))))
                if w is None or x>w: w=x
                if best is not None and w>=best: break
            if best is None or w<best: best=w
        return best
    return V(())
if __name__=="__main__":
    random.seed(7)
    # monotone run cost, duality for a single list, any weights
    mono=0;dual=0;cn=0
    for _ in range(60):
        n=random.randint(2,6); L=[F(random.randint(1,30),random.randint(1,9)) for _ in range(n)]
        for c in (c1,c2):
            C=table(L,c)
            for (s,e) in C:
                for (s2,e2) in C: mono+= (s2<=s and e<=e2 and C[s,e]>C[s2,e2])
            w=sorted(F(random.randint(0,12),12) for _ in range(n))
            for K in range(1,n): cn+=1; dual+= onelist(w,K,C)!=disj_value(w,K,C)
    print("run cost not monotone under inclusion:",mono,"; single-list duality fails:",dual,"of",cn)
    # best single list over a grid never exceeds chain bound; it reaches it
    ex=0;rc=0;cn=0
    for _ in range(25):
        n=random.randint(2,4); L=[F(random.randint(1,6)) for _ in range(n)]
        for c in (c1,c2):
            C=table(L,c)
            for K in range(1,n):
                b=bound(L,K,c)[0]; m=max(onelist(w,K,C) for w in cwr([F(i,8) for i in range(9)],n)); cn+=1; ex+= m>b; rc+= m==b
    print("best grid list above chain bound:",ex,"of",cn,"(equal:",rc,")")
    for nm,c in (("v1",c1),("v2",c2)):
        L=[F(1)]*4; b=bound(L,2,c); C=table(L,c)
        print(nm,"equal weights 1, n=4,K=2: chain bound",b,"grid games",[str(grid_game(4,2,G,C)) for G in (2,7,12)],"; fixed set {2,3}:",max(fixed_regret({2,3},w,C) for w in cwr([F(0),F(1)],4)))
    print("F010 weights: chain bound equals H?",end=" ")
    from r1_model import H,U1,U2
    bad=0
    for n in range(2,8):
        L=[F(1,2**(i+1)) for i in range(1,n+1)]
        for K in range(1,n):
            bad+= bound(L,K,c1)[0]!=H(n,K,U1); bad+= bound(L,K,c2)[0]!=H(n,K,U2)
    print("mismatches",bad)
```

### r5_q.py
```python
"""weights q^k: chain bound against the grid game. game>bound is rigorous evidence of a gap; game==bound on a grid is not proof of equality.
Rounding prices to the grid 1/G gives A <= game + sum(L)/(2G)."""
from r4_weights import *
import time
t00=time.time()
qs=[F(1,3),F(1,2),F(2,3),F(3,2),F(2),F(3,4),F(4,3),F(4,5),F(1)]
for q in qs:
    for nm,c in (("v1",c1),("v2",c2)):
        out=[]
        for n,K,Gs in ((3,1,(12,)),(3,2,(12,30)),(4,2,(12,30,42)),(4,3,(12,20)),(5,2,(12,30)),(5,3,(12,18)),(6,2,(12,18)),(6,3,(12,))):
            L=[q**k for k in range(n)]; b,R=bound(L,K,c); C=table(L,c); g=max((grid_game(n,K,G,C),G) for G in Gs)
            out.append(f"({n},{K}) {float(g[0]/b):.4f}{'*' if g[0]>b else ''}")
            if time.time()-t00>170: print("time"); raise SystemExit
        print("q=%s"%q,nm,"game/bound (* = gap proved):"," ".join(out),flush=True)
```

### r6_exactK2.py
```python
"""K=2, any positive weights: exact continuous value of the game (no grid).
After reading a_p=v there is one read left. In a segment of height h with one read at q the worst answer is an end point
(max of an increasing and a decreasing linear function), so the segment costs h*M with M=min_q max(C(left),C(right)).
A(n,2)=min_p sup_v min( max(v*M_left,(1-v)*C_right), max(v*C_left,(1-v)*M_right) )."""
from r4_weights import *
def exact2(L,c):
    n=len(L); C=table(L,c); Z=lambda s,e: C[s,e] if s<=e else F(0)
    def M(s,e):
        if s>e: return F(0)
        return min(max(Z(s,q-1),Z(q+1,e)) for q in range(s,e+1))
    best=None
    for p in range(1,n+1):
        a,b=M(1,p-1),Z(p+1,n); d,e=Z(1,p-1),M(p+1,n)
        cand={F(0),F(1)}
        for x in (a,d):
            for y in (b,e):
                if x+y>0: cand.add(y/(x+y))
        val=max(min(max(v*a,(1-v)*b),max(v*d,(1-v)*e)) for v in cand)
        if best is None or val<best: best=val
    return best
if __name__=="__main__":
    from r1_model import H,U1,U2
    for n in range(3,12):
        L=[F(1,2**(i+1)) for i in range(1,n+1)]
        assert exact2(L,c1)==H(n,2,U1) and exact2(L,c2)==H(n,2,U2)
    print("exact K=2 solver reproduces H(n,2) for n=3..11, both versions")
    print("equal weights n=4:",exact2([F(1)]*4,c1),exact2([F(1)]*4,c2))
    for q in (F(1,3),F(1,2),F(3,5),F(13,20),F(2,3),F(7,10),F(18,25),F(3,4),F(4,5),F(9,10),F(1)):
        for nm,c in (("v1",c1),("v2",c2)):
            r=[]
            for n in range(3,13):
                L=[q**k for k in range(n)]; r.append(exact2(L,c)/bound(L,2,c)[0])
            print("q=%-6s %s exact A / chain bound for n=3..12:"%(q,nm)," ".join("%.4f"%float(x) if x!=1 else "1" for x in r),flush=True)
    # check sup candidates: grid game never above exact, for random weights
    random.seed(3); bad=0; hit=0; nn=0
    for _ in range(40):
        n=random.randint(3,5); L=[F(random.randint(1,9)) for _ in range(n)]
        for c in (c1,c2):
            e=exact2(L,c); g=grid_game(n,2,30,table(L,c)); nn+=1; bad+= g>e or e>g+sum(L)/60; hit+= g==e
    print("random weights: grid game outside [exact - sum/(2G), exact]:",bad,"of",nn,"equal",hit)
```

### r7_confirm.py
```python
from r6_exactK2 import *
from r1_model import vertices
def leafdef(L,S,val):
    """version 1 leaf from the cost definition with weights L; exact sup over t"""
    n=len(L); V=vertices(n,S,val); pts=sorted(set([F(0),F(1)]+list(val.values()))); best=F(0)
    for l,r in zip(pts,pts[1:]):
        g=[{(cost(a,j,l,L),cost(a,j,r,L)) for a in V} for j in range(n+1)]
        # undominated lines only
        g=[{x for x in s if not any(y!=x and y[0]>=x[0] and y[1]>=x[1] for y in s)} for s in g]
        al=set().union(*g); cand={F(0),F(1)}
        for (p0,p1),(q0,q1) in combinations(sorted(al),2):
            den=(p1-p0)-(q1-q0)
            if den!=0 and 0<=(q0-p0)/den<=1: cand.add((q0-p0)/den)
        for u in cand: best=max(best,min(max(y0+(y1-y0)*u for y0,y1 in s) for s in g))
    return best
q=F(2,3); L=[q**k for k in range(7)]
b,R=bound(L,2,c1); e=exact2(L,c1); print("q=2/3,n=7,K=2 version 1: chain bound",b,float(b),"runs",R,"exact A",e,float(e),"ratio",float(e/b))
b2,R2=bound(L,2,c2); e2=exact2(L,c2); print("  version 2 same point: ratio",float(e2/b2))
L12=[q**k for k in range(12)]; print("  version 2, n=12: ratio",float(exact2(L12,c2)/bound(L12,2,c2)[0]))
# brute-force game on a grid, leaves from the cost definition, lower bound on A
import itertools
for G in (10,14,20):
    memo={}
    def lf(st):
        if st not in memo: memo[st]=leafdef(L,{p for p,_ in st},{p:F(v,G) for p,v in st})
        return memo[st]
    # run-cost leaves for the full game, definition leaves for the first reads' certifying answers
    g=grid_game(7,2,G,table(L,c1)); print("  grid",G,"game",float(g),"game > bound:",g>b)
C=table(L,c1); G=20; bad=0; cnt=0
random.seed(5)
for _ in range(60):
    p=sorted(random.sample(range(1,8),2)); v=sorted(random.randint(0,G) for _ in range(2))
    st=dict(zip(p,[F(x,G) for x in v])); d=dict(st); d[0]=F(0); d[8]=F(1)
    x=max([C[s,e_]*(d[e_+1]-d[s-1]) for s,e_ in runs(7,set(p))]); cnt+=1; bad+= x!=leafdef(L,set(p),st)
print("  leaf regret from the definition = run formula with these weights:",cnt-bad,"of",cnt)
print("  certificate: answer v_p to a first read of p, then the best second read still costs:")
n=7; Z=lambda s,e_: C[s,e_] if s<=e_ else F(0)
M=lambda s,e_: F(0) if s>e_ else min(max(Z(s,q_-1),Z(q_+1,e_)) for q_ in range(s,e_+1))
for p in range(1,8):
    a,bb,d,ee=M(1,p-1),Z(p+1,n),Z(1,p-1),M(p+1,n); f=lambda v:min(max(v*a,(1-v)*bb),max(v*d,(1-v)*ee))
    vs=[F(i,20) for i in range(21)]; vb=max(vs,key=f); print("   p=%d answer %s cost %.6f  > bound %.6f: %s"%(p,vb,float(f(vb)),float(b),f(vb)>b))
# sizes: smallest n with a gap at K=2..3 for q=2/3 and 1/3 via K=2 exact; larger K by grid
for q in (F(1,3),F(2,5),F(1,2),F(3,5),F(31,50),F(5,8),F(63,100),F(2,3)):
    for nm,c in (("v1",c1),("v2",c2)):
        first=next((n for n in range(3,19) if (lambda L:exact2(L,c)>bound(L,2,c)[0])([q**k for k in range(n)])),None); print("  q=%s %s first n<=18 with a gap at K=2: %s"%(q,nm,first),flush=True)
```

### r8_misc.py
```python
from r4_weights import *
from r1_model import H,U1,U2
import numpy as np
from scipy.optimize import linprog
# (i) grid sizes left out in r2: every price list w fits these grids
for n,K,G in ((5,2,29),(6,2,61),(6,3,54),(6,4,50),(7,2,125)):
    L=[F(1,2**(i+1)) for i in range(1,n+1)]
    if n==6 and K==4: G=42
    h=H(n,K,U1); s=h/U1(1); den=1; w=[F(0),F(0)]
    for k in range(1,K+1): w.append(w[k-1]+s*2**(k-1)); den=den*w[-1].denominator//math.gcd(den,w[-1].denominator)
    if den>130 or (K>=4 and den>60): print((n,K),"grid",den,"too large"); continue
    t0=time.time(); g=grid_game(n,K,den,table(L,c1)); print((n,K),"grid",den,"game",g,"H",h,g==h,round(time.time()-t0,1),"s",flush=True)
    if time.time()-t0>40: break
# (ii) section 5 example: two prices of weight 1, fair coin, joint decoder
def val(lists,t,L=(F(1),F(1)),p=(.5,.5)):
    keys=sorted({(i,a[i]) for a in lists for i in range(2)}); N=3*len(keys)+1; ub=[];eq=[]
    for a in lists:
        r=np.zeros(N); r[-1]=-1
        for i in range(2):
            k=keys.index((i,a[i]))
            for j in range(3): r[3*k+j]+=p[i]*float(cost(a,j,t,L))
        ub.append(r)
    for k in range(len(keys)): r=np.zeros(N); r[3*k:3*k+3]=1; eq.append(r)
    c=np.zeros(N); c[-1]=1; s=linprog(c,A_ub=np.array(ub),b_ub=np.zeros(len(ub)),A_eq=np.array(eq),b_eq=np.ones(len(keys)),bounds=(0,None)); return s.fun
g=[F(i,6) for i in range(7)]; T=[F(i,12) for i in range(13)]; al=list(cwr(g,2)); tri=[(F(0),F(0)),(F(0),F(1)),(F(1),F(1))]
print("three lists together:",max(val(tri,t) for t in T),"at t=1/2:",val(tri,F(1,2)),"; worst over ALL pairs of lists on the 1/6 grid:",max(val([a,b],t) for a,b in combinations(al,2) for t in T))
print("all lists on the 1/6 grid together:",max(val(al,t) for t in T))
# (iii) closed form at K=1, and version ratio
bad=0; rat=[]
for n in range(2,30):
    for K in range(1,n):
        x=F(1,2**(n-K)); M=2**K; e=8 if K%2==0 else 16; bad+= H(n,K,U1)!=3*(1-x)/(26*M-e-(20*M-e)*x); rat.append(H(n,K,U2)/H(n,K,U1))
        bad+= not (F(1,2)<=H(n,K,U2)/H(n,K,U1)<F(3,4))
print("closed form of the manuscript, K>=1, n<30: mismatches",bad,"; A*/A ranges over",float(min(rat)),float(max(rat)))
# (iv) K=1 pair bound with the better list: 1/(16+1/A*)
print("K=1 random-read bound 1/(16+1/A*):",[str(1/(16+1/H(n,1,U2))) for n in range(2,6)],"against A*/2:",[str(H(n,1,U2)/2) for n in range(2,6)])
```

### r9_upper.py
```python
"""An explicit family of readers (first read p, then a fixed split of the remaining budget chosen after seeing the value) gives an
UPPER bound on A for any weights. Upper bound == chain bound proves equality of the two for that n,K,q."""
from r6_exactK2 import *
def upper(L,c):
    C=table(L,c)
    @lru_cache(None)
    def g(s,e,k):
        if e-s+1<=k: return F(0)
        if k==0: return C[s,e]
        best=None
        for p in range(s,e+1):
            o=[(g(s,p-1,a),g(p+1,e,k-1-a)) for a in range(k)]
            cand={F(0),F(1)}|{y/(x+y) for x,_ in o for _,y in o if x+y>0}
            v=max(min(max(z*x,(1-z)*y) for x,y in o) for z in cand)
            if best is None or v<best: best=v
        return best
    return g
if __name__=="__main__":
    for q in (F(1,3),F(1,2),F(2,3)):
        for nm,c in (("v1",c1),("v2",c2)):
            for n in range(2,8):
                L=[q**k for k in range(n)]; g=upper(L,c)
                r=[(K,g(1,n,K)/bound(L,K,c)[0]) for K in range(1,n)]
                assert all(x>=1 for _,x in r)
                assert n<3 or g(1,n,2)==exact2(L,c)
                print("q=%s %s n=%d: K with upper bound == chain bound: %s ; otherwise ratio: %s"%(q,nm,n,[K for K,x in r if x==1],[(K,round(float(x),4)) for K,x in r if x!=1]),flush=True)
    q=F(2,3); L=[q**k for k in range(7)]; C=table(L,c1); print("c{4..7}",float(C[4,7]),"c{3}",C[3,3],"c{3..7}",float(C[3,7]))
```

### r10_two_ninths.py
```python
"""q=2/3, n=7, K=2, first version: explicit reader with regret 2/9 (upper half of A = 2/9)."""
from r4_weights import *
L=[F(2,3)**k for k in range(7)]; C=table(L,c1)
print("c{1}",C[1,1],"c{3}",C[3,3],"c{5..7}",float(C[5,7]),"c{3..7}",float(C[3,7]))
# read a2=v. v<=4/9: read a4. v>4/9: read a1. Costs are linear in the prices, so end points suffice.
low=max(C[1,1]*F(4,9),C[3,3],C[5,7]); high=C[3,7]*F(5,9)
print("case v<=4/9:",low,"case v>4/9:",float(high),"regret <=",max(low,high))
w=F(0); g=[F(i,18) for i in range(19)]
for a in cwr(g,7): 
    S={2,4} if a[1]<=F(4,9) else {1,2}
    w=max(w,fixed_regret(S,a,C))
    if a[0]>F(1,18): break
print("worst on lists with a1 in {0,1/18} on the 1/18 grid:",w)
```
