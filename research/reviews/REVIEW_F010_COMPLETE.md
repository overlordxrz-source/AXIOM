# F010 · Independent review of the all-pairs theorem V(n,k) = 1/S

**Overall verdict: established with caveats.** The Theorem of
[F010_COMPLETE](../foundations/H1/F010_COMPLETE.md) — `V(n,k) = 1/S` for every `0 ≤ k < n`, with the
closed form and the limit — is proved as stated in the deterministic model of
[REVIEW_F010_BLOCK](REVIEW_F010_BLOCK.md). I re-derived steps 1–6 by hand with explicit quantifiers,
found no failing inequality, and broke no case. Two defects are wording, not mathematics: `(0)` states
a strict inequality that is an **equality at q = 3** (O1), and the F010g post-mortem attributes a
tolerance `ε ≤ .2333` to this proof, which never derives it (O4). Three further items are
presentation (O5–O7) and three are overclaims in the *Consequences* section (O2, O3, O9).
**Propagate the theorem after fixing O1 and O4; the rest are editorial.**

Reviewed at `51ff63d` by a reviewer who did not produce the work. No file was modified except this one;
scratch in a fresh `mktemp -d`. Labels: *proved* = re-derived by hand here; *exact* = my own
`Fraction` program, no import from `experiments/`; *symbolic* = sympy was used only to put the
difference in factored `numerator/denominator` form in the variables `M = 32+u` (`u ≥ 0`) and
`r = w/8` or `w/16` (`w ∈ (0,1]`); the **sign of each factor is then argued by hand**, which is what
makes the conclusion hold for all real `M ≥ 32` and `r ∈ (0,1/8]`, not only for the powers of two; *float* = the authors' floating-point searches.

## Premises I did not re-derive

| Premise | Status | Note |
|---|---|---|
| Tree normal form and the slot regret `(B)` | NOT RUN (taken as given) | Reviewed PASS in [REVIEW_F010_BLOCK](REVIEW_F010_BLOCK.md) and re-checked numerically in [REVIEW_F010_INTERMEDIATE](REVIEW_F010_INTERMEDIATE.md). Everything below is conditional on it. |
| Pairs with `k ≤ 2` or `q = n−k ≤ 2`, and `(6,3)` | NOT RUN (taken as given) | [F010_INTERMEDIATE](../foundations/H1/F010_INTERMEDIATE.md), reviewed. I did verify (*exact*) that the settled condition `M−8 ≤ 1/W′−1/W` holds **exactly** on `{k ≤ 2} ∪ {q ≤ 2} ∪ {(6,3)}` and nowhere else, for all `n ≤ 29`; so with the new region `k ≥ 3, q ≥ 3` the pair coverage is complete, with no gap and no pair relying on two incompatible arguments. |

## Step 1 · Re-derivation of steps 1–6 with quantifiers — **PASS**

Every inequality below was re-derived for **all** `M = 2^(k+2) ≥ 32`, **all** `q = n−k ≥ 3`, **all**
`c ∈ [0,1]`, and **all** admissible `A, ℓ, h` and worlds on the fibre. With `r = 2^(−q)`, the identities
`1/W = M/(2(1−r))`, `1/W′ = M/(1−2r)`, `1/W′ − 1/W = M/(2(1−r)(1−2r)) > M/2`, `Σ_{i<p} 2/λᵢ = 2M−8`,
`Σ_{i<k} wᵢ = D(M−8)`, `w_k = DM`, `Σ wᵢ = DS = 1` are all exact (*exact*, `k ≤ 40`, `q ≤ 60`).

