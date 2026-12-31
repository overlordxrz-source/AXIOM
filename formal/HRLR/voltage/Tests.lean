import Errors
/- By the independent reviewer of the part on wrong replies (REVIEW_VOLTAGE_LEAN_ERRORS.md), 31 December 2026, taken over: examples, four wrong versions proved false,
   the exact distance formula, and three labels with repeated questions. Not among the statements fixed beforehand. -/
set_option linter.all false
namespace AxiomVoltage
open Lean.Grind

-- panel 5,1
example : (circle 1 5 : List (Fin 5 × Fin 5)).length = 10 := circle_length 1 5
example : Strong 1 (circle 1 5) := circle_strong (by omega)
-- any single question removed: no longer strong, and repair fails
example (k : Nat) (hk : k < 10) : ¬ Strong 1 ((circle 1 5 : List (Fin 5 × Fin 5)).eraseIdx k) := fun s => by
  have p : Proper ((circle 1 5 : List (Fin 5 × Fin 5)).eraseIdx k) := fun x m => circle_proper (by omega) x (List.mem_of_mem_eraseIdx m)
  have h := price_at_least 5 1 _ (by omega) p s
  rw [List.length_eraseIdx, circle_length] at h
  split at h <;> omega
-- improper list: Repairs is empty, Strong false
example : Repairs Rat 0 [((0 : Fin 3), (0 : Fin 3))] ∧ ¬ Strong 0 [((0 : Fin 3), (0 : Fin 3))] := by
  constructor
  · intro P Q _ _ r h _
    have : ¬ Answer P 0 0 (r 0) := fun H => by have := H.one; have := H.zero; grind
    simp [misses, this] at h
  · intro s
    have := s 0 (· = 1) ⟨1, by decide, rfl⟩ ⟨2, by decide, by decide⟩
    simp [crossing] at this
-- wrong versions really false
example : ¬ ∀ n t : Nat, 2 * t + 2 ≤ n → ∃ l : List (Fin n × Fin n), Proper l ∧ Simple l ∧ l.length = n * (t + 1) ∧ Strong t l := fun h => by
  obtain ⟨l, p, s, _, st⟩ := h 4 1 (by omega)
  have := too_small 4 1 l (by omega) p s st; omega
example : ¬ ∀ (n t : Nat) (l : List (Fin n × Fin n)), 3 ≤ n → Proper l → Strong t l → n * (t + 1) + 1 ≤ l.length := fun h => by
  obtain ⟨l, p, _, e, st⟩ := price_reached 3 0 (by omega)
  have := h 3 0 l (by omega) p st; omega
-- one crossing fewer: with t = 0 the empty panel would do
example : ¬ (Repairs Rat 0 ([] : List (Fin 3 × Fin 3)) ↔ ∀ (i : Fin 3) (A : Fin 3 → Prop), (∃ a, a ≠ i ∧ A a) → (∃ b, b ≠ i ∧ ¬ A b) → 2 * 0 ≤ crossing i A []) := fun h => by
  have r := h.mpr fun _ _ _ _ => by omega
  have := (repair_is_cut Rat 3 0 [] (by omega) (fun x m => by cases m)).mp r 0 (· = 1) ⟨1, by decide, rfl⟩ ⟨2, by decide, by decide⟩
  simp [crossing] at this
-- no label taken away: the path 0-1-2 crosses every cut, yet does not repair
open Classical in
noncomputable def cr' {n : Nat} (A : Fin n → Prop) : List (Fin n × Fin n) → Nat
  | [] => 0
  | x :: l => (if (A x.1 ↔ ¬ A x.2) then 1 else 0) + cr' A l
