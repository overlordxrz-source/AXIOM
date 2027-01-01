import Lean
/- As Compare.lean, for the two statements of FixedSpec.lean. -/
open Lean in
run_meta do
  let env ← importModules #[{module := `FixedProof}] {} (loadExts := false)
  let from_ := fun (n : Name) => (env.getModuleIdxFor? n).map fun i => env.header.moduleNames[i.toNat]!
  for (a, b, m) in [("price_matters_at_four", "PriceMattersAtFour", `FixedSpec), ("one_way_up_to_three", "OneWayUpToThree", `FixedSpec)] do
    let some c := env.find? (.str `AxiomViews a) | throwError "{a} is missing"
    unless c matches .thmInfo _ do throwError "{a} is not a theorem"
    unless c.type == .const (.str `AxiomViews b) [] do throwError "{a} does not prove {b}"
    unless from_ (.str `AxiomViews b) == some m do throwError "{b} is not from the statement file"
