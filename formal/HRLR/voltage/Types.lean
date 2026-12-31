import Lean
import Repair
/- Compares the finished constants, not text that a notation could bend: each name is a theorem, its type is the very constant of the fixed statement, that constant
   comes from a statement file, and only Lean's three standard axioms are used. -/
open Lean in
run_meta do
  let env ← getEnv
  let from_ := fun (n : Name) => (env.getModuleIdxFor? n).map fun i => env.header.moduleNames[i.toNat]!
  for (a, b) in [("one_reply", "OneReply"), ("panel_determines", "PanelDetermines"), ("panel_decides", "PanelDecides"), ("network_is_balance", "NetworkIsBalance"), ("cycle_enough", "CycleEnough"), ("needs_n", "NeedsN"), ("repair_is_cut", "RepairIsCut"), ("settle_is_cut", "SettleIsCut"), ("price_at_least", "PriceAtLeast"), ("price_reached", "PriceReached"), ("too_small", "TooSmall"), ("repair_works", "RepairWorks"), ("verdict_works", "VerdictWorks"), ("repair_is_best", "RepairIsBest"), ("tries_at_most", "TriesAtMost")] do
    let some c := env.find? (.str `AxiomVoltage a) | throwError "{a} is missing"
    unless c matches .thmInfo _ do throwError "{a} is not a theorem"
    unless c.type == .const (.str `AxiomVoltage b) [] do throwError "{a} does not prove {b}"
    unless from_ (.str `AxiomVoltage b) == some `Spec || from_ (.str `AxiomVoltage b) == some `SpecErrors || from_ (.str `AxiomVoltage b) == some `SpecRepair do throwError "{b} is not from a statement file"
    for x in ← collectAxioms c.name do unless [`propext, `Classical.choice, `Quot.sound].contains x do throwError "{a} uses {x}"