| Claim | Quantifier | Verdict | Evidence |
|---|---|---|---|
| `(0)` `M/2 < 1/W ≤ 4M/7` | all `M≥32, q≥3` | PASS | *symbolic*. Equality `1/W = 4M/7` exactly at `q=3`. |
| `(0)` `S < 25M/7 − 8` | — | **FAIL as written** | **Equality** at `q = 3` (*exact*: 38 of 2204 swept pairs, i.e. every `q=3`). See O1. |
| `(0)` `DM > 7/25` | all `M≥32, q≥3` | PASS, *proved* | `25M − 7S` has numerator `4(u(w−1) + 46w − 144) < 0` and denominator `w−8 < 0` for `u ≥ 0, w ∈ (0,1]` (*symbolic* form, signs by hand). Strict even at `q=3`, so O1 does no damage. |
| `(0)` `1/W′ − 1/W > M/2` | all `q≥3` | PASS, *proved* | `(1−r)(1−2r) < 1`. |
| `(1)` `ℓ ≥ cD(M−8)`, `h = ℓ + cDM ≤ A`, `B = A + c·w_p`, `c ≤ 1` | all admissible fibres | PASS, *proved* + *exact* | Ordered disjoint intervals inside `[0,1]`, lengths summing to `c·Σwᵢ = c`. Asserted per fibre in my program on 2 004 fibres across 12 pairs, 0 violations (`B = A+c·w_p` is definitional there; the content is `highᵢ−lowᵢ = c·wᵢ` for `i ≤ k`). |
| `(2)` `a_p ≥ (5g−1)/4`, so `t ≤ A ⇒ t − a_p ≤ (1−A)/4 ≤ 1/4` | every world, all `t ≤ A` | PASS, *proved* | `a_{p+1} ≤ 1` and `g ≥ A`. |
| `(3)` `a_{p+1} ≤ 5g − 4a_k ≤ 5B − 4ℓ` | every world | PASS, *proved* | `a_p ≥ a_k`; `5g−4a_k` increases with `s`. |
| **Step 1** midpoint cost `≤ λᵢ·c·wᵢ/2 = cD ≤ D`; gaps cost 0 | all `t ≤ ℓ` | PASS, *proved* | Prices `≥ a_k ≥ ℓ ≥ t` cost nothing right of any slot `≤ k`; only index `i` is uncertain in `Iᵢ`. |
| **Step 2** slot `k` when `h−t ≤ DM/2`; else slot `k−1` | all `t ∈ [ℓ,h]`, every world | PASS, *proved* | `a_k>t ⇒ λ_k(h−t) ≤ D`; `a_k ≤ t ⇒` only `a_p` can cost, `≤ 1/(4M) < D` since `DM>1/4`. In the `k−1` branch `a_k(s)<t<h−DM/2 ⇒ sc>1/2 ⇒ g−t > DM > 1/5 ⇒ a_p ≥ t`, leaving `λ_k(t−ℓ) ≤ 2D(c−½) ≤ D`. Needs `k ≥ 2`; `k ≥ 3` here. |
| **Step 3** slot `k` | all `t ∈ [h,A]` | PASS, *proved* | `a_{p+1} ≥ g ≥ A ≥ t`, so cost `≤ λ_p(t−a_p)₊ ≤ 1/(4M) < D`. |
| **Step 4** slot `p−1`, bound increasing in `c`, value `M/4 + (5/4)/W < M` at `c=1` | all `t ∈ [A, B−DM]`, every world | PASS, *proved* | Slope in `c` is `M/2+2+1/W>0`; `M − M/4 − (5/4)/W = (u+32)(3w−4)/(4(w−8))`, both factors negative, so positive (*symbolic* form, signs by hand). The max over `a_{p+1}` is at an endpoint by **convexity**, not by the break count (see O5). |
| **Step 5** slot `p`; no gap with step 4 | all `t ∈ [max(A,B−DM), t_p]` | PASS, *proved* | `a_p ≤ g ≤ B` gives `(B−t)/M ≤ D`; else `W′(t−A) ≤ D`. `B−DM ≤ A+D/W < A+D/W′ = t_p`. |
| **Step 6** coverage criterion (left cost of slot `j+1` at `t_j` `≤ D`) | `p ≤ j < n`, `t_j ≤ 1` | PASS, *proved* | Left cost falls in `t`, right cost `≤ T_j(t−A) ≤ D` up to `t_j`, and the two are never simultaneously positive in one world, so `sup` of each `≤ D` suffices. |
| **6a** bullet 1: `(3/2)D(M+1/W−1/W′) < (3/4)DM` | all `M≥32, q≥3` | PASS, *proved* | `M/2 − (M+1/W−1/W′) = −w(u+32)(w−12)/(2(w−8)(w−4))`: numerator `> 0`, denominator `> 0` (*symbolic* form, signs by hand). |
| **6a** bullet 2: `γ < (M/2−8)/(7M/2−8)` and `κγ ≤ 1` | all `M≥32, q≥3` | PASS, *proved* | `1 − κγ = −(u+32)P/[2(u+28)(w−8)(w−4)(3uw−28u+88w−832)]`. In `P` the `u`-coefficient `5w³−112w²+608w+64 ≥ 64+496w > 0` and the constant `104w³−2336w²+10880w+19456 ≥ 19456 > 0` on `w ∈ (0,1]`, so the numerator is `< 0`; in the denominator `(w−8)(w−4) > 0` and `u(3w−28)+88w−832 < 0`, so it is `< 0` (*symbolic* form, signs by hand). Also *exact* on 2204 pairs, 0 violations. The branch `A < γ` is empty unless `M/2 > 8`, which is why `M ≥ 32` is needed. |
| **6b** `q=3`: `1/T_{p+1} = 4M > S ⇒ t_{p+1} > 1` | all `M≥32` | PASS, *proved* | `4M − S` has numerator `u(w−4)+40w−192 < 0` and denominator `w−8 < 0` (*symbolic* form, signs by hand). |
| **6b** `q≥4`: `γ₂ < 3/50`, `κ < 28/3`, `κγ₂ < 2MD`, `1/(4M) < D` | all `M≥32, q≥4` | PASS, *proved* | With `w = 16r ∈ (0,1]`: `κ < 28/3` is `[u(23w−248)+536w−4736]/[6(u+28)(w−16)]`, neg/neg; `γ₂ < 3/50` is `[u(77w−104)+3592w−21376]/[150(u(3w−56)+88w−1664)]`, neg/neg; `DM−1/4` is `[u(w−8)+40w−384]/[4(u(3w−56)+88w−1664)]`, neg/neg; and `2MD − κγ₂` has positive denominator and a numerator whose `u²`, `u¹`, `u⁰` coefficients are `≥ 855`, `≥ 118800`, `≥ 2882880` on `w ∈ (0,1]` (*symbolic* form, signs by hand). `κ` decreases in `M`; `κ(32) = 5 + 1088/392 < 7.776`. |
| **6c** `j ≥ p+2`: `1/T_j > 4M > S ⇒ t_j > 1` | all `M≥32, q≥4` | PASS, *proved* | `j ≥ p+2` requires `n ≥ p+3`, i.e. `q ≥ 4`. `T_{p+2} = (1−8r)/(4M) < 1/(4M)` exactly, and `T_j` decreases in `j`, so `1/T_j > 4M > S`. (`T_{p+2} ≤ 1/(8M)` holds only at `q = 4`; at `q = 5` it is `3/(16M)`.) |
| Closed chamber only raises the supremum | — | PASS | Sup over a closure dominates sup over its interior; the decoder argument is unchanged. |

