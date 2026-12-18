# F010 manuscript check: forecast (written before experiments/f010_paper_check.py was run, 2026-12-18)

The script re-derives, in one file, every identity and inequality the manuscript's proofs use, and replays the main exact computations. It runs in seconds, so this is a light forecast, not a stamped registration.

* P1 (.97) every symbolic identity and inequality holds (U(m) closed form against the covering formula for m ≤ 40; F closed form; facts (i)–(iii); the even-step quadratic; the K = 2 base step). A failure would most likely sit in a step that is new in the manuscript: the K = 2 base via U, or the prefix-reader lower bound.
* P2 (.97) the parity-reader recursion g(n,K) equals F(n,K) exactly for all 2 ≤ K < n ≤ 40.
* P3 (.95) OW(w*) = F(n,K) exactly for all 2 ≤ K < n ≤ 13 by enumeration of all K-sets with the run formula, and the binding count matches Σ_u C(K+2−u,u)·C(n−K−1,u−1).
* P4 (.90) new in the manuscript: B/F ≤ 13/12 for every pair, with equality never attained (sup only in the limit).
* Negative controls (each must FAIL its check): a wrong gain 8J_{K−2}; w* scaled by 1 ± 1/100; the even-step inequality with the threshold c moved by 10%.
Stop rule: if P1 or P2 fails, the manuscript is not written until the failure is understood.
