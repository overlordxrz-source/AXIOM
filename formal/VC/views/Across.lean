import AlikeProof
/- Proved by the reviewer of LEANALIKE, not among the statements fixed beforehand. -/
namespace AxiomViews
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
