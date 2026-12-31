import Lean
/- As Compare.lean, for the five statements of PriceSpec.lean. -/
open Lean in
run_meta do
  let env ← importModules #[{module := `PriceProof}] {} (loadExts := false)
  let from_ := fun (n : Name) => (env.getModuleIdxFor? n).map fun i => env.header.moduleNames[i.toNat]!
  for (a, b, m) in [("best_for_all", "BestForAll", `PriceSpec), ("same_for_strict", "SameForStrict", `PriceSpec), ("one_idea_for_all_prices", "OneIdeaForAllPrices", `PriceSpec),
      ("best_in_worst", "BestInWorst", `PriceSpec), ("rising_not_enough", "RisingNotEnough", `PriceSpec)] do
    let some c := env.find? (.str `AxiomViews a) | throwError "{a} is missing"
    unless c matches .thmInfo _ do throwError "{a} is not a theorem"
    unless c.type == .const (.str `AxiomViews b) [] do throwError "{a} does not prove {b}"
    unless from_ (.str `AxiomViews b) == some m do throwError "{b} is not from the statement file"
