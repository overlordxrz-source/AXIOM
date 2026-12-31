import Lean
import Proof
/- Compares the finished constants, not text that a notation could bend (as in VOLTAGE; missing here until the review): each name is a theorem, its type is the
   very constant of the fixed statement, that constant comes from Spec, and only Lean's three standard axioms are used. -/
open Lean in
run_meta do
  let env ← getEnv
  let from_ := fun (n : Name) => (env.getModuleIdxFor? n).map fun i => env.header.moduleNames[i.toNat]!
  for (a, b) in [("price_formula", "PriceFormula"), ("constants_free", "ConstantsFree"), ("only_count_matters", "OnlyCountMatters")] do
    let some c := env.find? (.str `AxiomViews a) | throwError "{a} is missing"
    unless c matches .thmInfo _ do throwError "{a} is not a theorem"
    unless c.type == .const (.str `AxiomViews b) [] do throwError "{a} does not prove {b}"
    unless from_ (.str `AxiomViews b) == some `Spec do throwError "{b} is not from the statement file"
    for x in ← collectAxioms c.name do unless [`propext, `Classical.choice, `Quot.sound].contains x do throwError "{a} uses {x}"