**Attack points that did not break anything.**
`t_j > 1` (6b `q=3`, 6c) is handled by the explicit `t_j ≤ 1` guard; `h < ℓ + DM/2` collapses step 2
to slot `k` alone; `c = 0` empties step 4 (`B−DM < A`) and is covered by steps 3/5/6; `A = 0` forces
`g = 0`, hence `a_p = a_{p+1} = 0`, which is exactly the failure mode of the `ε = 0` message and is
cured here; `B = 1` occurs at the extremal tiling and is covered.
Worlds with `a_{p+2},…,aₙ` anywhere above `a_{p+1}`: these indices enter only through
`Σ_{i>p} λᵢ(t−aᵢ)₊ ≤ W′(t−a_{p+1})₊` (step 4), through `T_j(t−A)` (step 6), and through
`λ_{p+2}(a_{p+2}−t)₊ ≤ 1/(4M) < D` (6b). Slots `p+3,…,n` are never used, because slot `p+2` already
has right cost `≤ T_{p+2}(t−A) < 1/(4M) < D` for all `t ≤ 1`. **PASS.**

## Step 2 · Fibre geometry, simultaneity and coverage — **PASS**

* *Projection is a segment, intervals ordered and disjoint:* the message is linear in
  `v = (a₁,…,a_k,g)` with one-dimensional kernel spanned by the alternating `u = (w₁,−w₂,…,+w_p)`;
  at one end of the segment `vᵢ = highᵢ` and `v_{i+1} = low_{i+1}`, and `a₁ ≤ … ≤ a_k ≤ a_p ≤ g` holds
  in every world, so `highᵢ ≤ low_{i+1}`. The feasible set in `v`-space is exactly
  `{sorted} ∩ [0,1]^p ∩ fibre`, because any `v` with `a_k ≤ g ≤ 1` extends to a world
  (`a_p = a_{p+1} = g`). *Proved*; and asserted per fibre in my program — with `c` read off as
  `(B−A)/w_p`, the real checks are `highᵢ − lowᵢ = c·wᵢ` for every `i ≤ k`, the intervals ordered and
  disjoint, `c ≤ 1`, `h ≤ A`, `ℓ ≥ cD(M−8)`: **0 violations in all 2 004 fibres over 12 pairs.**
