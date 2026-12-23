/- Loop, version 3, room count. For each line "id <tab> theorem <tab> fact,fact,..." try to prove the theorem's statement again with a small engine that may use ONLY the listed facts.
   No default simp set, no annotated facts. Engines: simp (simp_all only), elim (solve_by_elim), grind (grind only). Prints id, engine, 1/0, milliseconds. -/
import Init
import Std
import Lean
open Lean Meta Elab Term
def names (fs : List String) : String := ", ".intercalate (fs.map fun f => "_root_." ++ f)
def engines (fs : List String) (ord : List String) : List (String × String) :=
  let l := names fs; let o := names ord
  [("simp", if fs.isEmpty then "simp_all only" else s!"simp_all only [{l}]"),
   ("elim", if fs.isEmpty then "solve_by_elim" else s!"solve_by_elim [{o}]"),
   ("grind", if fs.isEmpty then "grind only" else s!"grind only [{l}]")]
def attempt (type : Expr) (src : String) : TermElabM Bool := do
  let env ← getEnv
  match Parser.runParserCategory env `tactic s!"(intros; {src})" with
  | .error _ => return false
  | .ok stx =>
    let s ← saveState
    try
      let r ← withCurrHeartbeats <| withReducible <| withDefault do
        let m ← mkFreshExprMVar type
        let (gs, _) ← Elab.runTactic m.mvarId! stx
        return gs.isEmpty && !(← instantiateMVars m).hasSorry
      s.restore; return r
    catch _ => s.restore; return false
unsafe def main (args : List String) : IO Unit := do
  enableInitializersExecution; initSearchPath (← findSysroot)
  let env ← importModules #[{module := `Init}, {module := `Std}, {module := `Lean}] {} (level := .private) (loadExts := true)
  let which := (args.getD 2 "simp,elim,grind").splitOn ","
  let out ← IO.FS.Handle.mk (args.getD 1 "out") .write
  for ln in (← IO.FS.lines (args.getD 0 "in")) do
    let p := ln.splitOn "\t"
    let ty? := (env.find? (p.getD 1 "").toName).map (fun (c : ConstantInfo) => c.type)
    if ty?.isNone then continue
    let ty := ty?.get!
    let fs := (p.getD 2 "").splitOn "," |>.filter (· ≠ "")
    for (e, src) in engines fs fs do
      if which.contains e then
        let t0 ← IO.monoMsNow
        let ctx : Core.Context := { fileName := "x", fileMap := default, options := ({} : Options), maxRecDepth := 1000, maxHeartbeats := 20000 * 1000 }
        let r ← (try let (b, _) ← (((attempt ty src).run' {} {}).run' {} {}).toIO ctx { env := env }; pure b catch _ => pure false)
        out.putStrLn s!"{p.getD 0 ""}\t{e}\t{if r then 1 else 0}\t{(← IO.monoMsNow) - t0}"; out.flush
