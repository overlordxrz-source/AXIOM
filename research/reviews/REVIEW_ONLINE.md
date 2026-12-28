# Review of ONLINE_QUESTIONS.md (28 December 2026, independent reviewer)
Subject: ONLINE_QUESTIONS.md, online.py, logs online_1..3. My code and logs: scratch/review_online/.

**Verdict: Theorems 9 and 10 established with caveats. "What it says" not established: points 1 and 3 fail, point 2 holds for n ≥ 2 only.**

## Statements
- **d is a distance: PASS.** f(q|q'') ≤ f(q|q') + f(q'|q'') (buy both sets). As f(q|q') ≤ f(q), a conditional price is infinite only if q is unanswerable; Theorem 10 is then trivial.
- **10(a): PASS**; stronger: f(Q) ≤ min f(q) + Tree (root at the cheapest).
- **10(b): statement PASS, proof PARTIAL.** a_j ≤ f(q_j|q_i) ≤ d holds for every tie. "Round trip through m points ≥ mL" fails for m = 1 (r = 1). Fix: add q₁, which is ≥ L from every later question with a ≥ L; then the r-th largest a is ≤ 2Tree/(r+1) and the bound improves to f(q₁) + 2(H(T) − 1)Tree.
- **9, k = t²n + t: PASS** (t²n − t + 1 suffices). Some size is needed (below).
- **9, lemma: result PASS, reason PARTIAL.** Private unknowns sit in one bundle, so a combination giving q splits into per-bundle combinations free of them; under n readings of a bundle there is none. "Each carries all n − 1 unknowns" is not enough: any n − 1 readings of a bundle need independent private parts (generic weights).
- **9, opponent, "every solver": PASS.**
- **9, drawing lots: PASS, proof absent.** While the bill is under tn, the next question is touched with probability ≤ t(tn − 1)/(k − t + 1); summing gives ≥ tn(1 − (t²n − t)/(k − t + 1)). "Worth nothing" → "worth at most a share t²n/(k − t)".
- **"No solver ever pays more than T times": FAIL as worded** (waste is possible); true for greedy. "Worst there is": PASS.

## Own numbers
- Theorem 10: 1,440 worlds by lot (2–5 questions; 451 with an unanswerable question, 371 with infinite conditional prices, 289 with a question = sum of two others), 34,956 orders, all ties: triangle, (a) with min, (b) and sharper (b) never broken. Control: min of the two directions breaks the triangle 1,024 times. **Caveat:** greedy never exceeded f(q₁) + 1·Tree (largest greedy/bound 0.83): no check here or in the note tests the factor 2H.
- Lemma, full search over all unknown readings, (k, t, n) = (5,3,2), (5,3,3), (4,2,4), (4,3,4): everything else known, 18/18 cost exactly n; partial knowledge, 24/24. Controls: one own reading bought → n − 1 (4/4); non-generic bundle → 2 (4/4). The note's check searched only q's bundles.
- Online strategies (count model, matches real readings 120/120): five, from own bundle to expected-value look-ahead. At the theorem's k (2,2,10; 3,2,21; 3,3,30 for t,n,k) none goes below tn, against the opponent or by lot. At small k they do: k = 4, t = 3, n = 3: 8 against the opponent, 6.9 by lot.
- Replay: logs 1–3 reproduced exactly (time cut removed, worlds fixed at 43, 249, 227).

## What it says
1. **FAIL.** Tree/f is a one-sided sufficient condition, not a separator. (i) One bundle of n readings mixing all k questions: Tree/f(Q) = 1.5, 2.4, 3.3 (k = 3, 4, 5), yet greedy pays exactly f(Q) in every order and tie, for any subset, knowing nothing of the future. Every pair there saves half, so Tree does not measure savings visible in pairs: d prices q given the *answer* q′, greedy keeps the *readings*. (ii) Theorem 9's world, t = 2, n = 3: Tree/f = 0.75, yet every solver loses 1.5 (→ 2 = T); Theorem 10 promises 2.25. For T ≤ 3 and Tree ≥ f(Q) it gives no more than the trivial T; "about 2 ln T" understates 1 + 2H(T−1)·Tree/f. (iii) Theorem 9's loss comes from many possible groups (large k), not from Q.
2. **PARTIAL.** True for n ≥ 2 (k = 4, t = 2, n = 3: the only cheapest group plan uses no own reading); for n = 1, 5 of 6 cheapest plans do.
3. **FAIL.** Greedy uses no finder; the pair quantity only bounds afterwards, and overstates (1(i)). Theorem 9 defeats every solver (even one knowing all prices): the blindness is the unknown future, not pairwise comparison. "Almost wholly in the first" rests on worlds of ≤ 7 unknowns, where overlap is forced.

## Proposed wording
Point 1: "If Tree(Q)/f(Q) is small, greedy loses at most 1 + 2H(T−1)·Tree/f(Q). A large ratio does not imply a loss (one shared bundle); Theorem 9's loss needs many possible groups." Title and Theorem 9: "savings of a group that cannot be foreseen are lost".
