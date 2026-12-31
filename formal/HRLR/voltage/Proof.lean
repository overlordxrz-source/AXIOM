import Spec
namespace AxiomVoltage
open Lean.Grind
set_option linter.unusedSectionVars false
set_option linter.unusedVariables false
set_option linter.unusedSimpArgs false
section
variable {K : Type} [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
variable {n : Nat}

/-! ## Sums -/

theorem sum_zero : ∀ {n : Nat}, (sum fun _ : Fin n => (0 : K)) = 0
  | 0 => rfl
  | n + 1 => by have := @sum_zero n; simp only [sum, this]; grind

theorem sum_add : ∀ {n : Nat} (f g : Fin n → K), (sum fun i => f i + g i) = sum f + sum g
  | 0, _, _ => by simp only [sum]; grind
  | n + 1, f, g => by have := sum_add (fun i : Fin n => f i.succ) fun i => g i.succ; simp only [sum, this]; grind

theorem sum_mul (c : K) : ∀ {n : Nat} (f : Fin n → K), (sum fun i => c * f i) = c * sum f
  | 0, _ => by simp only [sum]; grind
  | n + 1, f => by have := sum_mul c (fun i : Fin n => f i.succ); simp only [sum, this]; grind

theorem sum_congr {f g : Fin n → K} (h : ∀ i, f i = g i) : sum f = sum g := by rw [funext h]

theorem sum_sub (f g : Fin n → K) : (sum fun i => f i - g i) = sum f - sum g := by
  have h1 : (sum fun i => f i - g i) = sum fun i => f i + (-1) * g i := sum_congr fun i => by grind
  rw [h1, sum_add, sum_mul]; grind

theorem sum_le : ∀ {n : Nat} {f g : Fin n → K}, (∀ i, f i ≤ g i) → sum f ≤ sum g
  | 0, _, _, _ => by simp only [sum]; grind
  | n + 1, f, g, h => by
      have h1 := sum_le (f := fun i : Fin n => f i.succ) (g := fun i => g i.succ) fun i => h i.succ
      have h2 := h 0; simp only [sum]; grind

theorem sum_nonneg {f : Fin n → K} (h : ∀ i, 0 ≤ f i) : 0 ≤ sum f := by
  have := sum_le (f := fun _ => 0) h; rwa [sum_zero] at this

/-- one term of a sum of nonnegative numbers is at most the sum -/
theorem le_sum : ∀ {n : Nat} {f : Fin n → K}, (∀ i, 0 ≤ f i) → ∀ i, f i ≤ sum f
  | n + 1, f, h, i => by
      have h0 := h 0; have h1 := sum_nonneg (f := fun i : Fin n => f i.succ) fun i => h i.succ
      refine Fin.cases ?_ (fun j => ?_) i
      · simp only [sum]; grind
      · have h2 := le_sum (f := fun i : Fin n => f i.succ) (fun i => h i.succ) j; simp only [sum]; grind

theorem sum_only : ∀ {n : Nat} (i : Fin n) (f : Fin n → K), (∀ j, j ≠ i → f j = 0) → sum f = f i
  | n + 1, i, f, h => by
      by_cases hi : i = 0
      · subst hi
        have : (sum fun j : Fin n => f j.succ) = 0 := (sum_congr fun j => h j.succ (Fin.succ_ne_zero j)).trans sum_zero
        simp only [sum, this]; grind
      · obtain ⟨j, rfl⟩ : ∃ j : Fin n, i = j.succ := ⟨i.pred hi, (Fin.succ_pred i hi).symm⟩
        have h1 := sum_only j (fun k : Fin n => f k.succ) fun k hk => h k.succ fun e => hk (Fin.succ_inj.mp e)
        have h2 := h 0 (fun e => Fin.succ_ne_zero j e.symm)
        simp only [sum, h1, h2]; grind

theorem sum_swap : ∀ {m n : Nat} (f : Fin m → Fin n → K), (sum fun i => sum fun j => f i j) = sum fun j => sum fun i => f i j
  | 0, n, f => by simp only [sum]; exact sum_zero.symm
  | m + 1, n, f => by
      have := sum_swap fun (i : Fin m) j => f i.succ j
      simp only [sum]; rw [this, ← sum_add]

def one_at (a : Fin n) : Fin n → K := fun k => if k = a then 1 else 0

theorem sum_one_at (a : Fin n) (f : Fin n → K) : (sum fun k => one_at a k * f k) = f a := by
  rw [sum_only a _ fun j hj => by simp only [one_at, hj, ite_false]; grind]; simp only [one_at, ite_true]; grind

theorem sum_one_at' (a : Fin n) : sum (one_at (K := K) a) = 1 := by
  rw [sum_only a _ fun j hj => by simp only [one_at, hj, ite_false]]; simp only [one_at, ite_true]

/-- weights on the rows can be moved past a vector -/
theorem past {m : Nat} (c : Fin m → K) (F : Fin m → Fin n → K) (v : Fin n → K) :
    (sum fun k => (sum fun j => c j * F j k) * v k) = sum fun j => c j * sum fun k => F j k * v k := by
  have h1 : (sum fun k => (sum fun j => c j * F j k) * v k) = sum fun k => sum fun j => c j * (F j k * v k) :=
    sum_congr fun k => by
      have : (sum fun j => c j * (F j k * v k)) = sum fun j => v k * (c j * F j k) := sum_congr fun j => by grind
      rw [this, sum_mul]; grind
  rw [h1, ← sum_swap]; exact sum_congr fun j => sum_mul _ _

/-! ## Either a row is a combination of the others, or a vector tells it apart -/

theorem apart : ∀ {m : Nat} (F : Fin m → Fin n → K) (g : Fin n → K),
    (∃ c : Fin m → K, ∀ k, g k = sum fun j => c j * F j k) ∨
    ∃ v : Fin n → K, (∀ j, (sum fun k => F j k * v k) = 0) ∧ (sum fun k => g k * v k) ≠ 0
  | 0, F, g => by
      rcases Classical.em (∃ k, g k ≠ 0) with ⟨k, hk⟩ | h
      · refine .inr ⟨one_at k, fun j => j.elim0, ?_⟩
        rw [sum_congr (g := fun i => one_at k i * g i) fun i => by grind, sum_one_at]; exact hk
      · exact .inl ⟨fun _ => 0, fun k => Classical.byContradiction fun e => h ⟨k, e⟩⟩
  | m + 1, F, g => by
      let G : Fin m → Fin n → K := fun j => F j.succ
      rcases apart G (F 0) with ⟨c, hc⟩ | ⟨u, hu, hu0⟩
      · rcases apart G g with ⟨d, hd⟩ | ⟨v, hv, hv0⟩
        · refine .inl ⟨Fin.cases 0 d, fun k => ?_⟩
          simp only [sum, Fin.cases_zero, Fin.cases_succ]; rw [hd k]; grind
        · refine .inr ⟨v, fun j => ?_, hv0⟩
          refine Fin.cases ?_ (fun j => hv j) j
          rw [sum_congr fun k => by rw [hc k], past, sum_congr fun j => by rw [hv j]]
          exact (sum_congr fun j => by grind).trans sum_zero
      · let q : K := (sum fun k => g k * u k) / sum fun k => F 0 k * u k
        rcases apart G (fun k => g k - q * F 0 k) with ⟨d, hd⟩ | ⟨v, hv, hv0⟩
        · refine .inl ⟨Fin.cases q d, fun k => ?_⟩
          have := hd k
          simp only [sum, Fin.cases_zero, Fin.cases_succ]; simp only [G] at this; rw [← this]; grind
        · let s : K := (sum fun k => F 0 k * v k) / sum fun k => F 0 k * u k
          have split : ∀ f : Fin n → K, (sum fun k => f k * (v k - s * u k)) = (sum fun k => f k * v k) - s * sum fun k => f k * u k := fun f => by
            rw [← sum_mul, ← sum_sub]; exact sum_congr fun k => by grind
          refine .inr ⟨fun k => v k - s * u k, fun j => ?_, ?_⟩
          · rw [split]
            refine Fin.cases ?_ (fun j => ?_) j
            · simp only [s]; grind
            · have h1 := hv j; have h2 := hu j; simp only [G] at h1 h2; rw [h1, h2]; grind
          · rw [split]
            have h1 : (sum fun k => (g k - q * F 0 k) * v k) = (sum fun k => g k * v k) - q * sum fun k => F 0 k * v k := by
              rw [← sum_mul, ← sum_sub]; exact sum_congr fun k => by grind
            rw [h1] at hv0; simp only [q] at hv0; simp only [s]; grind

/-! ## Averages have no peak of their own -/

theorem peak : ∀ {n : Nat} (_ : Fin n) (v : Fin n → K), ∃ m, ∀ j, v j ≤ v m
  | 1, _, v => ⟨0, fun j => by rw [Fin.fin_one_eq_zero j]; grind⟩
  | n + 2, _, v => by
      obtain ⟨m, hm⟩ := peak (n := n + 1) 0 fun i => v i.succ
      by_cases h : v 0 ≤ v m.succ
      · exact ⟨m.succ, fun j => Fin.cases h hm j⟩
      · exact ⟨0, fun j => Fin.cases (by grind) (fun j => by have := hm j; grind) j⟩

variable {P Q : Fin n → Fin n → K}

/-- a vector that is an average everywhere outside S is nowhere larger than at some place of S -/
theorem peak_on (C : Chain P) (S : Fin n → Prop) (t : Fin n) (ht : S t) (v : Fin n → K)
    (hv : ∀ j, ¬ S j → v j = sum fun k => P j k * v k) : ∃ s, S s ∧ ∀ j, v j ≤ v s := by
  obtain ⟨m, hm⟩ := peak t v
  have key : ∀ {a b}, Joined (fun a b => 0 < P a b) a b → S b → v a = v m → ∃ s, S s ∧ v s = v m := by
    intro a b w
    induction w with
    | refl a => exact fun h e => ⟨a, h, e⟩
    | @step a b c hab _ ih =>
      intro hc e
      by_cases ha : S a
      · exact ⟨a, ha, e⟩
      · refine ih hc ?_
        have h1 : (sum fun k => P a k * (v m - v k)) = 0 := by
          rw [sum_congr (g := fun k => v m * P a k - P a k * v k) fun k => by grind, sum_sub, sum_mul, C.row, ← hv a ha, e]; grind
        have h2 := le_sum (f := fun k => P a k * (v m - v k)) (fun k => OrderedRing.mul_nonneg (C.nonneg a k) (by have := hm k; grind)) b
        rw [h1] at h2
        have h3 := hm b
        rcases Classical.em (v b = v m) with h | h
        · exact h
        · have h4 : 0 < P a b * (v m - v b) := OrderedRing.mul_pos hab (by grind)
          grind
  obtain ⟨s, hs, e⟩ := key (C.reach m t) ht rfl
  exact ⟨s, hs, fun j => e ▸ hm j⟩

theorem mean_neg {v : Fin n → K} {j : Fin n} (h : v j = sum fun k => P j k * v k) : -v j = sum fun k => P j k * -v k := by
  rw [sum_congr (g := fun k => (-1) * (P j k * v k)) fun k => by grind, sum_mul, ← h]; grind

/-- an average everywhere but at one place is constant -/
theorem flat (C : Chain P) (t : Fin n) (v : Fin n → K) (hv : ∀ j, j ≠ t → v j = sum fun k => P j k * v k) : ∀ j, v j = v t := by
  obtain ⟨s, hs, h1⟩ := peak_on C (· = t) t rfl v hv
  obtain ⟨s', hs', h2⟩ := peak_on C (· = t) t rfl (fun k => -v k) fun j hj => mean_neg (hv j hj)
  subst hs; subst hs'
  intro j; have := h1 j; have := h2 j; grind

theorem reply_unique (C : Chain P) {a b : Fin n} {h h' : Fin n → K} (H : Answer P a b h) (H' : Answer P a b h') : h' = h := by
  have go : ∀ {h h'}, Answer P a b h → Answer P a b h' → ∀ j, h j - h' j ≤ 0 := by
    intro h h' H H'
    obtain ⟨s, hs, h1⟩ := peak_on C (fun j => j = a ∨ j = b) a (.inl rfl) (fun k => h k - h' k) fun j hj => by
      rw [sum_congr (g := fun k => P j k * h k - P j k * h' k) fun k => by grind, sum_sub,
        ← H.mean j (fun e => hj (.inl e)) fun e => hj (.inr e), ← H'.mean j (fun e => hj (.inl e)) fun e => hj (.inr e)]
    intro j; have h2 := h1 j
    rcases hs with rfl | rfl
    · have := H.one; have := H'.one; grind
    · have := H.zero; have := H'.zero; grind
  funext j; have := go H H' j; have := go H' H j; grind

/-! ## Every question has a reply -/

open Classical in
noncomputable def size (x : K) : K := if 0 ≤ x then x else -x

theorem le_size (x : K) : x ≤ size x := by simp only [size]; split <;> grind
theorem neg_le_size (x : K) : -x ≤ size x := by simp only [size]; split <;> grind
theorem size_le {x y : K} (h : x ≤ y) (h' : -x ≤ y) : size x ≤ y := by simp only [size]; split <;> assumption

theorem size_sum {p d : Fin n → K} (hp : ∀ j, 0 ≤ p j) :
    (sum fun j => d j * p j) ≤ (sum fun j => size (d j) * p j) ∧ -(sum fun j => d j * p j) ≤ sum fun j => size (d j) * p j := by
  constructor
  · exact sum_le fun j => by have := OrderedRing.mul_nonneg (a := size (d j) - d j) (by have := le_size (d j); grind) (hp j); grind
  · have : (sum fun j => (-1) * (d j * p j)) ≤ sum fun j => size (d j) * p j :=
      sum_le fun j => by have := OrderedRing.mul_nonneg (a := size (d j) + d j) (by have := neg_le_size (d j); grind) (hp j); grind
    rw [sum_mul] at this; grind

theorem reply_exists (C : Chain P) {a b : Fin n} (ne : a ≠ b) : ∃ h, Answer P a b h := by
  let F : Fin n → Fin n → K := fun j k => if j = a then 0 else if j = b then one_at b k else one_at j k - P j k
  rcases apart F (one_at a) with ⟨c, hc⟩ | ⟨v, hv, hva⟩
  · exfalso
    let d : Fin n → K := fun j => if j = a ∨ j = b then 0 else c j
    have h1 : ∀ k, one_at a k = c b * one_at b k + d k - sum fun j => d j * P j k := by
      intro k
      have e : ∀ j, c j * F j k = one_at b j * (c b * one_at b k) + (one_at k j * d j - d j * P j k) := by
        intro j; simp only [F, d, one_at]
        by_cases ja : j = a <;> by_cases jb : j = b <;> by_cases jk : j = k <;> simp [ja, jb, jk] <;> grind
      rw [hc k, sum_congr e, sum_add, sum_sub, sum_one_at b fun _ => c b * one_at b k, sum_one_at k d]; grind
    have h2 : (sum fun k => sum fun j => d j * P j k) = sum d := by
      rw [← sum_swap]; exact sum_congr fun j => by rw [sum_mul, C.row]; grind
    have h3 : c b = 1 := by
      have := (sum_one_at' (K := K) a).symm.trans (sum_congr h1)
      rw [sum_sub, sum_add, sum_mul, sum_one_at', h2] at this; grind
    have h4 : ∀ k, size (d k) + one_at a k ≤ sum fun j => size (d j) * P j k := by
      intro k
      obtain ⟨up, dn⟩ := size_sum (p := fun j => P j k) (d := d) fun j => C.nonneg j k
      have e := h1 k; rw [h3] at e
      revert up dn e
      generalize (sum fun j => d j * P j k) = x
      generalize (sum fun j => size (d j) * P j k) = y
      intro up dn e
      by_cases ka : k = a
      · have d0 : d k = 0 := by simp only [d, ka, true_or, ite_true]
        have o1 : one_at (K := K) a k = 1 := by simp only [one_at, ka, ite_true]
        have o2 : one_at (K := K) b k = 0 := by simp only [one_at, ka, ne, ite_false]
        rw [d0, o1, o2] at e; rw [d0, o1]
        have := size_le (x := (0 : K)) (y := y - 1) (by grind) (by grind); grind
      · have o1 : one_at (K := K) a k = 0 := by simp only [one_at, ka, ite_false]
        by_cases kb : k = b
        · have d0 : d k = 0 := by simp only [d, kb, or_true, ite_true]
          rw [d0, o1]; have := size_le (x := (0 : K)) (y := y) (by grind) (by grind); grind
        · have o2 : one_at (K := K) b k = 0 := by simp only [one_at, kb, ite_false]
          rw [o1, o2] at e; rw [o1]; have := size_le (x := d k) (y := y) (by grind) (by grind); grind
    have h5 := sum_le h4
    have h6 : (sum fun i => sum fun j => size (d i) * P i j) = sum fun j => size (d j) := sum_congr fun j => by rw [sum_mul, C.row]; grind
    rw [sum_add, sum_one_at', ← sum_swap, h6] at h5
    generalize (sum fun j => size (d j)) = x at h5; grind
  · have ha : v a ≠ 0 := by rwa [sum_one_at a v] at hva
    refine ⟨fun k => v k / v a, by grind, ?_, fun j ja jb => ?_⟩
    · have := hv b
      rw [sum_congr (g := fun k => one_at b k * v k) fun k => by simp only [F, ne.symm, ite_false, ite_true], sum_one_at] at this
      simp only [this]; grind
    · have := hv j
      rw [sum_congr (g := fun k => one_at j k * v k - P j k * v k) fun k => by simp only [F, ja, jb, ite_false]; grind, sum_sub, sum_one_at] at this
      rw [sum_congr (g := fun k => (v a)⁻¹ * (P j k * v k)) fun k => by grind, sum_mul]; grind
/-! ## A good panel determines the walk

Row i of P minus row i of Q is a combination z of the rows of "identity minus P". Each reply to a question away from i ties z at its two ends together,
so on a panel connected without i the weights z vanish away from i, and then at i too. -/

def lap (P : Fin n → Fin n → K) (j k : Fin n) : K := one_at j k - P j k

theorem lap_dot (P : Fin n → Fin n → K) (j : Fin n) (v : Fin n → K) : (sum fun k => lap P j k * v k) = v j - sum fun k => P j k * v k := by
  rw [sum_congr (g := fun k => one_at j k * v k - P j k * v k) fun k => by simp only [lap]; grind, sum_sub, sum_one_at]

theorem sum_const {f v : Fin n → K} {x : K} (h : ∀ k, v k = x) : (sum fun k => f k * v k) = x * sum f := by
  rw [← sum_mul]; exact sum_congr fun k => by rw [h k]; grind

theorem ends_ne (C : Chain P) {a b : Fin n} {h : Fin n → K} (H : Answer P a b h) :
    (sum fun k => lap P a k * h k) ≠ 0 ∧ (sum fun k => lap P b k * h k) ≠ 0 := by
  have h1 := H.one; have h0 := H.zero
  constructor
  · intro e; rw [lap_dot] at e
    have := flat C b h (fun j hj => by by_cases ja : j = a; · subst ja; grind
                                       · exact H.mean j ja hj) a
    grind
  · intro e; rw [lap_dot] at e
    have := flat C a h (fun j hj => by by_cases jb : j = b; · subst jb; grind
                                       · exact H.mean j hj jb) b
    grind

theorem row_same (C : Chain P) (D : Chain Q) {G : Fin n → Fin n → Prop} (S : SameReplies G P Q) (i o : Fin n) (hoi : o ≠ i)
    (J : ∀ b, b ≠ i → Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) o b) : ∀ k, P i k = Q i k := by
  have hd : (sum fun k => P i k - Q i k) = 0 := by rw [sum_sub, C.row, D.row]; grind
  obtain ⟨y, hy⟩ : ∃ y : Fin n → K, ∀ k, P i k - Q i k = sum fun j => y j * lap P j k := by
    rcases apart (lap P) (fun k => P i k - Q i k) with h | ⟨v, hv, hv0⟩
    · exact h
    · have := flat C o v fun j _ => by have := hv j; rw [lap_dot] at this; grind
      rw [sum_const this, hd] at hv0; grind
  obtain ⟨c, hc⟩ : ∃ c : Fin n → K, ∀ k, lap P o k = sum fun j => c j * (if j = o then 0 else lap P j k) := by
    rcases apart (fun j k => if j = o then 0 else lap P j k) (lap P o) with h | ⟨v, hv, hv0⟩
    · exact h
    · have := flat C o v fun j hj => by have := hv j; simp only [hj, ite_false] at this; rw [lap_dot] at this; grind
      rw [lap_dot, sum_const this, C.row] at hv0; grind
  let z : Fin n → K := fun j => if j = o then 0 else y j + y o * c j
  have hz : ∀ k, P i k - Q i k = sum fun j => z j * lap P j k := by
    intro k
    have e : ∀ j, z j * lap P j k = (y j * lap P j k - one_at o j * (y j * lap P j k)) + y o * (c j * (if j = o then 0 else lap P j k)) := by
      intro j; simp only [z, one_at]; by_cases jo : j = o <;> simp only [jo, ite_true, ite_false] <;> grind
    rw [sum_congr e, sum_add, sum_sub, sum_mul, ← hc k, ← hy k, sum_one_at o fun j => y j * lap P j k]; grind
  have edge : ∀ a b, a ≠ b → a ≠ i → b ≠ i → G a b → (z a = 0 ↔ z b = 0) := by
    intro a b ne ai bi g
    obtain ⟨h, H⟩ := reply_exists C ne
    have H' := (S a b ne g h).mp H
    have e0 : (sum fun k => (P i k - Q i k) * h k) = 0 := by
      rw [sum_congr (g := fun k => P i k * h k - Q i k * h k) fun k => by grind, sum_sub, ← H.mean i (Ne.symm ai) (Ne.symm bi), ← H'.mean i (Ne.symm ai) (Ne.symm bi)]; grind
    rw [sum_congr (g := fun k => (sum fun j => z j * lap P j k) * h k) fun k => by rw [hz k], past] at e0
    obtain ⟨na, nb⟩ := ends_ne C H
    have e1 : ∀ j, (z j * sum fun k => lap P j k * h k) = one_at a j * (z j * sum fun k => lap P j k * h k) + one_at b j * (z j * sum fun k => lap P j k * h k) := by
      intro j; simp only [one_at]
      by_cases ja : j = a
      · have jb : j ≠ b := fun e => ne (ja.symm.trans e)
        simp only [ja, ne, ite_true, ite_false]; grind
      · by_cases jb : j = b
        · simp only [jb, Ne.symm ne, ite_true, ite_false]; grind
        · have := H.mean j ja jb
          rw [lap_dot, ← this]; simp only [ja, jb, ite_false]; grind
    rw [sum_congr e1, sum_add, sum_one_at a fun j => z j * sum fun k => lap P j k * h k, sum_one_at b fun j => z j * sum fun k => lap P j k * h k] at e0
    revert e0 na nb
    generalize (sum fun k => lap P a k * h k) = x; generalize (sum fun k => lap P b k * h k) = w
    intro e0 na nb; constructor <;> intro hh <;> rw [hh] at e0 <;> grind
  have spread : ∀ {a b}, Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a b → z a = 0 → z b = 0 := by
    intro a b w
    induction w with
    | refl a => exact id
    | @step a b c hab _ ih =>
      intro h; refine ih ?_
      by_cases e : a = b
      · exact e ▸ h
      · rcases hab.2.2 with g | g
        · exact (edge a b e hab.1 hab.2.1 g).mp h
        · exact (edge b a (Ne.symm e) hab.2.1 hab.1 g).mpr h
  have off : ∀ j, j ≠ i → z j = 0 := fun j hj => spread (J j hj) (by simp only [z, ite_true])
  have one : ∀ k, P i k - Q i k = z i * lap P i k := fun k => by
    rw [hz k]; exact sum_only i _ fun j hj => by rw [off j hj]; grind
  have zi : z i = 0 := by
    have := one i; rw [C.hold, D.hold] at this; simp only [lap, one_at, ite_true, C.hold] at this; grind
  intro k; have := one k; rw [zi] at this; grind

theorem other {n : Nat} (h : 3 ≤ n) (a b : Fin n) : ∃ c, c ≠ a ∧ c ≠ b := by
  rcases Classical.em (∃ c, c ≠ a ∧ c ≠ b) with h1 | h1
  · exact h1
  · exfalso
    have h2 : ∀ c : Fin n, c.val = a.val ∨ c.val = b.val := fun c => by
      by_cases ha : c = a
      · exact .inl (congrArg _ ha)
      · by_cases hb : c = b
        · exact .inr (congrArg _ hb)
        · exact (h1 ⟨c, ha, hb⟩).elim
    have x := h2 ⟨0, by omega⟩; have y := h2 ⟨1, by omega⟩; have z := h2 ⟨2, by omega⟩
    simp only at x y z; omega

theorem determines (hn : 3 ≤ n) {G : Fin n → Fin n → Prop} (g : Good G) (C : Chain P) (D : Chain Q) (S : SameReplies G P Q) : P = Q := by
  funext i k
  obtain ⟨o, ho, _⟩ := other hn i i
  exact row_same C D S i o ho (fun b hb => g i o b ho hb) k

/-! ## Networks and balance -/

theorem Joined.mono {V : Type} {E F : V → V → Prop} (h : ∀ a b, E a b → F a b) {a b : V} (w : Joined E a b) : Joined F a b := by
  induction w with
  | refl a => exact .refl a
  | step e _ ih => exact .step (h _ _ e) ih

theorem of_balance (C : Chain P) {d : Fin n → K} (pos : ∀ i, 0 < d i) (bal : ∀ i j, d i * P i j = d j * P j i) : Represented P := by
  refine ⟨fun i j => d i * P i j, ⟨bal, fun i j => OrderedRing.mul_nonneg (by have := pos i; grind) (C.nonneg i j), fun i => by rw [C.hold]; grind,
    fun i j => (C.reach i j).mono fun a b h => OrderedRing.mul_pos (pos a) h⟩, ?_⟩
  intro a b _ h H j ja jb
  rw [sum_congr (g := fun k => d j * (P j k * h k - h j * P j k)) fun k => by grind, sum_mul, sum_sub, sum_mul, C.row, ← H.mean j ja jb]; grind

theorem to_balance (hn : 3 ≤ n) (C : Chain P) (R : Represented P) : ∃ d : Fin n → K, (∀ i, 0 < d i) ∧ ∀ i j, d i * P i j = d j * P j i := by
  obtain ⟨c, N, M⟩ := R
  have pos : ∀ i, 0 < sum (c i) := by
    intro i
    obtain ⟨j, hj, _⟩ := other hn i i
    have : ∃ k, 0 < c i k := by
      cases N.conn i j with
      | refl => exact (hj rfl).elim
      | step h _ => exact ⟨_, h⟩
    obtain ⟨k, hk⟩ := this
    have := le_sum (N.nonneg i) k; grind
  let R : Fin n → Fin n → K := fun i j => c i j / sum (c i)
  have eR : ∀ i j, R i j = (sum (c i))⁻¹ * c i j := fun i j => by simp only [R]; grind
  have ip : ∀ i, 0 < (sum (c i))⁻¹ := fun i => by have := pos i; exact Field.IsOrdered.inv_pos_iff.mpr this
  have CR : Chain R := ⟨fun i j => by rw [eR]; exact OrderedRing.mul_nonneg (by have := ip i; grind) (N.nonneg i j),
    fun i => by rw [sum_congr (eR i), sum_mul]; have := pos i; grind,
    fun i => by rw [eR, N.loop]; grind,
    fun i j => (N.conn i j).mono fun a b h => by rw [eR]; exact OrderedRing.mul_pos (ip a) h⟩
  have PR : ∀ a b, a ≠ b → ∀ h, Answer P a b h → Answer R a b h := by
    intro a b ne h H
    refine ⟨H.one, H.zero, fun j ja jb => ?_⟩
    have := M a b ne h H j ja jb
    rw [sum_congr (g := fun k => c j k * h k - h j * c j k) fun k => by grind, sum_sub, sum_mul] at this
    rw [sum_congr (g := fun k => (sum (c j))⁻¹ * (c j k * h k)) fun k => by rw [eR]; grind, sum_mul]
    have := pos j; grind
  have S : SameReplies (fun _ _ => True) P R := fun a b ne _ h => ⟨PR a b ne h, fun H => by
    obtain ⟨h', H'⟩ := reply_exists C ne
    rw [reply_unique CR (PR a b ne h' H') H]; exact H'⟩
  have e := determines hn (fun i a b ha hb => .step ⟨ha, hb, .inl trivial⟩ (.refl b)) C CR S
  refine ⟨fun i => sum (c i), pos, fun i j => ?_⟩
  rw [e, eR, eR, N.symm j i]; have := pos i; have := pos j; grind
/-! ## A panel that is not good leaves an impostor

U steps to every other state alike. If the panel falls apart without i, move a little weight in row i from one side to the other. -/

def ones (n : Nat) : K := sum fun _ : Fin n => (1 : K)

theorem three_le_ones : ∀ {n : Nat}, 3 ≤ n → (3 : K) ≤ ones n
  | n + 3, _ => by
      have := sum_nonneg (f := fun _ : Fin n => (1 : K)) fun _ => by grind
      simp only [ones, sum]; grind

/-- the even walk -/
def even (j k : Fin n) : K := (ones n - 1)⁻¹ * (1 - one_at j k)

theorem even_off {j k : Fin n} (h : k ≠ j) : even (K := K) j k = (ones n - 1)⁻¹ := by simp only [even, one_at, h, ite_false]; grind
theorem even_on (j : Fin n) : even (K := K) j j = 0 := by simp only [even, one_at, ite_true]; grind

theorem even_pos (hn : 3 ≤ n) : (0 : K) < (ones n - 1)⁻¹ := by
  have := three_le_ones (K := K) hn; exact Field.IsOrdered.inv_pos_iff.mpr (by grind)

theorem even_dot (j : Fin n) (h : Fin n → K) : (sum fun k => even j k * h k) = (ones n - 1)⁻¹ * (sum h - h j) := by
  rw [sum_congr (g := fun k => (ones n - 1)⁻¹ * (h k - one_at j k * h k)) fun k => by simp only [even]; grind, sum_mul, sum_sub, sum_one_at]

theorem even_row (hn : 3 ≤ n) (j : Fin n) : sum (even (K := K) j) = 1 := by
  have h1 := even_dot (K := K) j fun _ => 1
  rw [sum_congr (g := even j) fun k => by grind] at h1
  have := three_le_ones (K := K) hn
  rw [h1]; change (ones n - 1)⁻¹ * (ones n - 1) = 1; grind

theorem chain_of_pos {R : Fin n → Fin n → K} (pos : ∀ j k, k ≠ j → 0 < R j k) (row : ∀ j, sum (R j) = 1) (hold : ∀ j, R j j = 0) : Chain R :=
  ⟨fun i j => by by_cases h : j = i
                 · rw [h, hold]; grind
                 · have := pos i j h; grind, row, hold,
   fun i j => by by_cases h : j = i
                 · exact h ▸ .refl _
                 · exact .step (pos i j h) (.refl j)⟩

theorem even_chain (hn : 3 ≤ n) : Chain (even (n := n) (K := K)) :=
  chain_of_pos (fun j k h => by rw [even_off h]; exact even_pos hn) (even_row hn) even_on

theorem even_represented (hn : 3 ≤ n) : Represented (even (n := n) (K := K)) :=
  of_balance (even_chain hn) (d := fun _ => 1) (fun _ => by grind) fun i j => by
    by_cases h : j = i
    · rw [h]
    · rw [even_off h, even_off (Ne.symm h)]

/-- the reply of the even walk: one half at every free state -/
def half (a b k : Fin n) : K := 2⁻¹ + (one_at a k * 2⁻¹ - one_at b k * 2⁻¹)

theorem sum_half (f : Fin n → K) (a b : Fin n) : (sum fun k => f k * half a b k) = 2⁻¹ * sum f + (f a * 2⁻¹ - f b * 2⁻¹) := by
  rw [sum_congr (g := fun k => 2⁻¹ * f k + (one_at a k * (f k * 2⁻¹) - one_at b k * (f k * 2⁻¹))) fun k => by simp only [half]; grind,
    sum_add, sum_sub, sum_mul, sum_one_at a fun k => f k * 2⁻¹, sum_one_at b fun k => f k * 2⁻¹]

theorem two_ne : (2 : K) ≠ 0 := by grind

theorem half_free {a b j : Fin n} (ja : j ≠ a) (jb : j ≠ b) : half (K := K) a b j = 2⁻¹ := by simp only [half, one_at, ja, jb, ite_false]; grind

theorem even_reply (hn : 3 ≤ n) {a b : Fin n} (ne : a ≠ b) : Answer (even (K := K)) a b (half a b) := by
  refine ⟨by simp only [half, one_at, ne, ite_true, ite_false]; grind, by simp only [half, one_at, Ne.symm ne, ite_true, ite_false]; grind, fun j ja jb => ?_⟩
  rw [sum_half, even_row hn, even_off (Ne.symm ja), even_off (Ne.symm jb), half_free ja jb]; grind

/-- the even walk with row i bent by e -/
def bent (i : Fin n) (e : Fin n → K) (j k : Fin n) : K := even j k + one_at i j * e k

theorem bent_reply (hn : 3 ≤ n) {i a b : Fin n} {e : Fin n → K} (e0 : sum e = 0) (ne : a ≠ b) (same : a ≠ i → b ≠ i → e a = e b) :
    Answer (bent i e) a b (half a b) := by
  have H := even_reply (K := K) hn ne
  refine ⟨H.one, H.zero, fun j ja jb => ?_⟩
  rw [sum_congr (g := fun k => even j k * half a b k + one_at i j * (e k * half a b k)) fun k => by simp only [bent]; grind,
    sum_add, ← H.mean j ja jb, sum_mul, sum_half, e0]
  by_cases h : j = i
  · rw [same (h ▸ Ne.symm ja) (h ▸ Ne.symm jb)]; grind
  · simp only [one_at, h, ite_false]; grind

open Classical in
theorem impostor (hn : 3 ≤ n) {G : Fin n → Fin n → Prop} (ng : ¬ Good G) :
    ∃ Q : Fin n → Fin n → K, Chain Q ∧ SameReplies G even Q ∧ ¬ Represented Q := by
  obtain ⟨i, a, b, ai, bi, nj⟩ : ∃ i a b, a ≠ i ∧ b ≠ i ∧ ¬ Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a b :=
    Classical.byContradiction fun h => ng fun i a b ai bi => Classical.byContradiction fun nj => h ⟨i, a, b, ai, bi, nj⟩
  have trans : ∀ {x y z}, Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) x y → (y ≠ i ∧ z ≠ i ∧ (G y z ∨ G z y)) → Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) x z := by
    intro x y z w h
    induction w with
    | refl x => exact .step h (.refl z)
    | step e _ ih => exact .step e (ih h)
  let A : Fin n → Prop := fun k => k ≠ i ∧ Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a k
  let B : Fin n → Prop := fun k => k ≠ i ∧ ¬ Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a k
  have Aa : A a := ⟨ai, .refl a⟩
  have Bb : B b := ⟨bi, nj⟩
  let α : Fin n → K := fun k => if A k then 1 else 0
  let β : Fin n → K := fun k => if B k then 1 else 0
  have α0 : ∀ k, 0 ≤ α k := fun k => by simp only [α]; split <;> grind
  have β0 : ∀ k, 0 ≤ β k := fun k => by simp only [β]; split <;> grind
  have p1 : 1 ≤ sum α := by have := le_sum α0 a; simp only [α, Aa, ite_true] at this; exact this
  have q1 : 1 ≤ sum β := by have := le_sum β0 b; simp only [β, Bb, ite_true] at this; exact this
  have pq : sum α + sum β + 1 = ones n := by
    rw [← sum_one_at' (K := K) i, ← sum_add, ← sum_add]
    refine sum_congr fun k => ?_
    by_cases ki : k = i
    · have nA : ¬ A k := fun h => h.1 ki
      have nB : ¬ B k := fun h => h.1 ki
      simp only [α, β, one_at, nA, nB, ki, ite_true, ite_false]; grind
    · by_cases hk : Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a k
      · have yA : A k := ⟨ki, hk⟩
        have nB : ¬ B k := fun h => h.2 hk
        simp only [α, β, one_at, yA, nB, ki, ite_true, ite_false]; grind
      · have nA : ¬ A k := fun h => hk h.2
        have yB : B k := ⟨ki, hk⟩
        simp only [α, β, one_at, nA, yB, ki, ite_true, ite_false]; grind
  have u0 := even_pos (K := K) hn
  have o3 := three_le_ones (K := K) hn
  have oi : (0 : K) < (ones n)⁻¹ := Field.IsOrdered.inv_pos_iff.mpr (by grind)
  let s : K := (ones n - 1)⁻¹ * (ones n)⁻¹
  have s0 : 0 < s := OrderedRing.mul_pos u0 oi
  have so : s * ones n = (ones n - 1)⁻¹ := by simp only [s]; grind
  let e : Fin n → K := fun k => (s * sum β) * α k - (s * sum α) * β k
  have e0 : sum e = 0 := by simp only [e]; rw [sum_sub, sum_mul, sum_mul]; grind
  have eA : ∀ k, A k → e k = s * sum β := fun k h => by
    have nB : ¬ B k := fun h' => h'.2 h.2
    simp only [e, α, β, h, nB, ite_true, ite_false]; grind
  have eB : ∀ k, B k → e k = -(s * sum α) := fun k h => by
    have nA : ¬ A k := fun h' => h.2 h'.2
    simp only [e, α, β, h, nA, ite_true, ite_false]; grind
  have ei : e i = 0 := by
    have nA : ¬ A i := fun h => h.1 rfl
    have nB : ¬ B i := fun h => h.1 rfl
    simp only [e, α, β, nA, nB, ite_false]; grind
  have sq : 0 < s * sum β := OrderedRing.mul_pos s0 (by grind)
  have sp : 0 < s * sum α := OrderedRing.mul_pos s0 (by grind)
  have small : s * sum α < (ones n - 1)⁻¹ := by
    have := OrderedRing.mul_pos s0 (b := ones n - sum α) (by grind); grind
  have low : ∀ k, k ≠ i → 0 < (ones n - 1)⁻¹ + e k := fun k ki => by
    by_cases hk : Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a k
    · rw [eA k ⟨ki, hk⟩]; grind
    · rw [eB k ⟨ki, hk⟩]; grind
  have bi' : ∀ k, bent i e i k = even i k + e k := fun k => by simp only [bent, one_at, ite_true]; grind
  have bo : ∀ j k, j ≠ i → bent i e j k = even j k := fun j k h => by simp only [bent, one_at, h, ite_false]; grind
  have CQ : Chain (bent i e) := by
    refine chain_of_pos (fun j k h => ?_) (fun j => ?_) fun j => ?_
    · by_cases ji : j = i
      · subst ji; rw [bi', even_off h]; exact low k h
      · rw [bo j k ji, even_off h]; exact u0
    · have : sum (bent i e j) = sum (even j) + one_at i j * sum e := by rw [← sum_mul, ← sum_add]; exact sum_congr fun k => rfl
      rw [this, e0, even_row hn]; grind
    · by_cases ji : j = i
      · subst ji; rw [bi', even_on, ei]; grind
      · rw [bo j j ji, even_on]
  refine ⟨bent i e, CQ, fun x y ne g h => ?_, fun R => ?_⟩
  · have H1 := even_reply (K := K) hn ne
    have H2 : Answer (bent i e) x y (half x y) := bent_reply hn e0 ne fun xi yi => by
      by_cases hx : Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a x
      · rw [eA x ⟨xi, hx⟩, eA y ⟨yi, trans hx ⟨xi, yi, .inl g⟩⟩]
      · rw [eB x ⟨xi, hx⟩, eB y ⟨yi, fun hy => hx (trans hy ⟨yi, xi, .inr g⟩)⟩]
    exact ⟨fun H => reply_unique (even_chain hn) H1 H ▸ H2, fun H => reply_unique CQ H2 H ▸ H1⟩
  · obtain ⟨d, pos, bal⟩ := to_balance hn CQ R
    have ab : a ≠ b := fun h => nj (h ▸ .refl a)
    have h1 := bal a b; rw [bo a b ai, bo b a bi, even_off (Ne.symm ab), even_off ab] at h1
    have h2 := bal i a; rw [bi', bo a i ai, even_off ai, even_off (Ne.symm ai), eA a Aa] at h2
    have h3 := bal i b; rw [bi', bo b i bi, even_off bi, even_off (Ne.symm bi), eB b Bb] at h3
    have h4 : d i * (s * sum β + s * sum α) = 0 := by grind
    have := OrderedRing.mul_pos (pos i) (b := s * sum β + s * sum α) (by grind)
    grind

/-! ## Solvers -/

theorem run_same {S : Solver n K} {l : List (Fin n × Fin n)} {v : Bool} (r : Run P S l v)
    (h : ∀ a b, a ≠ b → (a, b) ∈ l → ∀ x, Answer P a b x → Answer Q a b x) : Run Q S l v := by
  induction r with
  | say v => exact .say v
  | @ask a b ne f x l v H _ ih => exact .ask (h a b ne List.mem_cons_self x H) (ih fun a b ne m => h a b ne (List.mem_cons_of_mem _ m))
end

/-! ## Counting: fewer than n pairs never make a good panel, the circle does -/

def total : {n : Nat} → (Fin n → Nat) → Nat
  | 0, _ => 0
  | _ + 1, f => f 0 + total fun i => f i.succ

theorem total_add : ∀ {n : Nat} (f g : Fin n → Nat), (total fun i => f i + g i) = total f + total g
  | 0, _, _ => rfl
  | n + 1, f, g => by have := total_add (fun i : Fin n => f i.succ) fun i => g i.succ; simp only [total, this]; omega

theorem total_zero : ∀ {n : Nat}, (total fun _ : Fin n => 0) = 0
  | 0 => rfl
  | n + 1 => by have := @total_zero n; simp only [total, this]

theorem total_one : ∀ {n : Nat} (a : Fin n), (total fun k => if k = a then 1 else 0) = 1
  | n + 1, a => by
      refine Fin.cases ?_ (fun a => ?_) a
      · have : (total fun i : Fin n => if i.succ = 0 then 1 else 0) = 0 := by simp only [Fin.succ_ne_zero, ite_false]; exact total_zero
        simp only [total, this, ite_true]
      · have h1 := total_one a
        have h2 : ¬ (0 : Fin (n + 1)) = a.succ := fun e => Fin.succ_ne_zero a e.symm
        simp only [total, Fin.succ_inj, h1, h2, ite_false]

theorem total_two : ∀ {n : Nat} (f : Fin n → Nat), (∀ i, 2 ≤ f i) → 2 * n ≤ total f
  | 0, _, _ => by omega
  | n + 1, f, h => by have h1 := total_two (fun i : Fin n => f i.succ) fun i => h i.succ; have h2 := h 0; simp only [total]; omega

variable {n : Nat}

/-- how often v occurs in the list -/
def touch (l : List (Fin n × Fin n)) (v : Fin n) : Nat :=
  match l with
  | [] => 0
  | x :: l => ((if v = x.1 then 1 else 0) + if v = x.2 then 1 else 0) + touch l v

theorem total_touch : ∀ l : List (Fin n × Fin n), total (touch l) = 2 * l.length
  | [] => total_zero
  | x :: l => by
      have : touch (x :: l) = fun v => ((if v = x.1 then 1 else 0) + if v = x.2 then 1 else 0) + touch l v := rfl
      rw [this, total_add, total_add, total_one, total_one, total_touch l, List.length_cons]; omega

theorem touch_zero : ∀ {l : List (Fin n × Fin n)} {v : Fin n}, touch l v = 0 → ∀ a b, (a, b) ∈ l → a ≠ v ∧ b ≠ v
  | [], _, _, _, _, m => by cases m
  | x :: l, v, h, a, b, m => by
      simp only [touch] at h
      rcases List.mem_cons.mp m with e | m
      · subst e
        constructor <;> intro e <;> subst e <;> simp only [ite_true] at h <;> omega
      · exact touch_zero (by omega) a b m

/-- a label that occurs at most once has at most one partner -/
theorem touch_one (hn : 3 ≤ n) : ∀ {l : List (Fin n × Fin n)} {v : Fin n}, touch l v ≤ 1 →
    ∃ u, u ≠ v ∧ ∀ a b, (a, b) ∈ l → (a = v → b = u) ∧ (b = v → a = u)
  | [], v, _ => by obtain ⟨u, hu, _⟩ := other hn v v; exact ⟨u, hu, fun _ _ m => by cases m⟩
  | x :: l, v, h => by
      simp only [touch] at h
      by_cases h1 : v = x.1
      · have h2 : v ≠ x.2 := fun e => by simp only [← h1, ← e, ite_true] at h; omega
        have h0 : touch l v = 0 := by simp only [← h1, ite_true] at h; omega
        refine ⟨x.2, Ne.symm h2, fun a b m => ?_⟩
        rcases List.mem_cons.mp m with e | m
        · subst e; exact ⟨fun _ => rfl, fun e => (h2 e.symm).elim⟩
        · have := touch_zero h0 a b m; exact ⟨fun e => (this.1 e).elim, fun e => (this.2 e).elim⟩
      · by_cases h2 : v = x.2
        · have h0 : touch l v = 0 := by simp only [← h2, ite_true] at h; omega
          refine ⟨x.1, Ne.symm h1, fun a b m => ?_⟩
          rcases List.mem_cons.mp m with e | m
          · subst e; exact ⟨fun e => (h1 e.symm).elim, fun _ => rfl⟩
          · have := touch_zero h0 a b m; exact ⟨fun e => (this.1 e).elim, fun e => (this.2 e).elim⟩
        · obtain ⟨u, hu, H⟩ := touch_one hn (l := l) (v := v) (by omega)
          refine ⟨u, hu, fun a b m => ?_⟩
          rcases List.mem_cons.mp m with e | m
          · subst e; exact ⟨fun e => (h1 e.symm).elim, fun e => (h2 e.symm).elim⟩
          · exact H a b m

theorem few_fail (hn : 3 ≤ n) {l : List (Fin n × Fin n)} (hl : l.length < n) : ¬ Good fun a b => (a, b) ∈ l := by
  intro g
  obtain ⟨v, hv⟩ : ∃ v, touch l v ≤ 1 := Classical.byContradiction fun h => by
    have := total_two (touch l) fun i => by have : ¬ touch l i ≤ 1 := fun e => h ⟨i, e⟩; omega
    rw [total_touch] at this; omega
  obtain ⟨u, hu, H⟩ := touch_one hn hv
  obtain ⟨w, hwv, hwu⟩ := other hn v u
  cases g u v w (Ne.symm hu) hwu with
  | refl => exact hwv rfl
  | step h _ => rcases h.2.2 with m | m
                · exact h.2.1 ((H _ _ m).1 rfl)
                · exact h.2.1 ((H _ _ m).2 rfl)

theorem Joined.trans {V : Type} {E : V → V → Prop} {a b c : V} (v : Joined E a b) (w : Joined E b c) : Joined E a c := by
  induction v with
  | refl a => exact w
  | step e _ ih => exact .step e (ih w)

theorem Joined.back {V : Type} {E : V → V → Prop} (s : ∀ a b, E a b → E b a) {a b : V} (w : Joined E a b) : Joined E b a := by
  induction w with
  | refl a => exact .refl a
  | step e _ ih => exact ih.trans (.step (s _ _ e) (.refl _))

theorem cycle_enough : CycleEnough := by
  intro n hn i a b ai bi
  let E : Fin n → Fin n → Prop := fun u v => u ≠ i ∧ v ≠ i ∧ (v.val = (u.val + 1) % n ∨ u.val = (v.val + 1) % n)
  have symm : ∀ a b, E a b → E b a := fun a b h => ⟨h.2.1, h.1, h.2.2.symm⟩
  have up : ∀ (t : Nat) (a b : Fin n), a.val + t = b.val → (∀ x : Fin n, a.val ≤ x.val → x.val ≤ b.val → x ≠ i) → Joined E a b := by
    intro t
    induction t with
    | zero => intro a b h _; have : a = b := Fin.ext (by omega); exact this ▸ .refl a
    | succ t ih =>
      intro a b h f
      have := b.isLt
      refine .step (b := ⟨a.val + 1, by omega⟩) ⟨f a (by omega) (by omega), f _ (by simp only; omega) (by simp only; omega), .inl ?_⟩ (ih _ b (by simp only; omega) fun x h1 h2 => f x (by simp only at h1; omega) h2)
      simp only; rw [Nat.mod_eq_of_lt (by omega)]
  have ltr : ∀ a b : Fin n, a.val ≤ b.val → a ≠ i → b ≠ i → Joined E a b := by
    intro a b h ai bi
    have := a.isLt; have := b.isLt; have hi := i.isLt
    have ai' : a.val ≠ i.val := fun e => ai (Fin.ext e)
    have bi' : b.val ≠ i.val := fun e => bi (Fin.ext e)
    by_cases mid : a.val < i.val ∧ i.val < b.val
    · let z : Fin n := ⟨0, by omega⟩
      let m : Fin n := ⟨n - 1, by omega⟩
      have h1 : Joined E z a := up a.val z a (by simp only [z]; omega) fun x _ h2 e => by subst e; omega
      have h2 : Joined E b m := up (n - 1 - b.val) b m (by simp only [m]; omega) fun x h1 _ e => by subst e; omega
      have h3 : E m z := ⟨fun e => by have := congrArg Fin.val e; simp only [m] at this; omega, fun e => by have := congrArg Fin.val e; simp only [z] at this; omega, .inl (by
        simp only [m, z]; rw [show n - 1 + 1 = n by omega, Nat.mod_self])⟩
      exact ((h2.trans (.step h3 (.refl z))).trans h1).back symm
    · exact up (b.val - a.val) a b (by omega) fun x h1 h2 e => by subst e; omega
  rcases Nat.le_total a.val b.val with h | h
  · exact ltr a b h ai bi
  · exact (ltr b a h bi ai).back symm

theorem one_reply : OneReply := by
  intro K _ _ _ _ _ _ n P C a b ne
  obtain ⟨h, H⟩ := reply_exists C ne
  exact ⟨h, H, fun h' H' => reply_unique C H H'⟩

theorem network_is_balance : NetworkIsBalance := by
  intro K _ _ _ _ _ _ n P hn C
  exact ⟨to_balance hn C, fun ⟨d, pos, bal⟩ => of_balance C pos bal⟩

theorem panel_determines : PanelDetermines := by
  intro K _ _ _ _ _ _ n G hn
  constructor
  · intro h; refine Classical.byContradiction fun ng => ?_
    obtain ⟨Q, CQ, S, nR⟩ := impostor (K := K) hn ng
    exact nR (h _ Q (even_chain hn) CQ S ▸ even_represented hn)
  · exact fun g P Q C D S => determines hn g C D S

theorem panel_decides : PanelDecides := by
  intro K _ _ _ _ _ _ n G hn
  constructor
  · intro h; refine Classical.byContradiction fun ng => ?_
    obtain ⟨Q, CQ, S, nR⟩ := impostor (K := K) hn ng
    exact nR ((h _ Q (even_chain hn) CQ S).mp (even_represented hn))
  · exact fun g P Q C D S => by rw [determines hn g C D S]

theorem needs_n : NeedsN := by
  intro K _ _ _ _ _ _ n hn
  refine ⟨even, even_chain hn, fun S right l v r => Classical.byContradiction fun h => ?_⟩
  obtain ⟨Q, CQ, same, nR⟩ := impostor (K := K) hn (few_fail hn (l := l) (by omega))
  have r' : Run Q S l v := run_same r fun a b ne m x H => (same a b ne m x).mp H
  exact nR ((right Q CQ l v r').mp ((right _ (even_chain hn) l v r).mpr (even_represented hn)))

/-! ## Added after the statements were fixed: NeedsN is not empty. A solver that is always right exists, and it asks exactly n questions. -/

section
variable {K : Type} [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]

open Classical in
/-- ask a fixed list, keep what the replies say about the walk, then say yes if some walk with a network fits -/
noncomputable def askAll : List { x : Fin n × Fin n // x.1 ≠ x.2 } → ((Fin n → Fin n → K) → Prop) → Solver n K
  | [], T => .say (decide (∃ P, Chain P ∧ Represented P ∧ T P))
  | x :: l, T => .ask x.1.1 x.1.2 x.2 fun h => askAll l fun P => T P ∧ Answer P x.1.1 x.1.2 h

open Classical in
theorem askAll_run {Q : Fin n → Fin n → K} : ∀ (l : List { x : Fin n × Fin n // x.1 ≠ x.2 }) (T : (Fin n → Fin n → K) → Prop) {l' : List (Fin n × Fin n)} {v : Bool},
    T Q → Run Q (askAll l T) l' v → l'.length = l.length ∧ ∃ T' : (Fin n → Fin n → K) → Prop, v = decide (∃ P, Chain P ∧ Represented P ∧ T' P) ∧ T' Q ∧
      ∀ P, T' P → T P ∧ ∀ x ∈ l, ∃ h, Answer P x.1.1 x.1.2 h ∧ Answer Q x.1.1 x.1.2 h
  | [], T, _, _, t, r => by cases r; exact ⟨rfl, T, rfl, t, fun P p => ⟨p, fun x m => by cases m⟩⟩
  | x :: l, T, _, _, t, r => by
      cases r with
      | @ask _ _ _ _ h _ _ H r =>
        obtain ⟨len, T', e, t', f⟩ := askAll_run l _ ⟨t, H⟩ r
        refine ⟨by simp only [List.length_cons, len], T', e, t', fun P p => ⟨(f P p).1.1, fun y m => ?_⟩⟩
        rcases List.mem_cons.mp m with e | m
        · subst e; exact ⟨h, (f P p).1.2, H⟩
        · exact (f P p).2 y m

theorem askAll_stops {Q : Fin n → Fin n → K} (C : Chain Q) : ∀ (l : List { x : Fin n × Fin n // x.1 ≠ x.2 }) T, ∃ l' v, Run Q (askAll l T) l' v
  | [], T => ⟨_, _, .say _⟩
  | x :: l, T => by
      obtain ⟨h, H⟩ := reply_exists C x.2
      obtain ⟨l', v, r⟩ := askAll_stops C l fun P => T P ∧ Answer P x.1.1 x.1.2 h
      exact ⟨_, _, .ask H r⟩
end

theorem n_enough (K : Type) [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K] (n : Nat) (hn : 3 ≤ n) :
    ∃ S : Solver n K, ∀ Q, Chain Q → (∃ l v, Run Q S l v) ∧ ∀ l v, Run Q S l v → l.length = n ∧ (v = true ↔ Represented Q) := by
  classical
  let next : Fin n → Fin n := fun a => ⟨(a.val + 1) % n, Nat.mod_lt _ (by omega)⟩
  have ne : ∀ a, a ≠ next a := fun a e => by
    have h := congrArg Fin.val e; simp only [next] at h; have := a.isLt
    by_cases l : a.val + 1 < n
    · rw [Nat.mod_eq_of_lt l] at h; omega
    · rw [show a.val + 1 = n by omega, Nat.mod_self] at h; omega
  let L : List { x : Fin n × Fin n // x.1 ≠ x.2 } := (List.finRange n).map fun a => ⟨(a, next a), ne a⟩
  refine ⟨askAll L fun _ => True, fun Q CQ => ⟨askAll_stops CQ L _, fun l v r => ?_⟩⟩
  obtain ⟨len, T, e, t, f⟩ := askAll_run L _ trivial r
  refine ⟨by rw [len]; simp only [L, List.length_map, List.length_finRange], ?_⟩
  rw [e, decide_eq_true_iff]
  constructor
  · intro ⟨P, CP, RP, tP⟩
    have S : SameReplies (fun a b : Fin n => b.val = (a.val + 1) % n) P Q := fun a b nab g h => by
      have hb : b = next a := Fin.ext g
      subst hb
      obtain ⟨x, H1, H2⟩ := (f P tP).2 ⟨(a, next a), ne a⟩ (List.mem_map.mpr ⟨a, List.mem_finRange a, rfl⟩)
      exact ⟨fun H => reply_unique CP H1 H ▸ H2, fun H => reply_unique CQ H2 H ▸ H1⟩
    exact determines hn (cycle_enough n hn) CP CQ S ▸ RP
  · exact fun R => ⟨Q, CQ, R, t⟩

end AxiomVoltage
#print axioms AxiomVoltage.one_reply
#print axioms AxiomVoltage.panel_determines
#print axioms AxiomVoltage.panel_decides
#print axioms AxiomVoltage.network_is_balance
#print axioms AxiomVoltage.cycle_enough
#print axioms AxiomVoltage.needs_n
#print axioms AxiomVoltage.n_enough
