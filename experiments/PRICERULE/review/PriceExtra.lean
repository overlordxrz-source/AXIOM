import PriceProof
/- Reviewer of PRICERULE. Not among the fixed statements. Std only. -/
namespace AxiomViews
open Classical

/-! ### the first "wrong version" is TRUE: the price need not rise, since a way may ask a pointless question again -/
def Tree.pad {n} (b : Bool) : Nat → Tree (n + 1)
  | 0 => .say b
  | k + 1 => .ask 0 (Tree.pad b k) (Tree.pad b k)
theorem pad_result {n} (b k) (w : World (n + 1)) : (Tree.pad b k).result w = b := by
  induction k with
  | zero => rfl
  | succ k ih => simp [Tree.pad, Tree.result, ih]
theorem pad_asked {n} (b k) (w : World (n + 1)) : (Tree.pad b k).asked w = k := by
  induction k with
  | zero => rfl
  | succ k ih => simp [Tree.pad, Tree.asked, ih]; omega
def Tree.delay {n} (J : Nat → Nat) : Nat → Tree (n + 1) → Tree (n + 1)
  | d, .say b => Tree.pad b (J d - d)
  | d, .ask i no yes => .ask i (no.delay J (d + 1)) (yes.delay J (d + 1))
theorem delay_result {n} (J) (t : Tree (n + 1)) : ∀ d w, (t.delay J d).result w = t.result w := by
  induction t with
  | say b => intro d w; exact pad_result b _ w
  | ask i no yes hn hy => intro d w; simp [Tree.delay, Tree.result, hn, hy]
theorem delay_asked {n} (J : Nat → Nat) (hJ : ∀ d, d ≤ J d) (t : Tree (n + 1)) : ∀ d w, d + (t.delay J d).asked w = J (d + t.asked w) := by
  induction t with
  | say b => intro d w; have := hJ d; simp only [Tree.delay, pad_asked, Tree.asked, Nat.add_zero]; omega
  | ask i no yes hn hy =>
    intro d w; have a := hn (d + 1) w; have b := hy (d + 1) w; simp only [Tree.delay, Tree.asked]
    split
    · rw [show d + (1 + yes.asked w) = d + 1 + yes.asked w by omega]; omega
    · rw [show d + (1 + no.asked w) = d + 1 + no.asked w by omega]; omega
/-- a place from d on where phi is smallest -/
theorem dip (phi : Nat → Nat) (d) : ∃ j, d ≤ j ∧ ∀ k, d ≤ k → phi j ≤ phi k := by
  have main : ∀ m j, d ≤ j → phi j = m → ∃ j, d ≤ j ∧ ∀ k, d ≤ k → phi j ≤ phi k := by
    intro m; induction m using Nat.strongRecOn with
    | ind m ih =>
      intro j hj e
      by_cases h : ∀ k, d ≤ k → phi j ≤ phi k
      · exact ⟨j, hj, h⟩
      · have ⟨k, hk⟩ := Classical.not_forall.mp h
        have ⟨a, b⟩ := Classical.not_imp.mp hk
        exact ih (phi k) (by omega) k a rfl
  exact main _ d (Nat.le_refl _) rfl

theorem best_for_any_price : ∀ (n : Nat) (phi : Nat → Nat) (f : World n → Bool) (s : Renaming n), Best f s → BestAt phi f s
  | 0, phi, f, s, hs => by
    obtain ⟨t, ht, _⟩ := hs
    have z : ∀ (u : Tree 0) w, u.asked w = 0 := fun u w => by cases u with
      | say b => rfl
      | ask i _ _ => exact i.elim0
    refine ⟨t, ht, ⟨s, t, ht, rfl⟩, ?_⟩
    rintro Q ⟨r, u, _, rfl⟩; simp [z]
  | n + 1, phi, f, s, hs => by
    let J : Nat → Nat := fun d => (dip phi d).choose
    have hJ : ∀ d, d ≤ J d := fun d => (dip phi d).choose_spec.1
    have low : ∀ d k, d ≤ k → phi (J d) ≤ phi k := fun d => (dip phi d).choose_spec.2
    have hp : Rising fun d => phi (J d) := fun d => low d _ (Nat.le_trans (Nat.le_succ d) (hJ (d + 1)))
    obtain ⟨t, ht, l⟩ := best_for_all _ _ f s hp hs
    have e : ∀ w, (t.delay J 0).asked w = J (t.asked w) := fun w => by have := delay_asked J hJ t 0 w; simpa using this
    refine ⟨t.delay J 0, fun w => by rw [delay_result]; exact ht w, ?_⟩
    simp only [e]
    refine ⟨⟨s, t.delay J 0, fun w => by rw [delay_result]; exact ht w, by simp only [e]⟩, ?_⟩
    rintro Q ⟨r, u, hu, rfl⟩
    exact Nat.le_trans (l.2 _ ⟨r, u, hu, rfl⟩) (total_le fun w => low _ _ (Nat.le_refl _))