def path : List (Fin 3 × Fin 3) := [(0,1),(1,2)]
example : (∀ (i : Fin 3) (A : Fin 3 → Prop), (∃ a, a ≠ i ∧ A a) → (∃ b, b ≠ i ∧ ¬ A b) → 2 * 0 + 1 ≤ cr' A path) ∧ ¬ Repairs Rat 0 path := by
  constructor
  · intro i A ⟨a, _, ha⟩ ⟨b, _, hb⟩
    refine Classical.byContradiction fun h => ?_
    have key : (A 0 ↔ A 1) ∧ (A 1 ↔ A 2) := by
      by_cases h0 : A 0 <;> by_cases h1 : A 1 <;> by_cases h2 : A 2 <;> simp_all [cr', path]
    have all : ∀ a b : Fin 3, A a → A b := by
      intro a b h
      have c : ∀ x : Fin 3, x = 0 ∨ x = 1 ∨ x = 2 := by decide
      rcases c a with e | e | e <;> rcases c b with f | f | f <;> subst e <;> subst f <;> grind
    exact hb (all a b ha)
  · intro r
    have := price_at_least 3 0 path (by omega) (by unfold Proper path; decide) ((repair_is_cut Rat 3 0 path (by omega) (by unfold Proper path; decide)).mp r)
    simp [path] at this
-- n = 3, copies allowed: 9 questions needed for t = 1, not 6
theorem tri : ∀ l : List (Fin 3 × Fin 3), crossing 0 (· = 1) l + crossing 1 (· = 0) l + crossing 2 (· = 0) l ≤ l.length
  | [] => by simp [crossing]
  | x :: l => by
    have := tri l
    have c : ∀ x : Fin 3, x = 0 ∨ x = 1 ∨ x = 2 := by decide
    obtain ⟨a, b⟩ := x
    rcases c a with e | e | e <;> rcases c b with f | f | f <;> subst e <;> subst f <;> simp [crossing] <;> omega
theorem small_price (t : Nat) (l : List (Fin 3 × Fin 3)) (s : Strong t l) : 3 * (2 * t + 1) ≤ l.length := by
  have := tri l
  have h0 := s 0 (· = 1) ⟨1, by decide, rfl⟩ ⟨2, by decide, by decide⟩
  have h1 := s 1 (· = 0) ⟨0, by decide, rfl⟩ ⟨2, by decide, by decide⟩
  have h2 := s 2 (· = 0) ⟨0, by decide, rfl⟩ ⟨1, by decide, by decide⟩
  omega
def tri3 : List (Fin 3 × Fin 3) := [(0,1),(1,2),(2,0),(0,1),(1,2),(2,0),(0,1),(1,2),(2,0)]
example : Strong 1 tri3 := by
  intro i A ⟨a, ai, ha⟩ ⟨b, bi, hb⟩
  have c : ∀ x : Fin 3, x = 0 ∨ x = 1 ∨ x = 2 := by decide
  rcases c i with g | g | g <;> rcases c a with e | e | e <;> rcases c b with f | f | f <;> subst g <;> subst e <;> subst f <;> simp_all [crossing, tri3]

-- circle 1 5, two concrete walks, one received table: 1 miss for P, 2 misses for Q
def P5 (i j : Fin 5) : Rat := if i = j then 0 else 1/4
def Q5 (i j : Fin 5) : Rat := if i = j then 0 else if i = 0 then (if j = 1 then 2/5 else 1/5) else 1/4
def pr (a b : Fin 5) (j : Fin 5) : Rat := if j = a then 1 else if j = b then 0 else 1/2
def q12 (j : Fin 5) : Rat := if j = 1 then 1 else if j = 2 then 0 else if j = 0 then 8/13 else 7/13
theorem pos_chain {R : Fin 5 → Fin 5 → Rat} (pos : ∀ j k, k ≠ j → 0 < R j k) (row : ∀ j, sum (R j) = 1) (hold : ∀ j, R j j = 0) : Chain R := chain_of_pos pos row hold
theorem CP : Chain P5 := pos_chain (by decide +kernel) (by decide +kernel) (by decide +kernel)
theorem CQ : Chain Q5 := pos_chain (by decide +kernel) (by decide +kernel) (by decide +kernel)
def L5 : List (Fin 5 × Fin 5) := circle 1 5
def rec5 (k : Nat) : Fin 5 → Rat := if k = 2 then q12 else match L5[k]? with | some x => pr x.1 x.2 | none => fun _ => 0
theorem L5e : L5 = [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (3, 0), (4, 0), (4, 1)] := by decide +kernel
theorem ansP (a b : Fin 5) (h : a ≠ b) : Answer P5 a b (pr a b) := by
  revert a b; intro a b h; exact ⟨by revert a b; decide +kernel, by revert a b; decide +kernel, by revert a b; decide +kernel⟩
theorem noP : ¬ Answer P5 1 2 q12 := fun H => by have := H.mean 0 (by decide) (by decide); revert this; decide +kernel
theorem yesQ : Answer Q5 1 2 q12 := ⟨by decide +kernel, by decide +kernel, by decide +kernel⟩
theorem ansQ : ∀ x ∈ [((0:Fin 5), (1:Fin 5)), (0, 2), (2, 3), (2, 4), (3, 4), (3, 0), (4, 0)], Answer Q5 x.1 x.2 (pr x.1 x.2) :=
  fun x m => ⟨by revert x; decide +kernel, by revert x; decide +kernel, by revert x; decide +kernel⟩
theorem noQ13 : ¬ Answer Q5 1 3 (pr 1 3) := fun H => by have := H.mean 0 (by decide) (by decide); revert this; decide +kernel
theorem noQ41 : ¬ Answer Q5 4 1 (pr 4 1) := fun H => by have := H.mean 0 (by decide) (by decide); revert this; decide +kernel
def R5 : Nat → Fin 5 → Rat := front (pr 0 1) <| front (pr 0 2) <| front q12 <| front (pr 1 3) <| front (pr 2 3) <| front (pr 2 4) <| front (pr 3 4) <| front (pr 3 0) <| front (pr 4 0) <| front (pr 4 1) fun _ _ => 0
theorem mP : misses P5 L5 R5 = 1 := by
  rw [L5e, R5]; simp [misses, front, noP, ansP]
theorem mQ : misses Q5 L5 R5 = 2 := by
  have q := ansQ; simp at q
  obtain ⟨a,b,c,d,e,f,g⟩ := q
  rw [L5e, R5]; simp [misses, front, yesQ, noQ13, noQ41, a,b,c,d,e,f,g]
theorem diff : P5 ≠ Q5 := fun e => by have := congrFun (congrFun e 0) 1; revert this; decide +kernel
example : ¬ Repairs Rat 2 L5 := fun h => diff (h P5 Q5 CP CQ R5 (by rw [mP]; omega) (by rw [mQ]; omega))
example : Repairs Rat 1 L5 := strong_repairs (by omega) (circle_strong (by omega))

section
variable {K : Type} [Field K] [LE K] [LT K] [Std.IsLinearOrder K] [Std.LawfulOrderLT K] [OrderedRing K]
/-- the note's distance formula for two different walks: d is at most every number of differing replies exactly if it is at most every cut -/
theorem distance {n : Nat} (hn : 3 ≤ n) {l : List (Fin n × Fin n)} (p : Proper l) (d : Nat) :
  ((∀ P Q : Fin n → Fin n → K, Chain P → Chain Q → P ≠ Q → ∀ r, misses P l r = 0 → d ≤ misses Q l r) ↔
     ∀ (i : Fin n) (A : Fin n → Prop), (∃ a, a ≠ i ∧ A a) → (∃ b, b ≠ i ∧ ¬ A b) → d ≤ crossing i A l) := by
  constructor
  · intro h i A ⟨a, ai, ha⟩ ⟨b, bi, hb⟩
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
    obtain ⟨r, r1, r2⟩ := split (even_chain (K := K) hn) CQ p (fun x m c => same x.1 x.2 (p x m) c) 0 (crossing i A l) (by omega)
    have := h _ Q (even_chain hn) CQ (fun e => nR (e ▸ even_represented hn)) r (by omega); omega
  · intro s P Q C D ne r hP
    refine Classical.byContradiction fun few => ne ?_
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
end

end AxiomVoltage
