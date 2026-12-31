import Proof
import SpecErrors
namespace AxiomVoltage
open Lean.Grind
set_option linter.unusedSectionVars false
set_option linter.unusedVariables false
set_option linter.unusedSimpArgs false
variable {n : Nat}

/-- the question joins the two sides, away from i -/
def Cross (i : Fin n) (A : Fin n → Prop) (x : Fin n × Fin n) : Prop := x.1 ≠ i ∧ x.2 ≠ i ∧ (A x.1 ↔ ¬ A x.2)

theorem cross_yes {i : Fin n} {A : Fin n → Prop} {x : Fin n × Fin n} (l : List (Fin n × Fin n)) (h : Cross i A x) : crossing i A (x :: l) = 1 + crossing i A l := by
  unfold Cross at h; simp only [crossing]; rw [ite_eq_left h]

theorem cross_no {i : Fin n} {A : Fin n → Prop} {x : Fin n × Fin n} (l : List (Fin n × Fin n)) (h : ¬ Cross i A x) : crossing i A (x :: l) = crossing i A l := by
  unfold Cross at h; simp only [crossing]; rw [ite_eq_right h, Nat.zero_add]

/-! ## Enough crossings: wrong replies can be put right -/

section
variable {K : Type} [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
variable {P Q : Fin n → Fin n → K}

/-- keep the questions where the received reply fits both walks -/
theorem keep : ∀ (l : List (Fin n × Fin n)) (r : Nat → Fin n → K), ∃ l' : List (Fin n × Fin n),
    (∀ x ∈ l', ∃ h, Answer P x.1 x.2 h ∧ Answer Q x.1 x.2 h) ∧
    ∀ i A, crossing i A l ≤ crossing i A l' + (misses P l r + misses Q l r)
  | [], r => ⟨[], (fun x m => by cases m), (fun i A => Nat.zero_le _)⟩
  | x :: l, r => by
      obtain ⟨l', h1, h2⟩ := keep l fun k => r (k + 1)
      by_cases hP : Answer P x.1 x.2 (r 0)
      · by_cases hQ : Answer Q x.1 x.2 (r 0)
        · refine ⟨x :: l', fun y m => ?_, fun i A => ?_⟩
          · rcases List.mem_cons.mp m with e | m
            · subst e; exact ⟨_, hP, hQ⟩
            · exact h1 y m
          · have := h2 i A; simp only [crossing, misses, hP, hQ, ite_true]; omega
        · refine ⟨l', h1, fun i A => ?_⟩
          have := h2 i A; simp only [crossing, misses, hP, hQ, ite_true, ite_false]; split <;> omega
      · refine ⟨l', h1, fun i A => ?_⟩
        have := h2 i A; simp only [crossing, misses, hP, ite_false]; split <;> split <;> omega

theorem crossing_zero {i : Fin n} {A : Fin n → Prop} : ∀ {l : List (Fin n × Fin n)}, (∀ x ∈ l, ¬ Cross i A x) → crossing i A l = 0
  | [], _ => rfl
  | x :: l, h => (cross_no l (h x List.mem_cons_self)).trans (crossing_zero fun y m => h y (List.mem_cons_of_mem _ m))

theorem strong_repairs (hn : 3 ≤ n) {t : Nat} {l : List (Fin n × Fin n)} (s : Strong t l) : Repairs K t l := by
  intro P Q C D r hP hQ
  obtain ⟨l', h1, h2⟩ := keep (P := P) (Q := Q) l r
  refine determines hn (G := fun a b => (a, b) ∈ l') ?_ C D fun a b ne m h => ?_
  · intro i a b ai bi
    refine Classical.byContradiction fun nj => ?_
    let E : Fin n → Fin n → Prop := fun u v => u ≠ i ∧ v ≠ i ∧ ((u, v) ∈ l' ∨ (v, u) ∈ l')
    have h3 := s i (fun k => Joined E a k) ⟨a, ai, .refl a⟩ ⟨b, bi, nj⟩
    have h4 := h2 i fun k => Joined E a k
    have h5 : crossing i (fun k => Joined E a k) l' = 0 := crossing_zero fun x m c => by
      obtain ⟨c1, c2, c3⟩ := c
      by_cases h : Joined E a x.1
      · exact c3.mp h (h.trans (.step ⟨c1, c2, .inl m⟩ (.refl _)))
      · exact h (c3.mpr fun h' => h (h'.trans (.step ⟨c2, c1, .inr m⟩ (.refl _))))
    omega
  · obtain ⟨x, HP, HQ⟩ := h1 (a, b) m
    exact ⟨fun H => reply_unique C HP H ▸ HQ, fun H => reply_unique D HQ H ▸ HP⟩

/-! ## Too few crossings: two walks can share the blame -/

def front (h : Fin n → K) (r : Nat → Fin n → K) : Nat → Fin n → K
  | 0 => h
  | k + 1 => r k

theorem misses_hit {x : Fin n × Fin n} {h : Fin n → K} (l : List (Fin n × Fin n)) (r : Nat → Fin n → K) (H : Answer P x.1 x.2 h) :
    misses P (x :: l) (front h r) = misses P l r := by
  have : Answer P x.1 x.2 (front h r 0) := H
  simp only [misses]; rw [ite_eq_left this, Nat.zero_add]; rfl

open Classical in
theorem misses_le {x : Fin n × Fin n} {h : Fin n → K} (l : List (Fin n × Fin n)) (r : Nat → Fin n → K) :
    misses P (x :: l) (front h r) ≤ 1 + misses P l r := by
  have : misses P (x :: l) (front h r) = (if Answer P x.1 x.2 (front h r 0) then 0 else 1) + misses P l r := rfl
  rw [this]; split <;> omega

/-- replies between the two walks: at most t₁ wrong for P, at most t₂ wrong for Q -/
theorem split {i : Fin n} {A : Fin n → Prop} (C : Chain P) (D : Chain Q) : ∀ {l : List (Fin n × Fin n)}, Proper l →
    (∀ x ∈ l, ¬ Cross i A x → ∀ h, Answer P x.1 x.2 h ↔ Answer Q x.1 x.2 h) → ∀ t₁ t₂, crossing i A l ≤ t₁ + t₂ →
    ∃ r : Nat → Fin n → K, misses P l r ≤ t₁ ∧ misses Q l r ≤ t₂
  | [], _, _, t₁, t₂, _ => ⟨fun _ _ => 0, Nat.zero_le _, Nat.zero_le _⟩
  | x :: l, p, s, t₁, t₂, c => by
      have go := split C D (l := l) (fun y m => p y (List.mem_cons_of_mem _ m)) fun y m => s y (List.mem_cons_of_mem _ m)
      obtain ⟨h, H⟩ := reply_exists C (p x List.mem_cons_self)
      by_cases cr : Cross i A x
      · rw [cross_yes l cr] at c
        by_cases h0 : t₁ = 0
        · obtain ⟨r, r1, r2⟩ := go t₁ (t₂ - 1) (by omega)
          have := misses_le (P := Q) (x := x) (h := h) l r
          exact ⟨front h r, by rw [misses_hit l r H]; exact r1, by omega⟩
        · obtain ⟨h', H'⟩ := reply_exists D (p x List.mem_cons_self)
          obtain ⟨r, r1, r2⟩ := go (t₁ - 1) t₂ (by omega)
          have := misses_le (P := P) (x := x) (h := h') l r
          exact ⟨front h' r, by omega, by rw [misses_hit l r H']; exact r2⟩
      · have H' := (s x List.mem_cons_self cr h).mp H
        obtain ⟨r, r1, r2⟩ := go t₁ t₂ (by rwa [cross_no l cr] at c)
        exact ⟨front h r, by rw [misses_hit l r H]; exact r1, by rw [misses_hit l r H']; exact r2⟩

theorem settles_strong (hn : 3 ≤ n) {t : Nat} {l : List (Fin n × Fin n)} (p : Proper l) (h : Settles K t l) : Strong t l := by
  intro i A ⟨a, ai, ha⟩ ⟨b, bi, hb⟩
  refine Classical.byContradiction fun few => ?_
  have ng : ¬ Good fun u v : Fin n => ¬ Cross i A (u, v) := by
    intro g
    have stay : ∀ {u v}, Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (¬ Cross i A (u, v) ∨ ¬ Cross i A (v, u))) u v → A u → A v := by
      intro u v w
      induction w with
      | refl u => exact id
      | step e _ ih =>
        obtain ⟨e1, e2, e3⟩ := e
        intro hu; refine ih (Classical.byContradiction fun hv => ?_)
        rcases e3 with e3 | e3
        · exact e3 ⟨e1, e2, fun _ => hv, fun _ => hu⟩
        · exact e3 ⟨e2, e1, fun h => (hv h).elim, fun h => (h hu).elim⟩
    exact hb (stay (g i a b ai bi) ha)
  obtain ⟨Q, CQ, same, nR⟩ := impostor (K := K) hn ng
  obtain ⟨r, r1, r2⟩ := split (even_chain (K := K) hn) CQ p (fun x m c => same x.1 x.2 (p x m) c) t t (by omega)
  exact nR ((h _ Q (even_chain hn) CQ r r1 r2).mp (even_represented hn))
end

theorem repair_is_cut : RepairIsCut := by
  intro K _ _ _ _ _ _ n t l hn p
  exact ⟨fun h => settles_strong (K := K) hn p fun P Q C D r a b => by rw [h P Q C D r a b], strong_repairs hn⟩

theorem settle_is_cut : SettleIsCut := by
  intro K _ _ _ _ _ _ n t l hn p
  exact ⟨settles_strong hn p, fun s P Q C D r a b => by rw [strong_repairs hn s P Q C D r a b]⟩

/-! ## The price from below -/

theorem total_le : ∀ {n : Nat} {f g : Fin n → Nat}, (∀ i, f i ≤ g i) → total f ≤ total g
  | 0, _, _, _ => Nat.le_refl _
  | n + 1, f, g, h => by have h1 := total_le (f := fun i : Fin n => f i.succ) (g := fun i => g i.succ) fun i => h i.succ; have := h 0; simp only [total]; omega

theorem total_const (c : Nat) : ∀ n : Nat, (total fun _ : Fin n => c) = n * c
  | 0 => by simp only [total]; omega
  | n + 1 => by have := total_const c n; simp only [total, this]; rw [Nat.succ_mul]; omega

/-- cut off v alone, with a partner u of v taken away: every crossing question touches v, and the one with u is lost -/
theorem alone {u v : Fin n} : ∀ l : List (Fin n × Fin n), crossing u (· = v) l ≤ touch l v
  | [] => Nat.le_refl _
  | x :: l => by
      have := alone (u := u) (v := v) l
      simp only [crossing, touch]
      by_cases h1 : v = x.1
      · simp only [← h1, ite_true]; split <;> omega
      · by_cases h2 : v = x.2
        · simp only [← h2, ite_true]; split <;> omega
        · have h1' := Ne.symm h1; have h2' := Ne.symm h2
          simp only [h1, h2, h1', h2', ite_false]; simp; exact this

theorem alone_less {u v : Fin n} : ∀ {l : List (Fin n × Fin n)}, (u, v) ∈ l ∨ (v, u) ∈ l → crossing u (· = v) l + 1 ≤ touch l v
  | x :: l, m => by
      by_cases e : x = (u, v) ∨ x = (v, u)
      · have := alone (u := u) (v := v) l
        rcases e with e | e <;> subst e <;> simp only [crossing, touch, ite_true, ne_eq, not_true_eq_false, false_and, and_false, ite_false] <;> omega
      · have m' : (u, v) ∈ l ∨ (v, u) ∈ l := by
          rcases m with m | m <;> rcases List.mem_cons.mp m with h | h
          · exact (e (.inl h.symm)).elim
          · exact .inl h
          · exact (e (.inr h.symm)).elim
          · exact .inr h
        have := alone_less m'
        have h1 := alone (u := u) (v := v) [x]
        simp only [crossing, touch] at h1; simp only [crossing, touch]; omega

theorem touched {v : Fin n} : ∀ {l : List (Fin n × Fin n)}, touch l v ≠ 0 → ∃ u, (u, v) ∈ l ∨ (v, u) ∈ l
  | [], h => (h rfl).elim
  | x :: l, h => by
      by_cases h1 : v = x.1
      · exact ⟨x.2, .inr (by rw [h1]; exact List.mem_cons_self)⟩
      · by_cases h2 : v = x.2
        · exact ⟨x.1, .inl (by rw [h2]; exact List.mem_cons_self)⟩
        · simp only [touch, h1, h2, ite_false] at h
          obtain ⟨u, hu⟩ := touched (l := l) (v := v) (by omega)
          exact ⟨u, hu.imp (List.mem_cons_of_mem _) (List.mem_cons_of_mem _)⟩

theorem busy (hn : 3 ≤ n) {t : Nat} {l : List (Fin n × Fin n)} (p : Proper l) (s : Strong t l) (v : Fin n) : 2 * t + 2 ≤ touch l v := by
  have h0 : touch l v ≠ 0 := fun e => by
    obtain ⟨u, hu, _⟩ := other hn v v
    obtain ⟨w, hw, hwu⟩ := other hn v u
    have h1 := s u (· = v) ⟨v, Ne.symm hu, rfl⟩ ⟨w, hwu, hw⟩
    have h2 := alone (u := u) (v := v) l; omega
  obtain ⟨u, hu⟩ := touched h0
  have uv : u ≠ v := by rcases hu with m | m; exact p _ m; exact Ne.symm (p _ m)
  obtain ⟨w, hw, hwu⟩ := other hn v u
  have h1 := s u (· = v) ⟨v, Ne.symm uv, rfl⟩ ⟨w, hwu, hw⟩
  have h2 := alone_less hu; omega

theorem price_at_least : PriceAtLeast := by
  intro n t l hn p s
  have h1 := total_le (busy hn p s)
  rw [total_const, total_touch] at h1
  have : n * (2 * t + 2) = 2 * (n * (t + 1)) := by rw [show 2 * t + 2 = 2 * (t + 1) by omega, Nat.mul_left_comm]
  omega

/-- how often the pair {u, v} stands in the list -/
def pairs (l : List (Fin n × Fin n)) (v u : Fin n) : Nat :=
  match l with
  | [] => 0
  | x :: l => (if x = (u, v) ∨ x = (v, u) then 1 else 0) + pairs l v u

theorem pairs_zero {v u : Fin n} : ∀ {l : List (Fin n × Fin n)}, (∀ x ∈ l, x ≠ (u, v) ∧ x ≠ (v, u)) → pairs l v u = 0
  | [], _ => rfl
  | x :: l, h => by
      have h1 := h x List.mem_cons_self; have h2 := pairs_zero (l := l) fun y m => h y (List.mem_cons_of_mem _ m)
      simp only [pairs, h1, h2, or_self, ite_false]

theorem pairs_one {v u : Fin n} : ∀ {l : List (Fin n × Fin n)}, Simple l → pairs l v u ≤ 1
  | [], _ => Nat.zero_le _
  | x :: l, s => by
      obtain ⟨s1, s2⟩ := List.pairwise_cons.mp s
      by_cases h : x = (u, v) ∨ x = (v, u)
      · have : pairs l v u = 0 := pairs_zero fun y m => by
          have := s1 y m
          constructor <;> intro e <;> subst e <;> rcases h with h | h <;> subst h <;> first | exact this.1 rfl | exact this.2 rfl
        simp only [pairs, this]; split <;> omega
      · have := pairs_one (v := v) (u := u) s2; simp only [pairs, h, ite_false]; omega

theorem touch_pairs (v : Fin n) : ∀ {l : List (Fin n × Fin n)}, Proper l → touch l v = total (pairs l v)
  | [], _ => total_zero.symm
  | x :: l, p => by
      have h1 := touch_pairs v (l := l) fun y m => p y (List.mem_cons_of_mem _ m)
      have ne := p x List.mem_cons_self
      have : pairs (x :: l) v = fun u => (if x = (u, v) ∨ x = (v, u) then 1 else 0) + pairs l v u := rfl
      rw [this, total_add, ← h1]; simp only [touch]
      by_cases e1 : v = x.1
      · have e2 : ¬ v = x.2 := fun e => ne (e1.symm.trans e)
        have : (fun u : Fin n => if x = (u, v) ∨ x = (v, u) then 1 else 0) = fun u => if u = x.2 then 1 else 0 := by
          funext u; congr 1; apply propext; constructor
          · rintro (h | h)
            · exact (e2 (congrArg Prod.snd h).symm).elim
            · exact (congrArg Prod.snd h).symm
          · intro h; exact .inr (Prod.ext e1.symm h.symm)
        rw [this, total_one]; simp only [← e1, e2, ite_true, ite_false]
      · by_cases e2 : v = x.2
        · have : (fun u : Fin n => if x = (u, v) ∨ x = (v, u) then 1 else 0) = fun u => if u = x.1 then 1 else 0 := by
            funext u; congr 1; apply propext; constructor
            · rintro (h | h)
              · exact (congrArg Prod.fst h).symm
              · exact (e1 (congrArg Prod.fst h).symm).elim
            · intro h; exact .inl (Prod.ext h.symm e2.symm)
          rw [this, total_one]; simp only [← e2, e1, ite_true, ite_false]
        · have : (fun u : Fin n => if x = (u, v) ∨ x = (v, u) then 1 else 0) = fun _ => 0 := by
            funext u; have : ¬ (x = (u, v) ∨ x = (v, u)) := by
              rintro (h | h)
              · exact e2 (congrArg Prod.snd h).symm
              · exact e1 (congrArg Prod.fst h).symm
            simp only [this, ite_false]
          rw [this, total_zero]; simp only [e1, e2, ite_false]

theorem too_small : TooSmall := by
  intro n t l hn p s st
  let v : Fin n := ⟨0, by omega⟩
  have h1 := busy hn p st v
  rw [touch_pairs v p] at h1
  have h2 : (total fun u => pairs l v u + if u = v then 1 else 0) ≤ total fun _ : Fin n => 1 := total_le fun u => by
    have := pairs_one (v := v) (u := u) s
    by_cases e : u = v
    · have : pairs l v u = 0 := by
        rw [e]; exact pairs_zero fun x m => by
          have := p x m
          constructor <;> intro h <;> rw [h] at this <;> exact this rfl
      rw [this, ite_eq_left e]; omega
    · simp only [e, ite_false]; omega
  rw [total_add, total_one, total_const] at h2
  have : total (pairs l v) = total fun u => pairs l v u := rfl
  omega

/-! ## The price is reached: each label is asked together with the next t+1 round the circle -/

theorem wrap {x n : Nat} (h : x < 2 * n) : x % n = if x < n then x else x - n := by
  split
  · exact Nat.mod_eq_of_lt (by assumption)
  · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]

/-- k places further round the circle -/
def step (a : Fin n) (k : Nat) : Fin n := ⟨(a.val + k) % n, Nat.mod_lt _ (Nat.lt_of_le_of_lt (Nat.zero_le _) a.isLt)⟩

theorem step_step (a : Fin n) (j k : Nat) : step (step a j) k = step a (j + k) := by
  apply Fin.ext; simp only [step]; rw [Nat.mod_add_mod, Nat.add_assoc]

theorem step_zero (a : Fin n) : step a 0 = a := by
  apply Fin.ext; simp only [step]; exact Nat.mod_eq_of_lt a.isLt

theorem step_inj {a : Fin n} {j k : Nat} (hj : j < n) (hk : k < n) (e : step a j = step a k) : j = k := by
  have h := congrArg Fin.val e; have ha := a.isLt
  simp only [step] at h; rw [wrap (by omega), wrap (by omega)] at h
  split at h <;> split at h <;> omega

theorem step_to (a b : Fin n) (ne : a ≠ b) : ∃ m, 0 < m ∧ m < n ∧ b = step a m ∧ a = step b (n - m) := by
  have ha := a.isLt; have hb := b.isLt
  have ne' : a.val ≠ b.val := fun e => ne (Fin.ext e)
  by_cases h : a.val < b.val
  · refine ⟨b.val - a.val, by omega, by omega, Fin.ext ?_, Fin.ext ?_⟩
    · simp only [step]; rw [wrap (by omega)]; split <;> omega
    · simp only [step]; rw [wrap (by omega)]; split <;> omega
  · refine ⟨b.val + n - a.val, by omega, by omega, Fin.ext ?_, Fin.ext ?_⟩
    · simp only [step]; rw [wrap (by omega)]; split <;> omega
    · simp only [step]; rw [wrap (by omega)]; split <;> omega

def circle (t n : Nat) : List (Fin n × Fin n) := (List.finRange n).flatMap fun a => (List.range (t + 1)).map fun s => (a, step a (s + 1))

theorem mem_circle {t : Nat} {x : Fin n × Fin n} : x ∈ circle t n ↔ ∃ s, s < t + 1 ∧ x = (x.1, step x.1 (s + 1)) := by
  simp only [circle, List.mem_flatMap, List.mem_map, List.mem_range]
  constructor
  · rintro ⟨a, _, s, hs, rfl⟩; exact ⟨s, hs, rfl⟩
  · rintro ⟨s, hs, e⟩; exact ⟨x.1, List.mem_finRange _, s, hs, e.symm⟩

theorem near (t : Nat) (x : Fin n) {j k : Nat} (h : j < k) (h' : k ≤ j + t + 1) : (step x j, step x k) ∈ circle t n :=
  mem_circle.mpr ⟨k - j - 1, by omega, by simp only; rw [step_step, show j + (k - j - 1 + 1) = k by omega]⟩

theorem circle_length (t n : Nat) : (circle t n).length = n * (t + 1) := by
  have : ∀ l : List (Fin n), (l.flatMap fun a => (List.range (t + 1)).map fun s => (a, step a (s + 1))).length = l.length * (t + 1) := by
    intro l
    induction l with
    | nil => simp
    | cons a l ih => rw [List.flatMap_cons, List.length_append, ih, List.length_map, List.length_range, List.length_cons, Nat.succ_mul]; omega
  rw [circle, this, List.length_finRange]

theorem circle_proper {t : Nat} (h : 2 * t + 3 ≤ n) : Proper (circle t n) := by
  intro x m e
  obtain ⟨s, hs, hx⟩ := mem_circle.mp m
  have h1 : step x.1 0 = step x.1 (s + 1) := by rw [step_zero]; exact e.trans (congrArg Prod.snd hx)
  have := step_inj (by omega) (by omega) h1; omega

theorem circle_simple {t : Nat} (h : 2 * t + 3 ≤ n) : Simple (circle t n) := by
  have back : ∀ {a a' : Fin n} {s s' : Nat}, s < t + 1 → s' < t + 1 → (a, step a (s + 1)) ≠ (step a' (s' + 1), a') := by
    intro a a' s s' hs hs' e
    have e1 : a = step a' (s' + 1) := congrArg Prod.fst e
    have e2 : step a (s + 1) = a' := congrArg Prod.snd e
    rw [e1, step_step] at e2
    have := step_inj (j := s' + 1 + (s + 1)) (k := 0) (by omega) (by omega) (e2.trans (step_zero a').symm); omega
  refine List.pairwise_flatMap.mpr ⟨fun a _ => List.pairwise_map.mpr ?_, ?_⟩
  · refine (List.pairwise_lt_range (n := t + 1)).imp_of_mem ?_
    intro s s' hs hs' lt
    have hs := List.mem_range.mp hs; have hs' := List.mem_range.mp hs'
    refine ⟨fun e => ?_, back hs hs'⟩
    have := step_inj (by omega) (by omega) (congrArg Prod.snd e); omega
  · refine (List.nodup_finRange n).imp ?_
    intro a a' ne x hx y hy
    obtain ⟨s, hs, rfl⟩ := List.mem_map.mp hx
    obtain ⟨s', hs', rfl⟩ := List.mem_map.mp hy
    exact ⟨fun e => ne (congrArg Prod.fst e), back (List.mem_range.mp hs) (List.mem_range.mp hs')⟩

open Classical in
/-- give every crossing question to one label; how many a label gets -/
noncomputable def given (i : Fin n) (A : Fin n → Prop) (own : Fin n × Fin n → Fin n) (l : List (Fin n × Fin n)) (z : Fin n) : Nat :=
  match l with
  | [] => 0
  | x :: l => (if Cross i A x then if z = own x then 1 else 0 else 0) + given i A own l z

theorem total_given (i : Fin n) (A : Fin n → Prop) (own : Fin n × Fin n → Fin n) : ∀ l, total (given i A own l) = crossing i A l
  | [] => total_zero
  | x :: l => by
      have h := total_given i A own l
      by_cases c : Cross i A x
      · have : given i A own (x :: l) = fun z => (if z = own x then 1 else 0) + given i A own l z := by funext z; simp only [given, c, ite_true]
        rw [this, total_add, total_one, cross_yes l c, ← h]
      · have : given i A own (x :: l) = fun z => given i A own l z := by funext z; simp only [given, c, ite_false, Nat.zero_add]
        rw [this, cross_no l c, ← h]

theorem given_pos {i : Fin n} {A : Fin n → Prop} {own : Fin n × Fin n → Fin n} {x : Fin n × Fin n} (c : Cross i A x) :
    ∀ {l}, x ∈ l → 1 ≤ given i A own l (own x)
  | y :: l, m => by
      rcases List.mem_cons.mp m with e | m
      · subst e; simp only [given, c, ite_true]; omega
      · have := given_pos (own := own) c m; simp only [given]; omega

open Classical in
noncomputable def mark (D : Fin n → Prop) (z : Fin n) : Nat := if D z then 1 else 0

theorem mark_yes {D : Fin n → Prop} {z : Fin n} (h : D z) : mark D z = 1 := by unfold mark; exact ite_eq_left h
theorem mark_no {D : Fin n → Prop} {z : Fin n} (h : ¬ D z) : mark D z = 0 := by unfold mark; exact ite_eq_right h

theorem count_inj : ∀ (m : Nat) (D : Fin n → Prop) (p : Nat → Fin n), (∀ j, j < m → D (p j)) → (∀ j k, j < k → k < m → p j ≠ p k) →
    m ≤ total (mark D)
  | 0, _, _, _, _ => Nat.zero_le _
  | m + 1, D, p, h, inj => by
      have h1 := count_inj m (fun z => D z ∧ z ≠ p m) p (fun j hj => ⟨h j (by omega), inj j m hj (by omega)⟩) fun j k a b => inj j k a (by omega)
      have h2 := total_le (f := fun z => mark (fun z => D z ∧ z ≠ p m) z + if z = p m then 1 else 0) (g := mark D) fun z => by
        by_cases e : z = p m
        · have a : mark (fun z => D z ∧ z ≠ p m) z = 0 := mark_no fun q => q.2 e
          have b : mark D z = 1 := mark_yes (e ▸ h m (by omega))
          rw [a, b, ite_eq_left e]; omega
        · by_cases d : D z
          · rw [mark_yes d, mark_yes ⟨d, e⟩, ite_eq_right e]; omega
          · rw [mark_no fun q => d q.1, ite_eq_right e]; omega
      rw [total_add, total_one] at h2
      exact Nat.le_trans (Nat.add_le_add_right h1 1) h2

/-- going round from x on undeleted labels, one can only be stopped by t+1 deleted labels in a row -/
theorem arc {t : Nat} {D A : Fin n → Prop} (go : ∀ u w, (u, w) ∈ circle t n → ¬ D u → ¬ D w → A u → A w) (x : Fin n) (m : Nat)
    (hx : ¬ D x) (ax : A x) (hy : ¬ D (step x m)) (ay : ¬ A (step x m)) : ∃ c, 1 ≤ c ∧ c + t < m ∧ ∀ j, j < t + 1 → D (step x (c + j)) := by
  refine Classical.byContradiction fun no => ay ?_
  have claim : ∀ b k, k < b → k ≤ m → ¬ D (step x k) → A (step x k) := by
    intro b
    induction b with
    | zero => intro k h; omega
    | succ b ih =>
      intro k hk km dk
      by_cases k0 : k = 0
      · subst k0; rw [step_zero]; exact ax
      · by_cases small : k ≤ t + 1
        · refine go _ _ (near t x (j := 0) (by omega) (by omega)) ?_ dk ?_ <;> rw [step_zero] <;> assumption
        · obtain ⟨j, hj, dj⟩ : ∃ j, j < t + 1 ∧ ¬ D (step x (k - (t + 1) + j)) := Classical.byContradiction fun h =>
            no ⟨k - (t + 1), by omega, by omega, fun j hj => Classical.byContradiction fun d => h ⟨j, hj, d⟩⟩
          exact go _ _ (near t x (by omega) (by omega)) dj dk (ih _ (by omega) (by omega) dj)
  exact claim (m + 1) m (by omega) (Nat.le_refl _) hy

open Classical in
theorem circle_strong {t : Nat} (h : 2 * t + 3 ≤ n) : Strong t (circle t n) := by
  intro i A ⟨a, ai, ha⟩ ⟨b, bi, hb⟩
  by_cases full : ∀ x y, x ≠ i → y ≠ i → A x → ¬ A y → (x, y) ∈ circle t n ∨ (y, x) ∈ circle t n
  · -- every pair across is asked: a with the other side, b with this side
    let own : Fin n × Fin n → Fin n := fun e => if e.1 = a then e.2 else if e.2 = a then e.1 else if e.1 = b then e.2 else e.1
    have ab : a ≠ b := fun e => hb (e ▸ ha)
    have each : ∀ z, 1 ≤ (given i A own (circle t n) z + if z = i then 1 else 0) + if z = a then 1 else 0 := by
      intro z
      by_cases zi : z = i
      · simp only [zi, ite_true]; omega
      · by_cases za : z = a
        · simp only [za, ite_true]; omega
        · suffices 1 ≤ given i A own (circle t n) z by omega
          by_cases hz : A z
          · have zb : z ≠ b := fun e => hb (e ▸ hz)
            rcases full z b zi bi hz hb with m | m
            · have o : own (z, b) = z := by simp only [own, za, Ne.symm ab, zb, ite_false]
              have := given_pos (own := own) (i := i) (A := A) ⟨zi, bi, fun _ => hb, fun _ => hz⟩ m; rwa [o] at this
            · have o : own (b, z) = z := by simp only [own, za, Ne.symm ab, ite_false, ite_true]
              have := given_pos (own := own) (i := i) (A := A) ⟨bi, zi, fun q => (hb q).elim, fun q => (q hz).elim⟩ m; rwa [o] at this
          · rcases full a z ai zi ha hz with m | m
            · have o : own (a, z) = z := by simp only [own, ite_true]
              have := given_pos (own := own) (i := i) (A := A) ⟨ai, zi, fun _ => hz, fun _ => ha⟩ m; rwa [o] at this
            · have o : own (z, a) = z := by simp only [own, za, ite_false, ite_true]
              have := given_pos (own := own) (i := i) (A := A) ⟨zi, ai, fun q => (hz q).elim, fun q => (q ha).elim⟩ m; rwa [o] at this
    have := total_le each
    rw [total_const, total_add, total_add, total_one, total_one] at this
    have e := total_given i A own (circle t n)
    omega
  · -- x and y on different sides are not asked together: take an end other than x, y from every crossing question
    refine Classical.byContradiction fun few => full fun x y xi yi hx hy => Classical.byContradiction fun nm => ?_
    let own : Fin n × Fin n → Fin n := fun e => if e.1 = x ∨ e.1 = y then e.2 else e.1
    let D : Fin n → Prop := fun z => z = i ∨ ∃ e, e ∈ circle t n ∧ Cross i A e ∧ own e = z
    have few' : total (mark D) ≤ 2 * t + 1 := by
      have h1 := total_le (f := mark D) (g := fun z => given i A own (circle t n) z + if z = i then 1 else 0) fun z => by
        by_cases dz : D z
        · rw [mark_yes dz]
          rcases dz with e | ⟨e, m, c, o⟩
          · rw [ite_eq_left e]; omega
          · have := given_pos (own := own) c m; rw [o] at this; omega
        · rw [mark_no dz]; omega
      rw [total_add, total_one] at h1
      have e := total_given i A own (circle t n)
      omega
    have dx : ¬ D x := by
      rintro (e | ⟨⟨u, v⟩, m, ⟨c1, c2, c3⟩, o⟩)
      · exact xi e
      · simp only [own] at o c3
        by_cases ux : u = x
        · simp only [ux, true_or, ite_true] at o; subst ux; subst o; exact c3.mp hx hx
        · by_cases uy : u = y
          · simp only [uy, or_true, ite_true] at o; subst uy; subst o; exact nm (.inr m)
          · simp only [ux, uy, or_self, ite_false] at o
    have dy : ¬ D y := by
      rintro (e | ⟨⟨u, v⟩, m, ⟨c1, c2, c3⟩, o⟩)
      · exact yi e
      · simp only [own] at o c3
        by_cases ux : u = x
        · simp only [ux, true_or, ite_true] at o; subst ux; subst o; exact nm (.inl m)
        · by_cases uy : u = y
          · simp only [uy, or_true, ite_true] at o; subst uy; subst o; exact hy (c3.mpr hy)
          · simp only [ux, uy, or_self, ite_false] at o
    have go : ∀ u w, (u, w) ∈ circle t n → ¬ D u → ¬ D w → (A u ↔ A w) := by
      intro u w m du dw
      refine Classical.byContradiction fun ne => ?_
      have c : Cross i A (u, w) := ⟨fun e => du (.inl e), fun e => dw (.inl e), by
        simp only; by_cases p : A u <;> by_cases q : A w <;> simp only [p, q, not_true_eq_false, not_false_eq_true, iff_self, iff_false, iff_true, false_iff, true_iff] at ne ⊢⟩
      have o : own (u, w) = u ∨ own (u, w) = w := by simp only [own]; split <;> simp
      rcases o with o | o
      · exact du (.inr ⟨_, m, c, o⟩)
      · exact dw (.inr ⟨_, m, c, o⟩)
    obtain ⟨m, m0, mn, ey, ex⟩ := step_to x y fun e => hy (e ▸ hx)
    obtain ⟨c, c1, c2, c3⟩ := arc (D := D) (A := A) (fun u w q du dw => (go u w q du dw).mp) x m dx hx (ey ▸ dy) (ey ▸ hy)
    obtain ⟨d, d1, d2, d3⟩ := arc (D := D) (A := fun z => ¬ A z) (fun u w q du dw nu aw => nu ((go u w q du dw).mpr aw)) y (n - m) dy hy (ex ▸ dx) (fun q => q (ex ▸ hx))
    have := count_inj (2 * t + 2) D (fun j => if j < t + 1 then step x (c + j) else step x (m + (d + (j - (t + 1))))) (fun j hj => by
      by_cases q : j < t + 1
      · simp only [q, ite_true]; exact c3 j q
      · simp only [q, ite_false]; rw [← step_step, ← ey]; exact d3 _ (by omega)) fun j k jk km e => by
      by_cases q : j < t + 1 <;> by_cases q' : k < t + 1 <;> simp only [q, q', ite_true, ite_false] at e <;>
        have := step_inj (by omega) (by omega) e <;> omega
    omega

