import Spec
open Lean.Grind
namespace AxiomVC

theorem linear_criterion : LinearCriterion := by
  intro K S inst A B reg
  constructor
  · rintro ⟨c,d,h,ok⟩ cover
    obtain ⟨s,_,he⟩ := cover (-d) c (by grind)
    apply ok s
    grind
  · intro miss
    apply Classical.byContradiction
    intro bad
    apply miss
    intro u v huv
    apply Classical.byContradiction
    intro absent
    apply bad
    refine ⟨v,-u,by grind,?_⟩
    intro s hz
    exact absent ⟨s,reg s,by grind⟩

theorem quadratic_safety : QuadraticSafety := by
  intro K S inst A B law reg s
  exact law _ _ (reg s)

theorem derivatives89 : Derivatives89 := by
  intro K inst x y
  unfold A89 B89 F89 G89
  grind

theorem coverage89 : Coverage89 := by
  intro K inst two roots u v huv
  by_cases hv : v = 0
  · refine ⟨0, ?_, ?_⟩ <;> unfold A89 B89 <;> grind
  · let r := u * v⁻¹
    have hr : r*v = u := by
      have := Field.mul_inv_cancel hv
      unfold r
      grind
    obtain ⟨s,hs⟩ := roots r
    let t := (r+s)*(2:K)⁻¹
    have ht : 2*t = r+s := by
      have := Field.mul_inv_cancel two
      unfold t
      grind
    have he : 2*t*t-1 = r*(2*t) := by grind
    refine ⟨t, ?_, ?_⟩ <;> unfold A89 B89 <;> grind
end AxiomVC
