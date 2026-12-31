# BESTVIEWS: how many best ways are there to *represent* a question? (31 December 2026)
**Asks:** the first half of the Vagalinski Conjecture for representations ("any problem has a number N of best, most efficient ways to an answer, also of ways to represent it", 24 December). Lemma 1 touches question 2 of 28 December (what makes a representation easiest). Not HRLR, and no evidence for structure shared by unrelated fields.
Nearest tried: [ONEIDEA](../foundations/H1/ONE_IDEA.md), different now: it counts best ways to *ask* when the questions are fixed, and names representations as not covered; here the view itself is chosen. [MINIMAL_VIEW](../foundations/H1/MINIMAL_VIEW.md): the least a view must *keep*, not how many views are cheapest. [FACTS_AND_METHODS 13(c)](../foundations/H1/FACTS_AND_METHODS.md): a change of coordinates changes no price when every reading stays available; here a view offers only its own n sums. [KNOWN_PIECES](../foundations/H1/KNOWN_PIECES.md), VIEWS1, VIEWS2: what finding one given sort of view costs.
**Published nearby** (two searches, summaries only): prices with every xor allowed do not change under invertible linear maps, and there are functions whose depth stays large in every linear view although xors make them cheap (parity decision trees, worst case); choosing a linear map to make decision diagrams small is an old engineering subject. No count of best views and no average-price version was found. No priority is claimed.

## Setting
A question f with answer yes or no about n yes/no things; all 2^n worlds alike. **View:** n independent xors of the things ("is an odd number of these true?"); inside a view each of its n xors costs 1. **Price of a view** = least average number of questions, times 2^n. **Best view** = least price; N = number of best views, order not counted. **Same idea:** an affine map of the worlds that leaves f as it is, or turns it into not-f, carries one view into the other. **D** = number of ideas among the best views. **Floor** = price if at every moment any xor may be asked.

## Proved beforehand
**Lemma 1 (ideas are looks).** Two views are the same idea exactly if f, written in them, is the same table up to order of the things, swapping yes and no of things, and swapping the answer. So D = number of different cheapest looks among all looks of the question.
*Proof.* View = invertible A, f written in it g = f∘A; order and swaps are an affine map Q of a kind that keeps every price. g' = c + g∘Q with g' = f∘A' says f∘(A Q A'⁻¹) = c + f, so S = A Q A'⁻¹ is a symmetry and A' = S⁻¹ A Q; and the other way round. ∎
**Theorem 2 (with every view allowed, structure says nothing).** Let any one-to-one renaming of the 2^n worlds count as a view. Then the least price depends only on the number m of yes worlds: it is 2^(n+1) − 2^(v+1), 2^v the largest power of 2 dividing m (0 < m < 2^n), and D = 1.
*Proof.* The leaves of a tree are blocks of 2^k worlds with one answer; the yes blocks add up to m, so one of them has at most 2^v worlds. On the way to it blocks of 2^n, 2^(n−1), …, 2^(v+1) worlds are asked: price at least their sum. Reached by cutting off at each step one half with a constant answer, chosen by the binary digits of m. With equality every other block is a leaf, and the digits of m/2^v (odd) fix the answers in order: one look. ∎
**Corollary 3.** The same number bounds every linear view and the floor from below. If some linear view reaches it, D = 1.
**Remark 4 (translation is not free).** If an xor costs as much as the number of things in it, no view is cheaper than the plain things: ask the things instead. A view saves only if its own questions can be asked directly.

## Count (exact)
All kinds of question on n = 4 and n = 5 things under affine maps (f and not-f together): known numbers without merging f and not-f are 32 and 382. Programs [views.py](../../experiments/BESTVIEWS/views.py), [control.py](../../experiments/BESTVIEWS/control.py) (written separately, uses the definition of "same idea", not Lemma 1). Seen before this registration: n = 1, 2, 3 in full (D = 1 and floor reached in all kinds) and the number of kinds for n = 4 (18). Nothing else for 4 or 5.
Control: control.py on all kinds for n = 4; if one case differs, nothing counts until the fault is named. For n = 5 the number of kinds must fit 382.

## Rules, fixed now (n = 5, the kinds that need all 5 things in every view)
- **"Mostly one best representation"** holds if D = 1 in more than half of these kinds.
- **"One view is enough"** holds if the best view reaches the floor in more than half of these kinds.
Also reported, no rule: the same for questions drawn by lot (4,000), for n = 4, N, the largest D, best against average view.

## Forecasts
|what|forecast|
|---|---|
|D = 1, n = 5, needing all|.55 of the kinds (.30 to .80); rule holds 58%|
|D = 1, n = 5, drawn by lot|.35|
|D = 1, n = 4, needing all|.85|
|largest D at n = 5|12|
|best view reaches the floor, n = 5|.35 of the kinds; rule holds 25%|
|the same, n = 4|.75|
|best / average price, middle, n = 5|.85|
|control agrees in every case at the first run|80%|
