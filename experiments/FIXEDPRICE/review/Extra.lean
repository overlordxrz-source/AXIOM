import FixedProof
/- By the reviewer. Guards for FIXEDPRICE. Not part of the registered result. -/
namespace AxiomViews
open Fixed
theorem best_of_low {phi : Nat → Nat} (hr : Rising phi) (t : Tree 4) (ok : total 4 (fun w => if t.result w == odd4 w then 0 else 1) = 0)
    (h : total 4 (fun w => phi (t.asked w)) ≤ low phi odd4 4 nothing 0) : BestWay phi odd4 t :=
  ⟨fun w => by simpa using all_worlds (p := fun w => t.result w == odd4 w) ok w, fun u hu => Nat.le_trans h (low_total hr u hu 4)⟩
theorem rising_of {phi} (h : Strict phi) : Rising phi := fun d => Nat.le_of_lt (h d)
/-- each of the two prices HAS a best way: the "no best way in common" is not an empty set on one side -/
theorem squares_has : BestWay squares odd4 forSquares := best_of_low (rising_of squares_strict) _ (by decide +kernel) (by decide +kernel)
theorem early_has : BestWay early odd4 forEarly := best_of_low (rising_of early_strict) _ (by decide +kernel) (by decide +kernel)
/-- both of these ways are best for the plain average: the average price does not separate them -/
theorem both_best_on_average : BestWay id odd4 forSquares ∧ BestWay id odd4 forEarly :=
  ⟨best_of_low (fun d => Nat.le_succ d) _ (by decide +kernel) (by decide +kernel), best_of_low (fun d => Nat.le_succ d) _ (by decide +kernel) (by decide +kernel)⟩
/-- 1000 times the square root of d, rounded down, up to 4 questions -/
def root (d : Nat) : Nat := match d with | 0 => 0 | 1 => 1000 | 2 => 1414 | 3 => 1732 | d + 4 => 2000 + d
theorem root_strict : Strict root := by
  intro d; match d with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | d + 4 => show 2000 + d < 2000 + (d + 1); omega
/-- the contrived price is not needed: d^2 and (rounded) sqrt d do it -/
theorem root_has : BestWay root odd4 forEarly := best_of_low (rising_of root_strict) _ (by decide +kernel) (by decide +kernel)
theorem squares_root : ¬ ∃ t : Tree 4, BestWay squares odd4 t ∧ BestWay root odd4 t := by
  rintro ⟨t, ⟨ht, a⟩, ⟨_, b⟩⟩
  have a := a _ squares_has.1
  have b := b _ root_has.1
  have r : Rising fun d => 25 * squares d + root d := fun d => by have := rising_of squares_strict d; have := rising_of root_strict d; simp only; omega
  have l := low_total r t ht 4
  have e : total 4 (fun w => squares (forSquares.asked w)) = 152 := by decide +kernel
  have f : total 4 (fun w => root (forEarly.asked w)) = 27312 := by decide +kernel
  have g : 31112 < low (fun d => 25 * squares d + root d) odd4 4 nothing 0 := by decide +kernel
  have mul : total 4 (fun w => 25 * squares (t.asked w)) = 25 * total 4 (fun w => squares (t.asked w)) := by
    have : ∀ n (h : World n → Nat), total n (fun w => 25 * h w) = 25 * total n h := by
      intro n; induction n with
      | zero => intro h; rfl
      | succ n ih => intro h; simp only [total, ih]; omega
    exact this 4 _
  rw [total_add, mul] at l; omega
end AxiomViews
#print axioms AxiomViews.squares_has
#print axioms AxiomViews.early_has
#print axioms AxiomViews.both_best_on_average
#print axioms AxiomViews.squares_root
