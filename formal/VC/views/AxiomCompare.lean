import Lean
/- By the reviewer of PRICERULE: read the axioms from the finished proofs as data; do not trust text printed by a file that imports the proofs. -/
open Lean in
run_meta do
  let env ← importModules #[{module := `Audit}] {} (loadExts := false)
  for a in ["price_formula", "constants_free", "only_count_matters", "small_price", "odd_price", "all_best_alike", "alike_is_best", "best_exists", "not_all_alike", "across", "best_for_all", "same_for_strict", "one_idea_for_all_prices", "best_in_worst", "rising_not_enough", "best_for_any_price", "one_way", "price_matters_at_four", "one_way_up_to_three"] do
    let n : Name := .str `AxiomViews a
    unless (env.find? n).isSome do throwError "{a} is missing"
    let mut todo := #[n]; let mut seen : NameSet := {}; let mut bad : Array Name := #[]
    while !todo.isEmpty do
      let c := todo.back!; todo := todo.pop
      if seen.contains c then continue
      seen := seen.insert c
      let some i := env.find? c | throwError "{c} is missing"
      if i matches .axiomInfo _ then unless [`propext, `Classical.choice, `Quot.sound].contains c do bad := bad.push c
      todo := todo ++ i.type.getUsedConstants ++ (match i with | .thmInfo t => t.value.getUsedConstants | .defnInfo t => t.value.getUsedConstants | .opaqueInfo t => t.value.getUsedConstants | .inductInfo t => t.ctors.toArray | _ => #[])
    unless bad.isEmpty do throwError "{a} rests on {bad}"
