# F010k · Readers that split at any price, against one-world lower bounds (forecast before any code, 2026-12-18)

Prior art: differs from the [F010j recursion](../../research/foundations/H1/F010_ADAPTIVE_K4.md) (first read a₂, prefix of one price) by allowing any first index r and any split of the remaining reads between prefix and tail. The F010j note lists "read a₃ first" as untested.

**Divide-and-conquer value D(n,K).** First read a_r = v. Separation by t (F010j proof, with r in place of 2): for t < v the problem is the prefix a₁..a_{r−1} on [0, v] with the original weights; for t ≥ v it is the tail on [v, 1] with weights divided by 2^r. So, with k of the remaining K − 1 reads given to the prefix (k chosen after seeing v),
  D(n,K) = min_r max_v min_k max(v·D(r−1,k), (1−v)·2^(−r)·D(n−r,K−1−k)),  D(m,k) = 0 for k ≥ m, D(m,0) = U(m,0).
D is an upper bound on A (a specific family of readers). It contains the published readers (r = 1, and r = K for K = 2) and F010j's (r = 2).

**One-world lower bound.** For a fixed world w, every deterministic reader reads some K-set S on w, and every sorted world agreeing with w on S lies in the same leaf. The leaf splits into runs of unread coordinates between read neighbours; a run of m coordinates starting after i read-or-unread coordinates, between known values lo < hi, costs (hi − lo)·2^(−i)·U(m,0) (no-information value, REVIEW_F010_BLOCK). So OW(w) = min_S max_runs, and A ≥ OW(w) for every w.

**Hand derivation before code (to be checked by it).** For K = n − 1 every run is one price, so OW is maximised by equalising λ_m(w_{m+1} − w_{m−1})/2 over m. Telescoping the chain of indices with the parity of n gives OW*(n, n−1) = 1/Σ_{m ≤ n, m ≡ n (mod 2)} 2^(m+2): 1/40, 1/80, 1/168, 1/336, 1/680, … At (6,5), reading a₃ first and splitting 1/3 or 2/2 at v = 1/21 gives 1/336. That would close the F010j bracket 1/336 ≤ A(6,5) ≤ 1/328.

**Forecasts**
* M1 (.97, control) D(n,K) = B(n,K) for K = 2, 3 and D(n,1) = U(n,1), n ≤ 14 (reviewed theorems). A violation is a bug or contradicts a reviewed result.
* M2 (.97, control) D ≤ the F010j recursion bound wherever that is defined (D contains it).
* M3 (.85) D(6,5) = 1/336.
* M4 (.60) D(n, n−1) equals OW*(n, n−1) for every n ≤ 14, so A(n, n−1) is exact for n ≤ 14.
* M5 (.40) For 4 ≤ K ≤ n − 2, n ≤ 9: a one-world world built from D's own thresholds (or found by search) reaches D(n,K) exactly for at least half the pairs.
* M6 (.50) For some pair with K ≥ 4, the best first read is neither a₁ nor a₂.
* Stop rule: if M1 or M2 fails, stop and find the error before reading anything else from the run.

**Smoke runs before the counted run (disclosed):** the composed "threshold world" fails at (5,4) (OW 1/336, not 1/168: tied prices let a reader skip one), so it is only a starting point; a search was added ([f010k_search.py](../../experiments/f010k_search.py): exact-LP alternating ascent, every bound recomputed exactly). Smoke runs showed D(n,n−1) = equaliser for n ≤ 14 (M4) and D(6,4) = OW = 3/440 before the counted run; M4 is therefore scored as a check of a forecast made before code, not a blind test.

## Scoring (2026-12-18, author; not yet reviewed)
* M1 (.97) hit: D = U(n,1) at K = 1 and D = B at K = 2, 3 for all n ≤ 14 (no violation).
* M2 (.97) hit: D ≤ the F010j recursion at every 4 ≤ K < n ≤ 10.
* M3 (.85) hit: D(6,5) = 1/336 (first read a₁, then the (5,4) reader; reading a₃ first ties).
* M4 (.60) hit (seen in a smoke run first, see above): D(n, n−1) = 1/Σ_{m ≤ n, m ≡ n} 2^(m+2) for n ≤ 14.
* M5 (.40) hit: the ascent found one-world worlds with OW = D exactly at all 20 pairs 2 ≤ K ≤ n − 2, 5 ≤ n ≤ 9. The composed threshold world reached D at none (disclosed weakness).
* M6 (.50) miss: the best first read is always a₁ (K odd) or a₂ (K even); later first reads at best tie.
Brier (.0009 + .0009 + .0225 + .16 + .36 + .25)/6 = .132.

