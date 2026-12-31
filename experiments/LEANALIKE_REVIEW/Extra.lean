import AlikeProof
/- Reviewer: are the refused versions false? And a stronger statement the proof already gives. -/
namespace AxiomViews
def same2 (n) : Renaming n := ⟨id, id, fun _ => rfl, fun _ => rfl⟩
theorem best_const (n) (s : Renaming n) : Best (fun _ => false) s :=
  ⟨.say false, fun _ => rfl, by
    have : total n (Tree.asked (.say false : Tree n)) = 0 := by
      show total n (fun _ => 0) = 0
      simp [total_const]
    rw [this]; exact constants_free n _ (.inl (by rw [count_const]; simp))⟩
/-- "alike without renaming any world" is false -/
theorem w1 : ¬ ∀ (n : Nat) (f : World n → Bool) (s r : Renaming n), Best f s → Best f r →
    ∃ (p : Turn n) (q : Renaming n), (∀ w, f (q.to w) = f w ∧ q.to w = w) ∧ ∀ w, r.to (p.act w) = q.to (s.to w) := by
  intro H
  obtain ⟨p, q, hq, h⟩ := H 2 (fun _ => false) (same2 2) mixed (best_const _ _) (best_const _ _)
  have k : ∀ w : World 2, xor (p.act w 0) (p.act w 1) = w 0 := fun w => by
    have := congrFun ((h w).trans (hq _).2) 0; simpa [mixed, same2] using this
  have ne : p.order 0 ≠ p.order 1 := fun e => by have := congrArg p.back e; rw [p.back_order, p.back_order] at this; exact absurd this (by decide)
  have a := k fun _ => false; have b := k fun i => decide (i = 1)
  simp only [Turn.act] at a b
  have : (p.order 0 = 0 ∧ p.order 1 = 1) ∨ (p.order 0 = 1 ∧ p.order 1 = 0) := by omega
  rcases this with ⟨x, y⟩ | ⟨x, y⟩ <;> simp [x, y] at a b <;> cases c : p.flip 0 <;> cases d : p.flip 1 <;> simp_all
def no1 : Renaming 1 := ⟨fun w i => !w i, fun w i => !w i, fun w => by simp, fun w => by simp⟩
/-- "yes and no of a thing may not be swapped": false (all_best_alike with flip-free turns) -/
theorem w2 : ¬ ∀ (n : Nat) (f : World n → Bool) (s r : Renaming n), Best f s → Best f r →
    ∃ (p : Turn n) (q : Renaming n), (∀ w, f (q.to w) = f w) ∧ ∀ w, r.to (fun i => w (p.order i)) = q.to (s.to w) := by
  intro H
  have P : Least (n := 1) (fun w => w 0) 2 := price_formula 1 0 _ (by decide) (by decide) (by decide) (by decide)
  obtain ⟨p, q, hq, h⟩ := H 1 (fun w => w 0) (same2 1) no1
    ⟨.ask 0 (.say false) (.say true), fun w => by cases h : w 0 <;> simp [Tree.result, same2, h], P⟩
    ⟨.ask 0 (.say true) (.say false), fun w => by cases h : w 0 <;> simp [Tree.result, no1, h], P⟩
  have a := congrFun (h fun _ => false) 0; have b := hq (fun _ => false)
  simp [no1, same2] at a b; simp_all
/-- "only one of the two is cheapest" is false -/
theorem w3 : ¬ ∀ (n : Nat) (f : World n → Bool) (s r : Renaming n), Best f s → Best f s → SameIdea f s r := by
  intro H; obtain ⟨n, f, s, r, b, no⟩ := not_all_alike; exact no (H n f s r b b)
/-- "alike to anything is best" is false -/
theorem w4 : ¬ ∀ (n : Nat) (f : World n → Bool) (s r : Renaming n), SameIdea f s s → SameIdea f s r → Best f r := by
  intro H; obtain ⟨n, f, s, r, b, no⟩ := not_all_alike
  have e : SameIdea f r r := idea_of_look (Turn.same n) fun w => by rw [act_same]
  exact no (all_best_alike n f s r b (H n f r r e e))
/-- stronger, and what "the build plays no part" needs: ACROSS questions with equally many yes worlds the best looks are one -/
theorem across (n) (f g : World n → Bool) (s r : Renaming n) (e : count f = count g) (hs : Best f s) (hr : Best g r) :
    ∃ p : Turn n, ∀ w, g (r.to (p.act w)) = f (s.to w) := by
  obtain ⟨t, ht, lt⟩ := hs; obtain ⟨u, hu, lu⟩ := hr
  have ct : count t.result = count f := by rw [funext ht, count_rename]
  have cu : count u.result = count g := by rw [funext hu, count_rename]
  by_cases z : count f = 0
  · exact ⟨Turn.same n, fun w => by rw [count_zero (f := f) z, count_zero (f := g) (e ▸ z)]⟩
  by_cases o : count f = 2 ^ n
  · exact ⟨Turn.same n, fun w => by rw [count_full (f := f) o, count_full (f := g) (e ▸ o)]⟩
  have := count_not f
  obtain ⟨v, a, b⟩ := exact_power (count f) (by omega)
  have P := price_formula n v f (by omega) (by omega) a b
  have Q := (only_count_matters n _ f g e).1 P
  have k : 2 ^ (v + 1) ≤ 2 ^ (n + 1) := by have := Nat.le_of_dvd (by omega) a; rw [Nat.pow_succ, Nat.pow_succ]; omega
  have e1 := least_one lt P; have e2 := least_one lu Q
  obtain ⟨p, hp⟩ := one_look n v t u (by omega) (by omega) (by omega) (ct ▸ b) (by omega) (by omega)
  exact ⟨p, fun w => by rw [← hu, hp, ht]⟩
end AxiomViews
#print axioms AxiomViews.w1
#print axioms AxiomViews.w2
#print axioms AxiomViews.w3
#print axioms AxiomViews.w4
#print axioms AxiomViews.across
