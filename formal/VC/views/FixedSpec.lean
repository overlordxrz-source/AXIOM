import PriceSpec
/- FIXEDPRICE (1 January 2027): no rewriting allowed. When does the best way to ask depend on the price? Statements fixed before any proof. Std only. -/
namespace AxiomViews

/-- t answers f in every world, and no other way that does so costs less under the price phi (added up over all worlds) -/
def BestWay {n : Nat} (phi : Nat → Nat) (f : World n → Bool) (t : Tree n) : Prop :=
  (∀ w, t.result w = f w) ∧ ∀ u : Tree n, (∀ w, u.result w = f w) → total n (fun w => phi (t.asked w)) ≤ total n (fun w => phi (u.asked w))

/-- four things: for some question two strictly rising prices have no best way in common -/
def PriceMattersAtFour : Prop := ∃ (f : World 4 → Bool) (phi psi : Nat → Nat), Strict phi ∧ Strict psi ∧ ¬ ∃ t : Tree 4, BestWay phi f t ∧ BestWay psi f t

/-- three things or fewer: for every question one way is best for every rising price -/
def OneWayUpToThree : Prop := ∀ (n : Nat), n ≤ 3 → ∀ f : World n → Bool, ∃ t : Tree n, ∀ phi, Rising phi → BestWay phi f t

end AxiomViews
