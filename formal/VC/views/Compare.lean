import Lean
/- The comparison that counts (after the review of LEANALIKE): it imports only Lean and loads the finished proofs as data, so no macro or notation in a proof file can
   change what it does. Types.lean and AlikeTypes.lean read the proof files first and could be disarmed. -/
open Lean in
run_meta do
  let env ← importModules #[{module := `AlikeProof}] {} (loadExts := false)
  let from_ := fun (n : Name) => (env.getModuleIdxFor? n).map fun i => env.header.moduleNames[i.toNat]!
  for (a, b, m) in [("price_formula", "PriceFormula", `Spec), ("constants_free", "ConstantsFree", `Spec), ("only_count_matters", "OnlyCountMatters", `Spec),
      ("all_best_alike", "AllBestAlike", `AlikeSpec), ("alike_is_best", "AlikeIsBest", `AlikeSpec), ("best_exists", "BestExists", `AlikeSpec), ("not_all_alike", "NotAllAlike", `AlikeSpec)] do
    let some c := env.find? (.str `AxiomViews a) | throwError "{a} is missing"
    unless c matches .thmInfo _ do throwError "{a} is not a theorem"
    unless c.type == .const (.str `AxiomViews b) [] do throwError "{a} does not prove {b}"
    unless from_ (.str `AxiomViews b) == some m do throwError "{b} is not from the statement file"