/-! ### the other three wrong versions are false -/
theorem free_all {n} (f : World n → Bool) (s : Renaming n) : BestAt (fun _ => 0) f s := by
  obtain ⟨t, ht⟩ := some_way n fun w => f (s.to w)
  exact ⟨t, ht, ⟨s, t, ht, rfl⟩, fun Q _ => by simp [total_const]⟩
theorem w2 : ¬ ∀ (n : Nat) (phi : Nat → Nat) (f : World n → Bool) (s : Renaming n), Rising phi → (BestAt phi f s ↔ Best f s) := fun h => by
  obtain ⟨n, f, s, r, hs, no⟩ := not_all_alike
  exact no (all_best_alike n f s r hs ((h n _ f r fun _ => Nat.le_refl _).1 (free_all f r)))
theorem w3 : ¬ ∀ (n : Nat) (phi psi : Nat → Nat) (f : World n → Bool) (s r : Renaming n), Strict phi → Rising psi → BestAt phi f s → BestAt psi f r → SameIdea f s r := fun h => by
  obtain ⟨n, f, s, r, hs, no⟩ := not_all_alike
  exact no (h n (fun d => d) _ f s r (fun d => Nat.lt_succ_self d) (fun _ => Nat.le_refl _) hs (free_all f r))
theorem w4 : ¬ ∀ (n K : Nat) (f : World n → Bool) (s : Renaming n), Best f s → (∃ (r : Renaming n) (u : Tree n), (∀ w, u.result w = f (r.to w)) ∧ ∀ w, u.asked w ≤ K) →
    ∃ t : Tree n, (∀ w, t.result w = f (s.to w)) ∧ ∀ w, t.asked w < K := fun h => by
  obtain ⟨s, hs⟩ := best_exists 0 fun _ => true
  obtain ⟨t, _, k⟩ := h 0 0 _ s hs ⟨s, .say true, fun _ => rfl, fun _ => Nat.le_refl _⟩
  exact absurd (k fun i => i.elim0) (Nat.not_lt_zero _)

/-! ### one and the same way: every way that is cheapest on average has, for every K, the fewest worlds with more than K questions -/
def over (K : Nat) : Nat → Nat := fun d => if d ≤ K then 0 else 1
theorem one_way {n} (f : World n → Bool) (s : Renaming n) (u : Tree n) (hu : ∀ w, u.result w = f (s.to w)) (lu : Least f (total n u.asked)) (K : Nat) :
    LeastAt (over K) f (u.price (over K)) := by
  obtain ⟨r, t, ht, l⟩ := champion f
  have h1 : Rising (over K) := fun d => by simp only [over]; split <;> split <;> omega
  have h2 : Rising fun d => d - over K d := fun d => by simp only [over]; split <;> split <;> omega
  have split : ∀ t : Tree n, total n t.asked = t.price (over K) + t.price fun d => d - over K d := fun t => by
    rw [Tree.price, Tree.price, ← total_add]; congr 1; funext w; simp only [over]; split <;> omega
  have a := (l _ h1).2 _ ⟨s, u, hu, rfl⟩
  have b := (l _ h2).2 _ ⟨s, u, hu, rfl⟩
  have c := lu.2 _ ⟨r, t, ht, rfl⟩
  rw [split, split] at c
  simp only [Tree.price] at *
  have e : total n (fun w => over K (u.asked w)) = total n (fun w => over K (t.asked w)) := by omega
  rw [e]; exact l _ h1
end AxiomViews
#print axioms AxiomViews.best_for_any_price
#print axioms AxiomViews.w2
#print axioms AxiomViews.w3
#print axioms AxiomViews.w4
#print axioms AxiomViews.one_way
