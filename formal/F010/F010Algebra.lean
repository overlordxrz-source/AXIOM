/-
F010 manuscript (research/papers/F010/adaptive_reading.tex): the algebraic and arithmetic layer,
checked in core Lean 4 (v4.34.0-rc2), no Mathlib.

Conventions. `L k = J_{k-1}` (so `L 0 = J_{-1} = 0`, `L 1 = J_0 = 0`, `L 2 = J_1 = 1`, ...),
`M = 2^K`, `X = 2^(n-K)` (so `x = 1/X`). Every rational statement of the manuscript is used here
in cleared-denominator integer form; the step "cross-multiplying by positive denominators" is not
formalized. What is NOT here: the run formula, the no-information covering lemma, reader
composition, and the exhaustiveness of the lower-bound case split (they need Mathlib-level
infrastructure; see formal/F010/SCOPE.md).
-/

/-- `L k = J_{k-1}`, the Lichtenberg sequence A000975 shifted by one. -/
def L : Nat → Int
  | 0 => 0
  | 1 => 0
  | k + 2 => L k + 2 ^ k

theorem one_le_two_pow (k : Nat) : (1:Int) ≤ 2 ^ k := by
  induction k with
  | zero => decide
  | succ k ih => rw [Int.pow_succ]; omega

theorem sq_nonneg' (y : Int) : 0 ≤ y ^ 2 := by
  have : y ^ 2 = y * y := by grind
  rw [this]
  rcases Int.le_total 0 y with h | h
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -y := by omega
    have e : y * y = (-y) * (-y) := by grind
    rw [e]; exact Int.mul_nonneg h' h'

/-- Closed form: `3 L k = 2^k - 1` for even `k`, `2^k - 2` for odd `k`. -/
theorem L_closed (k : Nat) : 3 * L k = 2 ^ k - (if k % 2 = 0 then 1 else 2) := by
  induction k using Nat.strongRecOn with
  | ind k ih =>
    match k with
    | 0 => simp [L]
    | 1 => simp [L]
    | k + 2 =>
      have h := ih k (by omega)
      have hp : (2:Int) ^ (k + 2) = 4 * 2 ^ k := by
        rw [Int.pow_succ, Int.pow_succ]; omega
      have hm : (k + 2) % 2 = k % 2 := by omega
      simp only [L, hm]
      split <;> split at h <;> omega

/-- The defining recurrences of A000975: `J_{2k} = 2 J_{2k-1}` and `J_{2k+1} = 2 J_{2k} + 1`. -/
theorem L_rec (k : Nat) : L (k + 1) = 2 * L k + (if k % 2 = 0 then 0 else 1) := by
  have h1 := L_closed k
  have h2 := L_closed (k + 1)
  have hp : (2:Int) ^ (k + 1) = 2 * 2 ^ k := by rw [Int.pow_succ]; omega
  have hm : ((k + 1) % 2 = 0) ↔ ¬ (k % 2 = 0) := by omega
  by_cases hk : k % 2 = 0
  · have : ¬ ((k + 1) % 2 = 0) := by omega
    simp only [hk, this, ite_true, ite_false] at h1 h2 ⊢; omega
  · have : (k + 1) % 2 = 0 := by omega
    simp only [hk, this, ite_true, ite_false] at h1 h2 ⊢; omega

/-- Floor formula: `J_k = ⌊2^(k+1)/3⌋`, i.e. `L (k+1) = 2^(k+1) / 3`. -/
theorem L_floor (k : Nat) : L (k + 1) = (2 ^ (k + 1) : Int) / 3 := by
  have h := L_closed (k + 1)
  split at h <;> omega

/-- Fact (i): `J_k - J_{k-2} = 2^(k-1)`, i.e. `L (b+2) - L b = 2^b`. -/
theorem fact_i (b : Nat) : L (b + 2) - L b = 2 ^ b := by
  simp only [L]; omega

/-- `L` is nondecreasing. -/
theorem L_mono_succ (k : Nat) : L k ≤ L (k + 1) := by
  have h := L_rec k
  have h0 : 0 ≤ L k := by
    have := L_closed k
    have hp : (1:Int) ≤ 2 ^ k := one_le_two_pow k
    split at this <;> omega
  split at h <;> omega

/-- Fact (ii) in the form used: `3 (J_a - J_b) ≥ 2^(a+1) - 2^(b+1) - 1`. -/
theorem fact_ii (a b : Nat) : 3 * (L a - L b) ≥ 2 ^ a - 2 ^ b - 1 := by
  have ha := L_closed a
  have hb := L_closed b
  split at ha <;> split at hb <;> omega

