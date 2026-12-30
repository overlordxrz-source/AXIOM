import Spec
namespace AxiomVC
abbrev Directions := {p : Rat × Rat // p.1 ≠ 0 ∨ p.2 ≠ 0}
def a (p : Directions) := p.val.1
def b (p : Directions) := p.val.2

theorem full : Covers a b := by
  intro u v h
  exact ⟨⟨(u,v),h⟩, h, by change u*v=v*u; grind⟩

theorem pointwise : ∀ p : Directions, ∃ c d : Rat, c*a p + d*b p ≠ 0 := by
  intro p
  have h : a p ≠ 0 ∨ b p ≠ 0 := p.property
  cases h with
  | inl ha => exact ⟨1,0,by grind⟩
  | inr hb => exact ⟨0,1,by grind⟩

theorem noUniform : ¬ SafeLinear a b := by
  rintro ⟨c,d,h,ok⟩
  let p : Directions := ⟨(-d,c),by change -d ≠ 0 ∨ c ≠ 0; grind⟩
  apply ok p
  change c * (-d) + d * c = 0
  grind

theorem twoAxes : SafeLinear (fun p : Bool => if p then (1:Rat) else 0)
    (fun p => if p then 0 else 1) := by
  exact ⟨1,1,by decide,by intro p; cases p <;> simp <;> grind⟩

theorem samples : A89 (0:Rat) 0 = -1 ∧ B89 (0:Rat) 0 = 0 ∧
    A89 (1:Rat) 0 = 0 ∧ B89 (1:Rat) 0 = 1 ∧
    F89 (1:Rat) 2 = 0 ∧ G89 (1:Rat) 2 = -6 := by unfold A89 B89 F89 G89; grind
end AxiomVC
