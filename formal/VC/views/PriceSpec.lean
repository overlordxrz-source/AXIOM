import AlikeSpec
/- PRICERULE (1 January 2027): does the best representation change with the price? Statements fixed before any proof. Std only. -/
namespace AxiomViews

/-- a price rule: phi d is what a world costs in which d questions are asked. Rising: one more question never costs less. Strict: it always costs more. -/
def Rising (phi : Nat → Nat) : Prop := ∀ d, phi d ≤ phi (d + 1)
def Strict (phi : Nat → Nat) : Prop := ∀ d, phi d < phi (d + 1)

/-- as CanDo, Least and Best, with the price phi in place of the number of questions -/
def CanDoAt {n : Nat} (phi : Nat → Nat) (f : World n → Bool) (P : Nat) : Prop :=
  ∃ (s : Renaming n) (t : Tree n), (∀ w, t.result w = f (s.to w)) ∧ total n (fun w => phi (t.asked w)) = P
def LeastAt {n : Nat} (phi : Nat → Nat) (f : World n → Bool) (P : Nat) : Prop := CanDoAt phi f P ∧ ∀ Q, CanDoAt phi f Q → P ≤ Q
def BestAt {n : Nat} (phi : Nat → Nat) (f : World n → Bool) (s : Renaming n) : Prop :=
  ∃ t : Tree n, (∀ w, t.result w = f (s.to w)) ∧ LeastAt phi f (total n fun w => phi (t.asked w))

/-- what is cheapest on average is cheapest for every rising price -/
def BestForAll : Prop := ∀ (n : Nat) (phi : Nat → Nat) (f : World n → Bool) (s : Renaming n), Rising phi → Best f s → BestAt phi f s

/-- for every strict price the cheapest representations are exactly those that are cheapest on average -/
def SameForStrict : Prop := ∀ (n : Nat) (phi : Nat → Nat) (f : World n → Bool) (s : Renaming n), Strict phi → (BestAt phi f s ↔ Best f s)

/-- so two people with different strict prices still have the same idea -/
def OneIdeaForAllPrices : Prop := ∀ (n : Nat) (phi psi : Nat → Nat) (f : World n → Bool) (s r : Renaming n), Strict phi → Strict psi →
  BestAt phi f s → BestAt psi f r → SameIdea f s r

/-- and it is best in the worst world too: if some way in some representation never asks more than K questions, then one in s does not either -/
def BestInWorst : Prop := ∀ (n K : Nat) (f : World n → Bool) (s : Renaming n), Best f s →
  (∃ (r : Renaming n) (u : Tree n), (∀ w, u.result w = f (r.to w)) ∧ ∀ w, u.asked w ≤ K) → ∃ t : Tree n, (∀ w, t.result w = f (s.to w)) ∧ ∀ w, t.asked w ≤ K

/-- strictness is needed: with a price that is only rising, a cheapest representation can be another idea -/
def RisingNotEnough : Prop := ∃ (n : Nat) (phi : Nat → Nat) (f : World n → Bool) (s r : Renaming n), Rising phi ∧ BestAt phi f s ∧ BestAt phi f r ∧ ¬ SameIdea f s r

end AxiomViews
