import Lean
import AlikeProof
/- As Types.lean, for the four statements of AlikeSpec.lean. -/
open Lean in
run_meta do
  let env ← getEnv
  let from_ := fun (n : Name) => (env.getModuleIdxFor? n).map fun i => env.header.moduleNames[i.toNat]!
  for (a, b) in [("all_best_alike", "AllBestAlike"), ("alike_is_best", "AlikeIsBest"), ("best_exists", "BestExists"), ("not_all_alike", "NotAllAlike")] do
    let some c := env.find? (.str `AxiomViews a) | throwError "{a} is missing"
    unless c matches .thmInfo _ do throwError "{a} is not a theorem"
    unless c.type == .const (.str `AxiomViews b) [] do throwError "{a} does not prove {b}"
    unless from_ (.str `AxiomViews b) == some `AlikeSpec do throwError "{b} is not from the statement file"
    for x in ← collectAxioms c.name do unless [`propext, `Classical.choice, `Quot.sound].contains x do throwError "{a} uses {x}"