* *One slot for all worlds at that `t`:* the slot schedule is a function of `(message, t)` only — every
  quantity it uses (`lowᵢ, highᵢ, ℓ, h, A, B, c, t_j`) is determined by the fibre, and every bound in
  steps 1–6 is a bound over the **whole** fibre, with the case splits (`a_k ≷ t`, `a_p ≷ t`) used only
  to show that *each* world is covered by the *same* slot. My program enforces this: it fixes the slot
  from the fibre and `t`, then maximises over all fibre vertices. **PASS.**
* *Coverage of every `t ∈ [0,1]`:* my program builds the regions literally from steps 1–6 and asserts
  that they tile `[0,1]` with no gap and no overlap (`segs[q][0] == segs[q−1][1]`, first `= 0`,
  last `≥ 1`). **No assertion failed on any of the 2 004 fibres.** The one place coverage is delicate
  is `A ≤ t ≤ t_p`, where step 4 may be empty; `B − DM ≤ A + D/W < A + D/W′ = t_p` closes it. **PASS.**

## Step 3 · My own exact-rational program — **PASS** (controls pass)

`/tmp/rev_f010_8kHowR/{check,drive,lower}.py`, written from the note's definitions only; nothing
imported from `experiments/`. All arithmetic in `fractions.Fraction`. Two independent vertex
enumerations:

1. **Brute force.** The sorted chamber is the simplex in gap coordinates `x₀..xₙ`; the fibre is that
   simplex cut by `k` message equalities, so its vertices are the nonnegative basic solutions over all
   `C(n+1, k+1)` column subsets (12 376 exact `11×11` solves per fibre at `(16,10)`).
2. **Structural.** Vertices `=` {vertices of the head polygon `{0≤a₁≤…≤a_{p+1}≤1, Ca=m}`} `×`
   {tail step vectors `(a_{p+1},…,a_{p+1},1,…,1)`}. Proved equivalent, and **verified identical sets**
   to the brute force on `(7,3), (8,4), (12,3), (9,6)` over every fibre tested (0 mismatches).

