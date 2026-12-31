import Spec
/- BEST_VIEWS, Theorem 2, second half (1 January 2027): if every representation is allowed, all cheapest ones of a question are the same idea.
   The statement, fixed before any proof. Std only. -/
namespace AxiomViews

/-- the same things in another order, some of them with yes and no swapped: this changes no price, since each thing is still one question -/
structure Turn (n : Nat) where
  order : Fin n → Fin n
  back : Fin n → Fin n
  back_order : ∀ i, back (order i) = i
  order_back : ∀ i, order (back i) = i
  flip : Fin n → Bool

/-- the world after the turn: its thing i is thing (order i) of w, swapped if flip i -/
def Turn.act {n : Nat} (p : Turn n) (w : World n) : World n := fun i => xor (w (p.order i)) (p.flip i)

/-- s is a cheapest representation of f: some way answers f in it at the least price over all representations -/
def Best {n : Nat} (f : World n → Bool) (s : Renaming n) : Prop :=
  ∃ t : Tree n, (∀ w, t.result w = f (s.to w)) ∧ Least f (total n t.asked)

/-- s and r are the same idea for f: one becomes the other by turning the things and by renaming the worlds in a way that keeps every answer of f -/
def SameIdea {n : Nat} (f : World n → Bool) (s r : Renaming n) : Prop :=
  ∃ (p : Turn n) (q : Renaming n), (∀ w, f (q.to w) = f w) ∧ ∀ w, r.to (p.act w) = q.to (s.to w)

/-- D = 1: any two cheapest representations are the same idea -/
def AllBestAlike : Prop := ∀ (n : Nat) (f : World n → Bool) (s r : Renaming n), Best f s → Best f r → SameIdea f s r

/-- and every representation that is the same idea as a cheapest one is a cheapest one -/
def AlikeIsBest : Prop := ∀ (n : Nat) (f : World n → Bool) (s r : Renaming n), Best f s → SameIdea f s r → Best f r

/-- there is a cheapest one, so the two statements above are not about nothing -/
def BestExists : Prop := ∀ (n : Nat) (f : World n → Bool), ∃ s : Renaming n, Best f s

/-- not every representation is a cheapest one, so "alike" does not hold just because everything is alike -/
def NotAllAlike : Prop := ∃ (n : Nat) (f : World n → Bool) (s r : Renaming n), Best f s ∧ ¬ SameIdea f s r

end AxiomViews
