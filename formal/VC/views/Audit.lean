import Across
import PriceExtra
import FixedProof
/- Lean compares each theorem with its fixed statement, and tries the definitions on one small question. -/
namespace AxiomViews
example : PriceFormula := price_formula
example : ConstantsFree := constants_free
example : OnlyCountMatters := only_count_matters
/-- "the first, and one of the other two": 3 of 8 worlds -/
def small : World 3 → Bool := fun w => w 0 && (w 1 || w 2)
example : count small = 3 := by decide
/-- its least cost is 14 questions over the 8 worlds -/
theorem small_price : Least small 14 := price_formula 3 0 small (by decide) (by decide) (by decide) (by decide)
/-- as the things stand it can be done at that cost: ask 0, then 1, then 2 -/
example : total 3 (Tree.asked (.ask 0 (.say false) (.ask 1 (.ask 2 (.say false) (.say true)) (.say true)))) = 14 := by decide
/-- "is an odd number of three things true?": 4 of 8 worlds, one question in the best representation, three as the things stand -/
theorem odd_price : Least (n := 3) (fun w => (w 0 ^^ w 1) ^^ w 2) 8 := price_formula 3 2 _ (by decide) (by decide) (by decide) (by decide)
end AxiomViews
#print axioms AxiomViews.price_formula
#print axioms AxiomViews.constants_free
#print axioms AxiomViews.only_count_matters
#print axioms AxiomViews.small_price
#print axioms AxiomViews.odd_price
#print axioms AxiomViews.all_best_alike
#print axioms AxiomViews.alike_is_best
#print axioms AxiomViews.best_exists
#print axioms AxiomViews.not_all_alike
#print axioms AxiomViews.across
#print axioms AxiomViews.best_for_all
#print axioms AxiomViews.same_for_strict
#print axioms AxiomViews.one_idea_for_all_prices
#print axioms AxiomViews.best_in_worst
#print axioms AxiomViews.rising_not_enough
#print axioms AxiomViews.best_for_any_price
#print axioms AxiomViews.one_way
#print axioms AxiomViews.price_matters_at_four
#print axioms AxiomViews.one_way_up_to_three