Because `R_a(j,t)` is convex in `a` the fibre maximum is at a vertex, and because it is
piecewise-linear and **convex** in `t` at fixed slot, the maximum over a region with a constant slot is
at one of its endpoints. So evaluating both endpoints of every region is **exhaustive in `t`** for that
fibre — not a grid. Fibre families: the extremal tiling (`c=1`, zero gaps, `s = 0, ⅓, ½, ⅔, 1`); collapsed
heads at 11 levels including `0`, `γ ± 10⁻⁴`, `γ₂ ± 10⁻⁴`, `DM`, `2MD`, `14/25`, `1`; intervals packed
from `0` at 15 values of `c` from `10⁻⁶` to `1` (the small-`A`, positive-`c` regime that drives 6a);
partial `c` with the slack in each of the `k+1` gaps; and 75 random levels (dense, crowded-near-zero,
sparse). 152–192 fibres and 71–75 distinct values of `c` per pair; 2 004 fibres in total.

| Pair | fibres | geometry violations | **cost > 1/S** | min slack | where tight |
|---|---|---|---|---|---|
| (7,3) (12,3) (20,3) (30,3) | 154 each | 0 | **0** | exactly 0 | step 1 midpoint, `c=1` |
| (8,4) (9,6) (10,7) (6,3) | 152–172 | 0 | **0** | exactly 0 | step 1 midpoint, `c=1` |
| (12,8) (16,10) (20,10) (24,12) | 176–192 | 0 | **0** | exactly 0 | step 1 midpoint, `c=1` |

Per-step worst `cost/D` over all fibres, exact: step 1 `1`, step 2 `1`, step 3 `≈0.41–0.65`,
step 4 `1`, step 5 `1`, step 6 slot `p+1` `1`, slot `p+2` `0.41–0.80`. **Every step is attained with
equality and none is exceeded** — the check is tight, not slack.

**Controls (predictions written before running).**

| Control | Prediction | Result |
|---|---|---|
| **Negative: `g → a_p` (ε = 0), same named slots** | must fail on unsettled pairs, at collapsed heads, in step 6a; must *not* be required to fail on `(6,3)`, which is in the old settled region | **PASS.** Fails on (7,3), (8,4), (9,6), (12,3), (12,8), (16,10), (20,10) — 18–23 of ~180 fibres each — always first at `A = 0, c = 0` in step 6a, worst `cost/D` from 1.070 to 1.248. **Does not fail on (6,3).** |
| **Tightness: target `D(1−10⁻⁹)`** | must fail everywhere, else the check is vacuous | **PASS.** Fails on (7,3), (12,3), (12,8), (16,10), at the extremal tiling. |
| **Extra: ε = 2/5** | the schedule's constants should break | **PASS.** Exact failure at (7,3) and (12,8) — of the *schedule*, not of the message (F010f's best-slot search put ε = .4 at or below 1/S). No failure found at ε = 1/10, 1/6, 1/5, 3/10 on the same fibres. |

## Step 4 · Lower bound, closed form, limit — **PASS**

* *The lower bound covers these pairs under the same model.* `k+1` nonempty consecutive blocks exist
  exactly when `n ≥ k+1`, so [REVIEW_F010_BLOCK](REVIEW_F010_BLOCK.md)'s bound applies to every
  `0 ≤ k < n`, (12,3), (12,8), (16,10), (20,10) included. *Exact*: the `k` singletons + tail partition
  reproduces `S = 3M−8+1/W` for all `n ≤ 14, 0 ≤ k < n`, 0 mismatches.
* *No partition beats it.* I minimised `Σ_b (1/L_b + 1/W_b)` over **all** compositions of `n` into
  `k+1` consecutive blocks for every `n ≤ 14`, `0 ≤ k < n`. The `k`-singletons+tail partition is the
  minimiser in **every** case (0 partitions beating it), so no block partition contradicts the upper
  bound. PASS.