theorem price_reached : PriceReached := fun n t h => ⟨circle t n, circle_proper h, circle_simple h, circle_length t n, circle_strong h⟩

/-! ## Added after the statements were fixed: with no wrong reply this is the panel of the first part, and the price in one sentence -/

theorem cross_none {i : Fin n} {A : Fin n → Prop} : ∀ {l : List (Fin n × Fin n)}, crossing i A l = 0 → ∀ x ∈ l, ¬ Cross i A x
  | y :: l, h, x, m => by
      by_cases c : Cross i A y
      · rw [cross_yes l c] at h; omega
      · rw [cross_no l c] at h
        rcases List.mem_cons.mp m with e | m
        · exact e ▸ c
        · exact cross_none h x m

theorem strong_zero (l : List (Fin n × Fin n)) : Strong 0 l ↔ Good fun a b => (a, b) ∈ l := by
  constructor
  · intro s i a b ai bi
    refine Classical.byContradiction fun nj => ?_
    have h := s i (fun k => Joined (fun u v => u ≠ i ∧ v ≠ i ∧ ((u, v) ∈ l ∨ (v, u) ∈ l)) a k) ⟨a, ai, .refl a⟩ ⟨b, bi, nj⟩
    have z : crossing i (fun k => Joined (fun u v => u ≠ i ∧ v ≠ i ∧ ((u, v) ∈ l ∨ (v, u) ∈ l)) a k) l = 0 := crossing_zero fun x m c => by
      obtain ⟨c1, c2, c3⟩ := c
      by_cases j : Joined (fun u v => u ≠ i ∧ v ≠ i ∧ ((u, v) ∈ l ∨ (v, u) ∈ l)) a x.1
      · exact c3.mp j (j.trans (.step ⟨c1, c2, .inl m⟩ (.refl _)))
      · exact j (c3.mpr fun j' => j (j'.trans (.step ⟨c2, c1, .inr m⟩ (.refl _))))
    omega
  · intro g i A ⟨a, ai, ha⟩ ⟨b, bi, hb⟩
    refine Classical.byContradiction fun few => ?_
    have none := cross_none (show crossing i A l = 0 by omega)
    have stay : ∀ {u v}, Joined (fun u v => u ≠ i ∧ v ≠ i ∧ ((u, v) ∈ l ∨ (v, u) ∈ l)) u v → A u → A v := by
      intro u v w
      induction w with
      | refl u => exact id
      | step e _ ih =>
        obtain ⟨e1, e2, e3⟩ := e
        intro hu; refine ih (Classical.byContradiction fun hv => ?_)
        rcases e3 with e3 | e3
        · exact none _ e3 ⟨e1, e2, fun _ => hv, fun _ => hu⟩
        · exact none _ e3 ⟨e2, e1, fun h => (hv h).elim, fun h => (h hu).elim⟩
    exact hb (stay (g i a b ai bi) ha)

/-- the least number of questions fixed in advance that stands t wrong replies is n(t+1), for the walk and for the bare verdict -/
theorem price (K : Type) [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K] (n t : Nat) (h : 2 * t + 3 ≤ n) :
    (∃ l : List (Fin n × Fin n), Proper l ∧ Simple l ∧ l.length = n * (t + 1) ∧ Repairs K t l) ∧
    ∀ l : List (Fin n × Fin n), Proper l → Settles K t l → n * (t + 1) ≤ l.length := by
  obtain ⟨l, p, s, e, st⟩ := price_reached n t h
  exact ⟨⟨l, p, s, e, strong_repairs (by omega) st⟩, fun l p s => price_at_least n t l (by omega) p (settles_strong (K := K) (by omega) p s)⟩

end AxiomVoltage
