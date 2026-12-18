# Independent review: F010 manuscript, Corollary 2.8 (the value of adaptivity)

Reviewer: fresh agent with no shared context (Claude Opus 5.5), 2026-12-18.
Inputs read: `research/reviews/PACKET_F010_COR28.md`; `research/papers/F010/adaptive_reading.tex` (Definitions 2.1-2.4,
Lemmas 3.2-3.3, Corollary 2.8 and its proof in Section 6, Appendix C); `experiments/f010_nonadaptive_check.py`;
`experiments/f010_direct_eval.py`; `results/F010_nonadaptive/check.{stdout,stderr}`.
Scratch: `scratch/review_f010_cor28/` (replay copy, `my_nonadaptive.py`, `my_closed_form.py` and their stdout).
No existing file was modified. No git write operations.

## Verdict

**Established with caveats.** The proof of Corollary 2.8 is sound, given Lemma 3.3 (the run formula) and, for the
ratio statements, Theorem 2.5. My own evaluator, written from Definition 2.2 without the run formula, reproduces
N(n,K) = 2^-K U(n-K) and the unique minimiser {1..K} at all 12 pairs tested. The caveats:

- **Provenance.** One cited piece of evidence does not replay. The "2,223 closed-form ratio checks" line in the
  committed stdout is printed by no committed script (see Row 3). I recomputed the content independently and it holds.
- **Wording.** Two sentences say more than is shown, listed below.

## Rows

| row | verdict | evidence |
|---|---|---|
| 1. Manuscript, Cor. 2.8 and proof | PASS (minor gaps) | Every step checked; see attack points. Two unstated but trivial facts: D > 0 when clearing denominators, and U increasing in the bound 2^-i U(m) >= 2^-(K-1) U(1). |
| 2. `f010_nonadaptive_check.py` replay | PASS (weak coverage noted) | Copied with `f010_direct_eval.py` into scratch and ran it there. Exit 0, 3.22 s. Output lines, verbatim: `n=2 done, checks so far 6, fails 0` / `n=3 done, checks so far 20, fails 0` / `n=4 done, checks so far 46, fails 0` / `n=5 done, checks so far 92, fails 0` / `n=6 done, checks so far 174, fails 0` / `min F/N over 2<=K<n<=60: 0.6923076925722099 ; 9/13 = 0.6923076923076923` / `checks run: 176; failures: 0`. These match lines 1-7 of the committed stdout. Weaknesses: the input grid is {0,1/3,2/3,1} for n<=4, {0,1/2,1} for n=5 and {0,1} for n=6. At n=6 the grid is exactly the set of 0/1 witnesses, so "no grid input exceeds the formula" tests almost nothing there. The negative control (N != 2^-K U(n-K+1)) is weak, since any distinct formula passes it. |
| 3. `results/F010_nonadaptive/check.stdout` "includes 2,223 closed-form ratio checks, 0 failures" | **FAIL (provenance)** | The committed stdout has an 8th line, `closed-form ratio checks (n<=40): 2223; failures: 0`. Neither the committed script nor its version in commit da6106e (identical, checked by diff) prints this line. My replay stops at line 7, and `diff` shows only that line missing. The committed stderr records 14.17 s of user time, against 3.18 s for the replay. So the log came from an uncommitted variant of the script. 2223 = 3 x 741, where 741 is the number of pairs 2<=K<n<=40, which suggests three real per-pair checks. Still, the line cannot be replayed. **Replacement evidence (mine):** `my_closed_form.py`, exact rationals, F computed from the J-definition 1/F = 1/B + 8J_{K-3}: `pairs=741 checks=2964 failures=0; negative control (e swapped) broke identity on 741/741 pairs`. The four checks per pair are: the A/N formula, A/N > 9/13 with the exact difference identity, B/N = (3-2x)/(4-3x) < 1, and D > 0. The mathematical content of row 3 holds. The evidence as cited does not. |

## Attack points