* *Closed form.* `3·2^(k+2) − 8 + 2^(k+1)/(1−r) = S` exactly, `r = 2^(−(n−k))`, for all `n ≤ 39`,
  `0 ≤ k < n`, 0 mismatches (*exact*). PASS.
* *Limit.* `r → 0` gives `1/V → 3·2^(k+2) − 8 + 2^(k+1) = 7·2^(k+1) − 8`; checked against `n = 400`
  for `k = 0..4`: 6, 20, 48, 104, 216. PASS. The `k = 0,1,2` rows of the
  F010_INTERMEDIATE table agree (`4+1/W`, `16+1/W`, `40+1/W`). PASS.

## Step 5 · Forecast scoring against the results — **PASS**

Registrations [F010f](../preregistrations/F010f.md) and [F010g](../preregistrations/F010g.md) verify
against **both** DigiCert and Sectigo (`sh scripts/verify_stamp.sh …`, 4/4 `Verification: OK`), signed
`Dec 17 04:33:48 GMT` and `Dec 17 04:36:46 GMT` 2026. Local time here is `UTC−05:00` (`date +%z`), and
the `.tsr` files were written at `23:33` and `23:36` local, matching those GMT stamps; the outputs
`results/F010{f,g}/run.json` were written at `23:35:09` and `23:39:03` local, i.e. 81 s and 137 s
**after** the signatures. So "externally timestamped before running"
is **supported for the registration text**. Caveat: there is **no closing manifest** for either run
(unlike `F013b`, `AX12`–`AX24`), so the outputs and the code are not bracketed by a second signature.

| Forecast | File's score | My score | Evidence |
|---|---|---|---|
| E1 (.75) ε=1/6, no excess `> 1e−7`, all 9 unsettled pairs `n ≤ 9, k ≤ 6` | hit, "attack was weak" | **hit, confirmed** | max excess `−1.64e−5`; max `found/(1/S) = 0.99829`, so indeed it never reached `1/S`. The 9 pairs are exactly the unsettled set I computed independently. |
| E2 (.97) ε=0 reaches `≥ .999` of `1/(2M+1/W′)` | hit | **hit** | min ratio `0.9999987`. |
| E3 (.85) ε=.02 **and** ε=.4 both exceed `1/S` by `> 1e−5` at (7,3) | **missed** | **missed, confirmed** | ε=.02: `+2.89e−4` ✓; ε=.4: `−2.06e−7` ✗. |
| G1 (.93) no excess `> 1e−8`, ε=.2, 14 pairs `n ≤ 10` | hit | **hit** | max over `= −1.9e−12`. Pair list matches the unsettled set for `n ≤ 10, k ≤ 7`. |
| G2 (.95) reaches `≥ .9999` of `1/S` | hit | **hit** | min ratio `0.99999993`. Weak evidence, as the lower bound forces any good search toward `1/S`. |
| G3 (.97) ε=0 reaches `≥ .999` of old upper | hit | **hit** | min `0.99998565`. |
| G4 (.80) ε=.3 at (7,3) exceeds `1/S` by `> 1e−5` | **missed** | **missed, confirmed** | over `= −1.1e−11`, same `t` and value as ε=.2, both at the binding level. My exact check agrees that the named schedule still works at ε=3/10. |

Scoring is honest: both misses are recorded as misses, and the self-criticism "these are
floating-point searches … do not prove it" is correct. One attribution is wrong — see O4.

## Step 6 · Overclaims and omissions