/-- The key arithmetic step of the lower bound (Cases 1 with m ≥ 2, and 2 with u ≥ 3):
if `a ≥ b + 3` then `L a - L b ≥ 2 · 2^b`, i.e. `(J_{a-1} - J_{b-1}) 2^{-b} ≥ 2`. -/
theorem gap_ge_two (a b : Nat) (h : b + 3 ≤ a) : L a - L b ≥ 2 * 2 ^ b := by
  have h2 := fact_ii a b
  have hpow : (8:Int) * 2 ^ b ≤ 2 ^ a := by
    have : (2:Int) ^ a = 2 ^ (b + 3) * 2 ^ (a - (b + 3)) := by
      rw [← Int.pow_add]; congr 1; omega
    have h1 : (1:Int) ≤ 2 ^ (a - (b + 3)) := one_le_two_pow _
    have h8 : (2:Int) ^ (b + 3) = 8 * 2 ^ b := by
      rw [Int.pow_succ, Int.pow_succ, Int.pow_succ]; omega
    rw [this, h8]
    have hb0 : (0:Int) ≤ 8 * 2 ^ b := by have := one_le_two_pow b; omega
    calc (8:Int) * 2 ^ b = 8 * 2 ^ b * 1 := by omega
      _ ≤ 8 * 2 ^ b * 2 ^ (a - (b + 3)) := Int.mul_le_mul_of_nonneg_left h1 hb0
  have hb1 : (1:Int) ≤ 2 ^ b := one_le_two_pow b
  omega

/-- Case 1 with m = 1 (equality): `(J_{i+1} - J_{i-1}) 2^{-i} = 1`. Same as fact (i). -/
theorem gap_one (i : Nat) : L (i + 2) - L i = 2 ^ i := fact_i i

/-- Case 2 with u = 2: `J_K - J_{K-2} = 2^(K-1)`. Same as fact (i) with `b = K-1`. -/
theorem gap_u2 (K : Nat) (h : 1 ≤ K) : L (K + 1) - L (K - 1) = 2 ^ (K - 1) := by
  have := fact_i (K - 1)
  have e : K - 1 + 2 = K + 1 := by omega
  rw [e] at this; exact this

/-! ## The closed form of F and the induction identities, cleared of denominators.

With `x = 1/X` and `M = 2^K`, write `N(M,X,e) = X (26M - e) - (20M - e)`, so that
`1/F(n,K) = N / (3 (X - 1))` with `e = 8` (K even) or `16` (K odd).
`1/B(n,K) = 2M (4X - 3)/(X - 1)`. -/

def N (M X e : Int) : Int := X * (26 * M - e) - (20 * M - e)

/-- `3 (X-1) (1/B + 8 J_{K-3}) = N`, where `3 J_{K-3} = M/4 - r`, `e = 8 r` (r = 1 for K even,
2 for K odd), written with `M = 4m`. -/
theorem F_closed_form (m X r : Int) :
    6 * (4 * m) * (4 * X - 3) + 8 * ((m - r) * (X - 1)) = N (4 * m) X (8 * r) := by
  simp only [N]; grind

