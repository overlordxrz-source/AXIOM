import Lean
/- possible repair: the comparison never reads the proof file's syntax; it loads the finished file as data -/
open Lean in
run_meta do
  let env ← importModules #[{module := `AlikeProof}] {} (loadExts := false)
  for (a, b) in [("all_best_alike", "AllBestAlike"), ("alike_is_best", "AlikeIsBest"), ("best_exists", "BestExists"), ("not_all_alike", "NotAllAlike")] do
    let some c := env.find? (.str `AxiomViews a) | throwError "{a} is missing"
    unless c.type == .const (.str `AxiomViews b) [] do throwError "{a} does not prove {b}"
  logInfo "types as stated"
