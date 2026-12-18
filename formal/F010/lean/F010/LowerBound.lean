import Mathlib

/-!
# F010, tier T1: the lower-bound case split (Theorem 5.2 of `adaptive_reading.tex`)

Boundary of this file. The run formula (Lemma 3.3: the regret of a read set `S` on input `a` is the
maximum over the unread runs of `2^{-i} (hi - lo) U(m)`) is **not** formalised here (tier T2).
What is proved: for every `2 ≤ K < n` and every read set `S ⊆ {1,…,n}` with `|S| = K`, the
explicit input `w*` has an unread run (in the exact sense of Lemma 3.3) whose run cost is at least
`F(n,K)`; and `w*` is a valid input (sorted, in `[0,1]`). With Lemma 3.3 and Lemma 3.4 this is
`A(n,K) ≥ F(n,K)`.

Indexing: `L k = J_{k-1}` (OEIS A000975 shifted by one), so `L 0 = J_{-1} = 0`.
`w k` for `0 ≤ k ≤ n+1` is the input with the conventions `w 0 = 0`, `w (n+1) = 1`.
-/

namespace F010

/-- `L k = J_{k-1}`: `L 0 = 0`, `L 1 = 0`, `L (k+2) = L k + 2^k`. -/
def L : ℕ → ℕ
  | 0 => 0
  | 1 => 0
  | k + 2 => L k + 2 ^ k

lemma L_two (k : ℕ) : L (k + 2) = L k + 2 ^ k := rfl