| # | Where | Problem | Suggested wording |
|---|---|---|---|
| **O1** | `(0)`, line 13 | `S < 25M/7 − 8` is an **equality** when `q = 3` (every such pair; 38/2204 in my sweep). | `S ≤ 25M/7 − 8, with equality iff q = 3, and DM > 7/25 regardless.` |
| **O4** | Checks, last bullet | "The limit ε ≤ .2333 is what this proof uses" — this note never derives an admissible range for `ε`; it is written for `ε = 1/5` only, and `.2333 = (1−1/(WM))/2` is **F010f's heuristic**, not a conclusion here. | `This proof is written for ε = 1/5 alone and derives no threshold; .2333 was F010f's heuristic. An independent exact check found no failure of the same slot schedule at ε = 3/10 on 154 and 176 sampled fibres at (7,3) and (12,8), and an exact failure at ε = 2/5; so .2333 is not a threshold for the schedule either.` (The ε = 2/5 failure is a counterexample to this *schedule*, not to the message: F010f's best-slot search put ε = .4 at or below 1/S.) |
| **O2** | Consequences, bullet 1 | "roughly **halves** … for every n" overstates. The exact factor `S(k+1)/S(k)` is strictly `> 2`: `10/3` at `k=0`, `2.4` at `k=1`, `2.167` at `k=2`, tending to 2. And at `k = n−1 → n` the regret drops to `0`, not by half. | `Each further number multiplies 1/V by a factor strictly greater than 2 that tends to 2 as k grows; it is 10/3 from k=0 to k=1 and under 2.1 from k=4 on. (Storing all n prices gives regret 0, outside the theorem's range.)` |
| **O3** | Consequences, bullet 2 | "Relations between prices are worth more than the prices themselves" is rhetoric, not a theorem. | `What is proved is narrower: no message depending on only k of the prices is optimal, and an optimal message is a chain of overlapping neighbour sums.` |
| **O5** | Step 4 parenthetical; 6a bullet 1 | "its only break at `a_{p+1} = t`" overlooks the break at `a_p = t`. The conclusion is right but for a different reason. | `The bound is a sum of two (·)₊ of affine functions of a_{p+1}, hence convex, so its maximum over the feasible range is at an endpoint; bounding that endpoint by a_{p+1} = 1 is valid even when a_p ≥ a_k binds first.` |
| **O6** | Step 2 | `g − t > 1/5 ⇒ a_p ≥ (g−1/5)/(4/5) ≥ t` silently uses `t ≥ 0`. | add `(using t ≥ 0)`. |
| **O7** | Theorem statement | Does not say that the infimum is **attained**, nor which message attains it in which region, nor that the value is unchanged on the closed chamber. The theorem as stated is a value; the content is an explicit optimal encoder. | `…and the infimum is attained: by the message of F010_INTERMEDIATE when k ≤ 2 or n ≤ k+2, and by the message above when k ≥ 3 and n ≥ k+3.` |
| **O9** | Step 6 opening | "slots p+1,…,n cover everything" is true but misleading: slots `p+3,…,n` are never used, since `t_j > 1` for `j ≥ p+2`. The guard "with `t_j ≤ 1`" is load-bearing and easy to miss. | `In fact only slots p+1 and p+2 are ever used, since t_j > 1 for j ≥ p+2.` |
| **O8** | Status line | "NOT yet independently reviewed" is now stale. | Update to reference this review, and keep "not formally verified / no priority claim". |

Not an overclaim, but worth stating: the result is **conditional** on the tree normal form `(B)` and on
the F010_INTERMEDIATE cases, both reviewed elsewhere and not re-derived here; and the `ε = 1/5`
message is **not** shown to be the unique optimum (F010_INTERMEDIATE already records non-uniqueness).
The "Limits" section is accurate and should be kept verbatim; novelty remains unassessed.

## What would change the verdict

A world on some fibre of some pair with `k ≥ 3, q ≥ 3` at which the slot named by steps 1–6 costs more
than `1/S`; or a block partition of `n` into `k+1` consecutive blocks with `Σ_b H_b < S`. I searched
for the first with 2 004 exact fibres over 12 pairs including (12,3), (12,8), (16,10), (20,10),
(24,12), and for the second exhaustively for `n ≤ 14`, and found neither. The hand proof, not the
search, is what establishes the general case.