/-- Lemma (a), K odd: `2 / F(n-1,K-1) = 1/F(n,K)`; `(n-1,K-1)` has `M/2 = M'`, e = 8, same X. -/
theorem odd_step (M' X : Int) : 2 * N M' X 8 = N (2 * M') X 16 := by
  simp only [N]; grind

/-- Lemma (b), K even ≥ 4: `4 / F(n-2,K-2) + 8 = 1/F(n,K)`; `(n-2,K-2)` has `M/4 = M''`, e = 8,
same X. In cleared form: `4 N(M'') + 24 (X - 1) = N(4M'')`. -/
theorem even_step (M'' X : Int) : 4 * N M'' X 8 + 24 * (X - 1) = N (4 * M'') X 8 := by
  simp only [N]; grind

/-- Lemma (c), the quadratic: `X² Q(1/X)` written with `X = 2 + p` has nonnegative coefficients. -/
theorem quad_shift (M p : Int) :
    (26 * M - 56) * (2 + p) ^ 2 - (60 * M - 168) * (2 + p) + (40 * M - 112)
      = 24 * M + (44 * M - 56) * p + (26 * M - 56) * p ^ 2 := by
  grind

theorem quad_pos (M X : Int) (hM : 16 ≤ M) (hX : 2 ≤ X) :
    0 < (26 * M - 56) * X ^ 2 - (60 * M - 168) * X + (40 * M - 112) := by
  have h := quad_shift M (X - 2)
  have e : 2 + (X - 2) = X := by omega
  rw [e] at h
  rw [h]
  have hp : 0 ≤ X - 2 := by omega
  have h1 : 0 ≤ (44 * M - 56) * (X - 2) := Int.mul_nonneg (by omega) hp
  have h2 : 0 ≤ (26 * M - 56) * (X - 2) ^ 2 :=
    Int.mul_nonneg (by omega) (sq_nonneg' _)
  omega

/-- Lemma (c), the cross-multiplied inequality `F(n-2,K-1) ≤ 4 F(n,K)`.
F(n,K) = 3(X-1)/N(M,X,8) and F(n-2,K-1) = 3(X-2)/D2 with D2 = X(13M-16) - (20M-32)
(the pair (n-2,K-1) has M/2, e = 16 and X/2; numerator and denominator multiplied by X).
The difference of cross products equals 3·X²Q(1/X). -/
theorem even_xi_identity (M X : Int) :
    4 * 3 * (X - 1) * (X * (13 * M - 16) - (20 * M - 32)) - 3 * (X - 2) * N M X 8
      = 3 * ((26 * M - 56) * X ^ 2 - (60 * M - 168) * X + (40 * M - 112)) := by
  simp only [N]; grind

theorem even_xi_le (M X : Int) (hM : 16 ≤ M) (hX : 2 ≤ X) :
    3 * (X - 2) * N M X 8 ≤ 4 * 3 * (X - 1) * (X * (13 * M - 16) - (20 * M - 32)) := by
  have := even_xi_identity M X
  have := quad_pos M X hM hX
  omega

/-- Both denominators are positive for M ≥ 16, X ≥ 2. -/
theorem denominators_pos (M X : Int) (hM : 16 ≤ M) (hX : 2 ≤ X) :
    0 < N M X 8 ∧ 0 < X * (13 * M - 16) - (20 * M - 32) := by
  simp only [N]
  constructor
  · have : 2 * (26 * M - 8) ≤ X * (26 * M - 8) := Int.mul_le_mul_of_nonneg_right hX (by omega)
    omega
  · have : 2 * (13 * M - 16) ≤ X * (13 * M - 16) := Int.mul_le_mul_of_nonneg_right hX (by omega)
    omega

/-- Lemma (d), K = 2 base: `2X² - 3X + 2 > 0` (cleared form of `2 - 3x + 2x² > 0`). -/
theorem base_K2 (X : Int) : 0 < 2 * X ^ 2 - 3 * X + 2 := by
  have h : 8 * (2 * X ^ 2 - 3 * X + 2) = (4 * X - 3) ^ 2 + 7 := by grind
  have : 0 ≤ (4 * X - 3) ^ 2 := sq_nonneg' _
  omega

/-- Lemma (d), K = 2 base, the cross-multiplied comparison
`(1-2x)(4-3x) ≤ (1-x)(6-8x)` in X-form: `(X-2)(4X-3) ≤ (X-1)(6X-8)`. -/
theorem base_K2_cmp (X : Int) : (X - 2) * (4 * X - 3) ≤ (X - 1) * (6 * X - 8) := by
  have h : (X - 1) * (6 * X - 8) - (X - 2) * (4 * X - 3) = 2 * X ^ 2 - 3 * X + 2 := by grind
  have := base_K2 X
  omega

/-- Fact (iii) in cleared form: `24 (X-1) J_{K-1} + 3M (6X - 4) = N(M,X,8r')` where
`3 J_{K-1} = M - r'` (r' = 1 for K even, 2 for K odd). This is `1/s = J_{K-1} + 2^{K-3}/U(n-K)`
multiplied by `24 (X - 1)`, using `1/U(n-K) = (6X - 4)/(X - 1)`. -/
theorem fact_iii (M X r : Int) :
    8 * (X - 1) * (M - r) + 3 * M * (6 * X - 4) = N M X (8 * r) := by
  simp only [N]; grind

/-- Case 1 / Case 2 numerics: `U(2) = 3/20` and `2 · U(2) > 1/8`, in integers: `2·3·8 > 20`. -/
theorem two_U2_gt : 2 * 3 * 8 > (20 : Int) := by decide

/-- The 12/13 bound in cleared form: `8 J_{K-3} B < 1/12`, i.e. with `3 J_{K-3} ≤ M/4 - 1`
and `B = (X-1)/(2M(4X-3))`: `8 (M/4 - 1)(X - 1) · 12 < 3 · 2M (4X - 3)` for M = 4m ≥ 16, X ≥ 2. -/
theorem ratio_bound (m X : Int) (hm : 4 ≤ m) (hX : 2 ≤ X) :
    8 * (m - 1) * (X - 1) * 12 < 3 * 2 * (4 * m) * (4 * X - 3) := by
  have h : 3 * 2 * (4 * m) * (4 * X - 3) - 8 * (m - 1) * (X - 1) * 12
      = 96 * X - 96 + 24 * m := by grind
  omega