1. **Nonadaptive regret = max over runs of 2^-i U(m) (PASS).** A fixed S gives I(a) = {a' : a'_S = a_S}, so
   reg = sup_a rho(S,a), as stated after Remark 2.3. Lemma 3.3 gives rho(S,a) = max_runs 2^-i (hi-lo) U(m), and
   hi - lo <= 1, which is the upper side. For the attained side, fix a run {i+1..i+m} and take a_k = 0 for k <= i and
   a_k = 1 for k >= i+m+1, with anything sorted in between. This input lies in Delta_n. Then lo = a_i = 0, or lo =
   a_0 := 0 when i = 0. And hi = a_{i+m+1} = 1, or hi = a_{n+1} := 1 when i+m = n. Both end cases work. My evaluator
   reproduces the witness values directly: the per-S direct sup equals max_runs 2^-i U(m) on every read set of every
   tested pair (`mismatches=0`).
2. **Another S leaves r <= K unread, with i <= K-1 and m >= 1 (PASS).** If every index 1..K were read and |S| = K,
   then S = {1..K}. So some r <= K is unread. Its run starts at i+1 <= r, so i <= r-1 <= K-1, and m >= 1 because r is
   in the run. The cost is 2^-i U(m) >= 2^-(K-1) U(1) = 2^-K/4. This uses 2^-i decreasing and U increasing; Lemma 3.2
   states the latter, and the proof leaves the step implicit. The argument also covers |S| < K. Direct computation
   agrees: the second-best value equals 2^-K/4 exactly at every tested pair (for example (6,4): N = 3/320, second
   1/64), so the bound is tight.
3. **2^-K/4 > 2^-K U(n-K) (PASS).** U(m) = (2^m-1)/(2(3*2^m-2)) < 1/6 is equivalent to 6*2^m - 6 < 6*2^m - 4, which
   is true. The range is [1/8, 1/6), and the strict inequality gives uniqueness. Only U < 1/4 is needed.
4. **Algebra and the limit (PASS).** U(n-K) = (1-x)/(2(3-2x)), so 1/N = 2M(3-2x)/(1-x), and with eq. (Fclosed)
   A/N = 6M(3-2x)/D, where D = 26M-e-(20M-e)x. The identity 13*6M(3-2x) - 9D = 24Mx + 9e(1-x) > 0 checks by hand
   and exactly for all 741 pairs with n <= 40. The proof does not state D > 0; it holds because D >= 16M - e/2 > 0
   for x <= 1/2. The limit 9/13 needs both e/M -> 0 (K -> inf) and x -> 0 (n-K -> inf), and the statement asks for
   both. With n-K fixed the ratio tends to 6(3-2x)/(26-20x) instead, which is 0.75 at n-K = 1 and 0.6946 at n-K = 5
   (computed at K = 60). Along K = n/2, A/N - 9/13 is 2.8e-4, 2.7e-7, 2.6e-13 and 2.3e-25 at n = 20, 40, 80, 160.
   B/N = (3-2x)/(4-3x) checks out, and 1 - B/N = (1-x)/(4-3x) < 1/4 strictly.
5. **Upper side from Lemma 3.3 alone (PASS, as a dependency).** Yes. The upper side for all inputs, not only grid
   inputs, follows from Lemma 3.3 together with hi - lo <= 1, and the grid check carries none of it. The corollary
   is therefore exactly as strong as Lemma 3.3. Appendix C says Lemma 3.3 was reviewed but is not formalised. My
   probes of the upper side found nothing above the formula: 12 random rational inputs per read set for n <= 5 and 4
   for n = 6 (denominators 7, 11, 13, 17), with a 1/240 threshold grid (`grid scan exceeding formula=0`).
6. **"Less than 4/13, approached" (PASS).** 1 - A/N < 4/13 holds strictly for every 2 <= K < n, so the supremum is
   not attained, and it is approached in the joint limit. The wording is correct.

## Own recomputation of N(n,K) (task 3)

`scratch/review_f010_cor28/my_nonadaptive.py` uses no repo code. It never calls the run formula to compute a value;
the closed form is used only for comparison.

- **Inner sup.** An exact dynamic program over indices with candidate values {0, 1, t} ∪ {read values}. It is
  exact because each term is convex in its coordinate, so the maximum sits at a vertex of the fibre.
- **Outer sup.** A float scan of t on a 1/240 grid, followed by exact re-evaluation at the 6 best grid points and at
  extra candidate thresholds. Every value is computed directly from the definition, so each is a valid lower bound
  on rho.
- **sup over a.** Every 0/1 run witness, all-0, all-1, and random rationals.

Controls:

- Positive: S = {} reproduces U(1..4) = 1/8, 3/20, 7/44, 15/92.
- Negative (evaluator): dropping the sortedness constraint changes the value (1/16 becomes 5/64).
- Negative (formula): omitting the 2^-i factor disagrees on 61 read sets.

