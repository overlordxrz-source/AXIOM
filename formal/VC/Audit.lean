import Proof
import Examples
open Lean.Grind
namespace AxiomVC
example : LinearCriterion := linear_criterion
example : QuadraticSafety := quadratic_safety
example : Derivatives89 := derivatives89
example : Coverage89 := coverage89

theorem obstruction89 {K : Type} [Field K] (two : (2 : K) ≠ 0)
    (roots : ∀ r : K, ∃ s : K, s*s = r*r + 2) :
    ¬ SafeLinear (fun t : K => A89 t (-t)) (fun t => B89 t (-t)) := by
  have reg : Regular (fun t : K => A89 t (-t)) (fun t => B89 t (-t)) := by
    intro t
    unfold A89 B89
    grind
  intro safe
  exact (linear_criterion _ _ reg).mp safe (coverage89 two roots)

#print axioms linear_criterion
#print axioms quadratic_safety
#print axioms derivatives89
#print axioms coverage89
#print axioms obstruction89
#print axioms full
#print axioms pointwise
#print axioms noUniform
#print axioms twoAxes
#print axioms samples
end AxiomVC