**Pattern seen after scoring (exploratory).** All 78 values of D for 2 ≤ K < n ≤ 14 equal F(n,K) = 3(1 − x)/(26·2^K − e − (20·2^K − e)x), x = 2^(−(n−K)), e = 8 for even K and 16 for odd K. F = B at K = 2, 3. Every world the search found is w_i = 8F·J_{i−1} for i ≤ K + 1 and 8F·J_K after, with J = 0, 1, 2, 5, 10, 21, 42, 85, … (J_k = 2J_{k−1} + [k odd]).

## F010k-2 forecast (before running the explicit family beyond n = 9)
* P1 (.80) OW(w*, K) = F(n,K) for every 2 ≤ K < n ≤ 16, with w* the explicit world above. If true, A(n,K) = F(n,K) on that range, given the reviewed U(m,0) value and Claim 2 of F010j.
* P2 (.95, negative control) scaling w* by 1 ± 1/100, or moving its last tied coordinate up to 1, lowers OW below F at every pair tested.
* Stop rule: any pair where OW(w*) < F stays open (F remains an upper bound); no closed form is claimed beyond the pairs verified.

## F010k-2 scoring
* P1 (.80) hit: OW(w*) = F at all 105 pairs 2 ≤ K < n ≤ 16. **Correction (same day, advisor):** the forecast's clause "A(n,K) = F(n,K) on that range" was overclaimed for n = 15, 16, because the D table stopped at n = 14; the upper side there is covered by the induction proof in the note, or by the check below.
* P2 (.95) **miss**: scaling w* by 1 ± 1/100 lowered OW below F at 55/55 pairs, but moving the last tied price to 1 left OW = F at 45/45 (never above F). No rescue claimed.
Brier (.04 + .9025)/2 = .471.

## F010k-3 forecast (checks before the note; before running)
* Q1 (.97) D(n,K) = F(n,K) for n = 15, 16 (all 2 ≤ K < n).
* Q2 (.90) The F010i vertex evaluator `lb1`, which does not use the run formula, gives exactly F on w* at (6,4), (7,4), (7,5), (8,6), with t on the targeted set {w_i + q(w_j − w_i): q = k/120}.
* Q3 (.97) Finer-grid check of F010j Claim 2, replacing the interrupted reader_den21 run (committed empty, interrupted at the account switch): the read-a₂-first reader's exact leaf regret, maximised over all sorted worlds on the 1/21 and 1/42 grids, is ≤ 1/168, and equals 1/168 on both (the witness lies on both grids). Positive control: the published reader reaches exactly 1/160 on the 1/10 and 1/20 grids. A value above 1/168 refutes Claim 2.

## F010k-3 scoring
* Q1 (.97) hit: D = F at n = 15, 16, all K (no mismatch).
* Q2 (.90) **miss** as worded: lb1 = F at (6,4), (7,5), (8,6), but 671/94464 < F at (7,4) on the k/120 t set. Cause found after the run: the worst t of a 3-run is at 4/11 of its gap. Post hoc, with the no-information worst points added, lb1 = 7/984 = F.
* Q3 (.97) hit: read-a₂-first reader's exact leaf regret max = 1/168 on 1/21 and 1/42 grids; published reader exactly 1/160 on 1/10 and 1/20.
Brier (.0009 + .81 + .0009)/3 = .271.

## Corrections after review (2026-12-18)
* M5's registered scope was 4 ≤ K ≤ n − 2, n ≤ 9: 10/10 pairs exact (the 20/20 quoted above also counts K = 2, 3).
* Brier for F010k with M4 excluded (seen in a smoke run first): (.0009 + .0009 + .0225 + .36 + .25)/5 = .127, beside .132 with M4.
* Annotation (REVIEW_F010_LOWER, no rescoring): P2's "last tie to 1" arm could never have succeeded. Raising a_n only raises run costs, and OW ≤ A ≤ F caps it. P2 stays scored as a miss, as registered.