Results, all with `equal=True` and argmin = {1..K} unique:

| (n,K) | direct N | 2^-K U(n-K) | second best |
|---|---|---|---|
| (3,1) | 3/40 | 3/40 | 1/8 |
| (3,2) | 1/32 | 1/32 | 1/16 |
| (4,1) | 7/88 | 7/88 | 1/8 |
| (4,2) | 3/80 | 3/80 | 1/16 |
| (4,3) | 1/64 | 1/64 | 1/32 |
| (5,1) | 15/184 | 15/184 | 1/8 |
| (5,2) | 7/176 | 7/176 | 1/16 |
| (5,3) | 3/160 | 3/160 | 1/32 |
| (5,4) | 1/128 | 1/128 | 1/64 |
| (6,2) | 15/368 | 15/368 | 1/16 |
| (6,3) | 7/352 | 7/352 | 1/32 |
| (6,4) | 3/320 | 3/320 | 1/64 |

Limits of this computation:

- The sup over a is probed, not proved.
- The candidate thresholds include points suggested by theory, lo + (hi-lo)U(m)/W(m). This affects only which t are
  tried, not the values.
- A 1/240 grid could miss a very narrow peak.

## Wording that claims more than is shown

1. **"the prefix reader alone lowers it by 1/4 in the limit; adaptivity beyond the prefix reader adds 3/52"** (Cor. 2.8).
   - The prefix reader is itself adaptive: its final K=2 stage reads a_K and then a_{K-1} or a_{K+1} depending on the
     value. So the 1/4 is not gain without adaptivity, and "alone" invites that reading.
   - The 3/52 holds only in the limit. At finite (n,K) the extra gain is (B-A)/N, for example 0.05748 at (20,10).
   - Suggested wording: "the prefix reader (adaptive only in its last read) lowers it by (1-x)/(4-3x) < 1/4, tending
     to 1/4; the parity reader adds a further (B-A)/N, which tends to 4/13 - 1/4 = 3/52."
2. **Appendix C: "an exact check for n<=6 against a direct evaluator ... (every read set, inputs on a grid)".**
   - This is true, but it should name the grids: 1/3 for n <= 4, 1/2 for n = 5, and {0,1} for n = 6.
   - At n = 6 the grid adds essentially nothing beyond the witnesses.
3. **`research/papers/F010/README.md` line 28 and `HANDOFF.md` line 34: "176 + 2,223 checks, 0 failures".**
   - The 2,223 cannot be reproduced from committed code (Row 3).
4. **Dependency not flagged in the corollary.** The A/N formula, the 9/13 bound and the 4/13 statement use A = F,
   that is, Theorem 2.5. They inherit its status ("established with caveats"; Lemma 3.3 and the upper bound are not
   formalised). The N(n,K) part depends on Lemma 3.3 only.

## Required corrections

1. **Row 3 provenance.** Either commit the script that printed `closed-form ratio checks (n<=40): 2223`, or mark that
   line as unreplayable on the record. Do not overwrite the committed log; add a note instead. Then drop or replace
   "2,223" in the README, HANDOFF and the packet. My `scratch/review_f010_cor28/my_closed_form.py` (2,964 checks,
   0 failures) can serve as the replacement if it is copied into `experiments/`.
2. **Reword the "prefix reader alone / adds 3/52" sentence** as in wording item 1.
3. **State the grids in Appendix C** (wording item 2).
4. **Optional proof polish.** Say "since U is increasing" in the bound 2^-i U(m) >= 2^-(K-1) U(1). Note D > 0
   (D >= 16M - e/2) before multiplying out the inequality A/N > 9/13.

## Scored summary

| item | verdict |
|---|---|
| Row 1 | PASS (minor gaps) |
| Row 2 | PASS (weak grid at n = 5, 6; weak negative control) |
| Row 3 | FAIL (provenance); content independently PASS |
| Attack 1 | PASS |
| Attack 2 | PASS |
| Attack 3 | PASS |
| Attack 4 | PASS |
| Attack 5 | PASS (corollary exactly as strong as Lemma 3.3) |
| Attack 6 | PASS |
| Own N(n,K), 12 pairs | PASS (sup over a probed, not proved) |
| **Overall** | **Established with caveats** |