lemma L_mono_succ : ∀ k, L k ≤ L (k + 1)
  | 0 => by simp [L]
  | 1 => by simp [L]
  | k + 2 => by
      have ih := L_mono_succ k
      have hp : 2 ^ k ≤ 2 ^ (k + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      rw [show k + 2 + 1 = (k + 1) + 2 from rfl, L_two, L_two]
      omega

lemma L_mono : Monotone L := monotone_nat_of_le_succ L_mono_succ

/-- The gap fact used in every case: two steps along the chain gain at least `2^i`. -/
lemma L_gap {i b : ℕ} (h : i + 2 ≤ b) : L i + 2 ^ i ≤ L b := by
  rw [← L_two]; exact L_mono h

lemma L_succ_le (k : ℕ) : L (k + 2) ≤ L (k + 1) + 2 ^ k := by
  rw [L_two]; have := L_mono_succ k; omega

/-- No-information value `U(m) = (2^m - 1) / (2 (3·2^m - 2))` (Lemma 3.2). -/
def U (m : ℕ) : ℚ := (2 ^ m - 1) / (2 * (3 * 2 ^ m - 2))

lemma U_ge {m : ℕ} (hm : 1 ≤ m) : 1 / 8 ≤ U m := by
  have ht : (2 : ℚ) ≤ 2 ^ m := by
    calc (2 : ℚ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ m := pow_le_pow_right₀ (by norm_num) hm
  unfold U
  rw [le_div_iff₀ (by nlinarith)]
  nlinarith

lemma U_pos {m : ℕ} (hm : 1 ≤ m) : 0 < U m := lt_of_lt_of_le (by norm_num) (U_ge hm)

lemma U_le (m : ℕ) : U m ≤ 1 / 4 := by
  have ht : (1 : ℚ) ≤ 2 ^ m := one_le_pow₀ (by norm_num)
  unfold U
  rw [div_le_iff₀ (by nlinarith)]
  nlinarith

/-- `B(n,K) = (1-x) / (2^(K+1) (4-3x))`, `x = 2^{-(n-K)}` (Definition 2.4). -/
def B (n K : ℕ) : ℚ := (1 - 1 / 2 ^ (n - K)) / (2 ^ (K + 1) * (4 - 3 * (1 / 2 ^ (n - K))))

/-- `1/F = 1/B + 8 J_{K-3}` with `J_{K-3} = L (K-2)` (Definition 2.4, Theorem 2.5). -/
def F (n K : ℕ) : ℚ := 1 / (1 / B n K + 8 * L (K - 2))

lemma B_pos {n K : ℕ} (hKn : K < n) : 0 < B n K := by
  have hy : (2 : ℚ) ≤ 2 ^ (n - K) := by
    calc (2 : ℚ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (n - K) := pow_le_pow_right₀ (by norm_num) (by omega)
  have hx : 1 / (2 : ℚ) ^ (n - K) ≤ 1 / 2 := one_div_le_one_div_of_le (by norm_num) hy
  have hx0 : 0 < 1 / (2 : ℚ) ^ (n - K) := by positivity
  unfold B
  apply div_pos
  · linarith
  · apply mul_pos (by positivity); linarith

lemma F_pos {n K : ℕ} (hKn : K < n) : 0 < F n K := by
  unfold F
  have := B_pos hKn
  positivity

/-- Fact (iii): `1/s = J_{K-1} + 2^{K-3}/U(n-K)` with `s = 8F`, written `1/(8F) = L K + 2^K/(8 U(n-K))`. -/
lemma fact_iii {n K : ℕ} (hK : 2 ≤ K) (hKn : K < n) :
    1 / (8 * F n K) = L K + 2 ^ K / (8 * U (n - K)) := by
  obtain ⟨k, rfl⟩ : ∃ k, K = k + 2 := ⟨K - 2, by omega⟩
  obtain ⟨d, hd⟩ : ∃ d, n - (k + 2) = d + 1 := ⟨n - (k + 2) - 1, by omega⟩
  rw [hd, L_two]
  simp only [F, B, U, hd, show k + 2 - 2 = k by omega]
  have hy : (2 : ℚ) ≤ 2 ^ (d + 1) := by
    calc (2 : ℚ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (d + 1) := pow_le_pow_right₀ (by norm_num) (by omega)
  set y : ℚ := 2 ^ (d + 1) with hy_def
  set P : ℚ := 2 ^ k with hP_def
  have hP : 0 < P := by positivity
  have e1 : (2 : ℚ) ^ (k + 2 + 1) = 8 * P := by rw [hP_def]; ring
  have e2 : (2 : ℚ) ^ (k + 2) = 4 * P := by rw [hP_def]; ring
  rw [e1, e2]
  push_cast
  have hy1 : y - 1 ≠ 0 := by linarith
  have hy2 : 4 * y - 3 ≠ 0 := by linarith
  have hy3 : 3 * y - 2 ≠ 0 := by linarith
  have hy0 : y ≠ 0 := by linarith
  have hBinv : 1 / ((1 - 1 / y) / (8 * P * (4 - 3 * (1 / y)))) = 8 * P * (4 * y - 3) / (y - 1) := by
    field_simp
  rw [hBinv]
  field_simp
  ring

/-- The worst-case input `w*`, with `w 0 = 0` and `w (n+1) = 1`. -/
def w (n K : ℕ) (s : ℚ) (k : ℕ) : ℚ := if n + 1 ≤ k then 1 else s * L (min k (K + 1))

lemma w_chain {n K : ℕ} {s : ℚ} {k : ℕ} (hk : k ≤ K + 1) (hkn : k ≤ n) :
    w n K s k = s * L k := by
  unfold w; rw [if_neg (by omega), min_eq_left hk]

lemma w_tail {n K : ℕ} {s : ℚ} {k : ℕ} (hk : K + 1 ≤ k) (hkn : k ≤ n) :
    w n K s k = s * L (K + 1) := by
  unfold w; rw [if_neg (by omega), min_eq_right hk]

lemma w_top {n K : ℕ} {s : ℚ} : w n K s (n + 1) = 1 := by
  unfold w; rw [if_pos le_rfl]

/-- An unread run `{i+1,…,i+m}` of the read set `S`, exactly as in Lemma 3.3. -/
def IsRun (n : ℕ) (S : Finset ℕ) (i m : ℕ) : Prop :=
  1 ≤ m ∧ i + m ≤ n ∧ (i = 0 ∨ i ∈ S) ∧ (∀ j, i < j → j ≤ i + m → j ∉ S) ∧
    (i + m + 1 = n + 1 ∨ i + m + 1 ∈ S)

/-- The run cost `2^{-i} (hi - lo) U(m)` of Lemma 3.3 on the input `w`. -/
def runCost (n K : ℕ) (s : ℚ) (i m : ℕ) : ℚ :=
  (w n K s (i + m + 1) - w n K s i) / 2 ^ i * U m

lemma cost_ge {s : ℚ} (hs : 0 ≤ s) {i m : ℕ} (hm : 1 ≤ m) {d : ℚ} (hd : s * 2 ^ i ≤ d) :
    s / 8 ≤ d / 2 ^ i * U m := by
  have h2 : (0 : ℚ) < 2 ^ i := by positivity
  have h1 : s ≤ d / 2 ^ i := by rw [le_div_iff₀ h2]; linarith
  have hU := U_ge hm
  calc s / 8 = s * (1 / 8) := by ring
    _ ≤ d / 2 ^ i * U m := mul_le_mul h1 hU (by norm_num) (le_trans hs h1)

lemma chain_gap {s : ℚ} (hs : 0 ≤ s) {i b : ℕ} (h : i + 2 ≤ b) :
    s * 2 ^ i ≤ s * L b - s * L i := by
  have h0 : (L i : ℚ) + 2 ^ i ≤ L b := by exact_mod_cast L_gap h
  nlinarith

/-- **Theorem 5.2, combinatorial core.** Every read set of size `K` leaves an unread run whose
cost on `w*` (scale `s = 8F`) is at least `F`. -/
theorem exists_costly_run {n K : ℕ} (hK : 2 ≤ K) (hKn : K < n) (S : Finset ℕ)
    (hS : S ⊆ Finset.Icc 1 n) (hcard : S.card = K) :
    ∃ i m, IsRun n S i m ∧ F n K ≤ runCost n K (8 * F n K) i m := by
  classical
  have hs : 0 < 8 * F n K := by have := F_pos hKn; positivity
  have hF : F n K = 8 * F n K / 8 := by ring
  set s := 8 * F n K with hs_def
  by_cases hA : ∃ e, 1 ≤ e ∧ e ≤ K ∧ e ∉ S ∧ e + 1 ∈ S
  · -- Case 1: an unread chain run whose right neighbour is a read chain coordinate.
    obtain ⟨e, he1, heK, heS, he1S⟩ := hA
    set T := S.filter (· < e) with hT_def
    set i := T.sup id with hi_def
    have hi_props : i < e ∧ (i = 0 ∨ i ∈ S) := by
      rcases T.eq_empty_or_nonempty with hT | hT
      · have : i = 0 := by rw [hi_def, hT]; rfl
        exact ⟨by omega, Or.inl this⟩
      · obtain ⟨x, hx, hxe⟩ := Finset.exists_mem_eq_sup T hT id
        have hx' := Finset.mem_filter.1 hx
        refine ⟨?_, Or.inr ?_⟩
        · rw [hi_def, hxe]; exact hx'.2
        · rw [hi_def, hxe]; exact hx'.1
    obtain ⟨hie, hi0⟩ := hi_props
    have hgap : ∀ j, i < j → j ≤ e → j ∉ S := by
      intro j hij hje hjS
      rcases Nat.lt_or_ge j e with h | h
      · have hjT : j ∈ T := Finset.mem_filter.2 ⟨hjS, h⟩
        have : id j ≤ T.sup id := Finset.le_sup hjT
        simp only [id] at this
        omega
      · exact heS (show e = j by omega ▸ hjS)
    refine ⟨i, e - i, ⟨by omega, by omega, hi0, fun j h1 h2 => hgap j h1 (by omega), ?_⟩, ?_⟩
    · right; rw [show i + (e - i) + 1 = e + 1 by omega]; exact he1S
    · unfold runCost
      rw [show i + (e - i) + 1 = e + 1 by omega, w_chain (by omega) (by omega),
        w_chain (by omega) (by omega), hF]
      exact cost_ge hs.le (by omega) (chain_gap hs.le (by omega))
  · -- Case 2: the unread chain coordinates form the block p, …, K+1.
    push Not at hA
    have hex : ∃ p, 1 ≤ p ∧ p ≤ K + 1 ∧ p ∉ S := by
      by_contra hno
      push Not at hno
      have hsub : Finset.Icc 1 (K + 1) ⊆ S := fun p hp => by
        rw [Finset.mem_Icc] at hp; exact hno p hp.1 hp.2
      have := Finset.card_le_card hsub
      simp at this
      omega
    set p := Nat.find hex with hp_def
    have hp : 1 ≤ p ∧ p ≤ K + 1 ∧ p ∉ S := Nat.find_spec hex
    have hbelow : ∀ q, 1 ≤ q → q < p → q ∈ S := by
      intro q h1 h2
      by_contra hq
      exact Nat.find_min hex h2 ⟨h1, by omega, hq⟩
    have habove : ∀ e, p ≤ e → e ≤ K + 1 → e ∉ S := by
      intro e h1
      induction e, h1 using Nat.le_induction with
      | base => intro _; exact hp.2.2
      | succ e hpe ih => intro h2; exact hA e (by omega) (by omega) (ih (by omega))
    rcases Nat.lt_or_ge p (K + 1) with hpK | hpK
    · -- u ≥ 2: there is a read in the tail; the run p, …, q-1 ends at the first tail read q.
      have htail : ∃ q ∈ S, K + 2 ≤ q := by
        by_contra hno
        push Not at hno
        have hsub : S ⊆ Finset.Icc 1 (p - 1) := fun q hq => by
          have hq' := Finset.mem_Icc.1 (hS hq)
          have h3 := hno q hq
          rw [Finset.mem_Icc]
          refine ⟨hq'.1, ?_⟩
          by_contra h
          exact habove q (by omega) (by omega) hq
        have := Finset.card_le_card hsub
        simp at this
        omega
      set T := S.filter (fun r => K + 2 ≤ r) with hT_def
      have hT : T.Nonempty := by
        obtain ⟨q, hq, hq2⟩ := htail
        exact ⟨q, Finset.mem_filter.2 ⟨hq, hq2⟩⟩
      set q := T.min' hT with hq_def
      have hqT := Finset.mem_filter.1 (Finset.min'_mem T hT)
      rw [← hq_def] at hqT
      have hqmin : ∀ r ∈ S, K + 2 ≤ r → q ≤ r := fun r hr h =>
        Finset.min'_le T r (Finset.mem_filter.2 ⟨hr, h⟩)
      have hqn : q ≤ n := (Finset.mem_Icc.1 (hS hqT.1)).2
      refine ⟨p - 1, q - p, ⟨by omega, by omega, ?_, ?_, ?_⟩, ?_⟩
      · rcases Nat.eq_or_lt_of_le hp.1 with h | h
        · left; omega
        · right; exact hbelow (p - 1) (by omega) (by omega)
      · intro j h1 h2 hjS
        by_cases hj : j ≤ K + 1
        · exact habove j (by omega) hj hjS
        · have := hqmin j hjS (by omega); omega
      · right; rw [show p - 1 + (q - p) + 1 = q by omega]; exact hqT.1
      · unfold runCost
        rw [show p - 1 + (q - p) + 1 = q by omega, w_tail (by omega) hqn,
          w_chain (by omega) (by omega), hF]
        exact cost_ge hs.le (by omega) (chain_gap hs.le (by omega))
    · -- u = 1: no tail reads; the run K+1, …, n costs exactly F, by fact (iii).
      have hpeq : p = K + 1 := by omega
      have hSeq : S = Finset.Icc 1 K := by
        have hsub : Finset.Icc 1 K ⊆ S := fun q hq => by
          rw [Finset.mem_Icc] at hq; exact hbelow q hq.1 (by omega)
        exact (Finset.eq_of_subset_of_card_le hsub (by simp; omega)).symm
      refine ⟨K, n - K, ⟨by omega, by omega, Or.inr (by rw [hSeq]; simp; omega), ?_,
        Or.inl (by omega)⟩, ?_⟩
      · intro j h1 h2; rw [hSeq]; simp; omega
      · unfold runCost
        rw [show K + (n - K) + 1 = n + 1 by omega, w_top, w_chain (by omega) (by omega)]
        have h3 : 1 / s = L K + 2 ^ K / (8 * U (n - K)) := fact_iii hK hKn
        have hU := U_pos (m := n - K) (by omega)
        have h1 : 1 = (L K + 2 ^ K / (8 * U (n - K))) * s := (div_eq_iff hs.ne').1 h3
        have h4 : 1 - s * L K = s * 2 ^ K / (8 * U (n - K)) := by linear_combination h1
        rw [h4, hF]
        apply le_of_eq
        field_simp

/-- Fact (iv): `w*` is a valid input: `w 0 = 0`, `w (n+1) = 1`, and `w` is monotone. -/
theorem w_valid {n K : ℕ} (hK : 2 ≤ K) (hKn : K < n) :
    w n K (8 * F n K) 0 = 0 ∧ w n K (8 * F n K) (n + 1) = 1 ∧ Monotone (w n K (8 * F n K)) := by
  have hs : 0 < 8 * F n K := by have := F_pos hKn; positivity
  set s := 8 * F n K with hs_def
  refine ⟨by rw [w_chain (by omega) (by omega)]; simp [L], w_top, ?_⟩
  -- s · L (K+1) ≤ 1
  have htop : s * L (K + 1) ≤ 1 := by
    have h3 : 1 / s = L K + 2 ^ K / (8 * U (n - K)) := fact_iii hK hKn
    have hU := U_pos (m := n - K) (by omega)
    have hU4 := U_le (n - K)
    have h1 : 1 = (L K + 2 ^ K / (8 * U (n - K))) * s := (div_eq_iff hs.ne').1 h3
    obtain ⟨k, rfl⟩ : ∃ k, K = k + 2 := ⟨K - 2, by omega⟩
    have hL : (L (k + 2 + 1) : ℚ) ≤ L (k + 2) + 2 ^ (k + 1) := by
      exact_mod_cast L_succ_le (k + 1)
    have hC : (2 : ℚ) ^ (k + 1) ≤ 2 ^ (k + 2) / (8 * U (n - (k + 2))) := by
      rw [le_div_iff₀ (by positivity)]
      have : (2 : ℚ) ^ (k + 2) = 2 * 2 ^ (k + 1) := by ring
      rw [this]
      have hp : (0 : ℚ) < 2 ^ (k + 1) := by positivity
      nlinarith
    nlinarith
  intro a b hab
  unfold w
  by_cases hb : n + 1 ≤ b
  · rw [if_pos hb]
    by_cases ha : n + 1 ≤ a
    · rw [if_pos ha]
    · rw [if_neg ha]
      have : (L (min a (K + 1)) : ℚ) ≤ L (K + 1) := by exact_mod_cast L_mono (min_le_right _ _)
      nlinarith
  · rw [if_neg hb, if_neg (by omega)]
    have : (L (min a (K + 1)) : ℚ) ≤ L (min b (K + 1)) := by
      exact_mod_cast L_mono (min_le_min_right _ hab)
    nlinarith

/-! ## Controls -/

/-- Positive control: `F(3,2) = 1/40` and `F(5,4) = 1/168`, `F(6,4) = 3/440` (the values the
independent evaluator reproduced from Definition 2.2). -/
example : F 3 2 = 1 / 40 := by norm_num [F, B, L]
example : F 5 4 = 1 / 168 := by norm_num [F, B, L]
example : F 6 4 = 3 / 440 := by norm_num [F, B, L]

/-- Negative control 1: scaling `w*` up by 101/100 breaks the bound. At `(n,K) = (3,2)` the read
set `{1,2}` leaves the single run `{3}` (i = 2, m = 1), whose cost then falls below `F`. -/
example : runCost 3 2 (101 / 100 * (8 * F 3 2)) 2 1 < F 3 2 := by
  norm_num [runCost, w, F, B, U, L]

/-- Negative control 2: scaling `w*` down by 99/100 breaks the bound. At `(3,2)` the read set
`{1,3}` leaves the single run `{2}` (i = 1, m = 1), whose cost then falls below `F`. -/
example : runCost 3 2 (99 / 100 * (8 * F 3 2)) 1 1 < F 3 2 := by
  norm_num [runCost, w, F, B, U, L]

/-- And at the true scale both runs cost exactly `F`: the bound is tight. -/
example : runCost 3 2 (8 * F 3 2) 2 1 = F 3 2 ∧ runCost 3 2 (8 * F 3 2) 1 1 = F 3 2 := by
  norm_num [runCost, w, F, B, U, L]

end F010
