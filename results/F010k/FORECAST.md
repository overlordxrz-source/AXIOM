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
