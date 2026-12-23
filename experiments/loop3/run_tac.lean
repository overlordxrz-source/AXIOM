/- Runs one tactic per line on the statement of a theorem: id <tab> theorem <tab> tactic. Prints id, 1/0, milliseconds. Same limits as prove.lean. -/
import Init
import Std
import Lean
open Lean Meta Elab Term
def show' (k : String) (e : String) : IO Unit := do
  if (← IO.getEnv "SHOW").isSome then IO.println s!"{k} {(e.take 300).toString.replace "\n" " "}"
def attempt (type : Expr) (src : String) : TermElabM Nat := do
  match Parser.runParserCategory (← getEnv) `tactic src with
  | .error e => do show' "PARSE" e; return 2
  | .ok stx => do
    let s ← saveState
    try
      let r ← withDefault do
        let m ← mkFreshExprMVar type
        let (gs, _) ← Elab.runTactic m.mvarId! stx
        for msg in (← getThe Core.State).messages.toList do show' "LOG" (← msg.data.toString)
        return gs.isEmpty && !(← instantiateMVars m).hasSorry
      s.restore; return if r then 1 else 0
    catch e => do
      show' "ERR" (← e.toMessageData.toString); s.restore; return 0
unsafe def main (args : List String) : IO Unit := do
  enableInitializersExecution; initSearchPath (← findSysroot)
  let env ← importModules #[{module := `Init}, {module := `Std}, {module := `Lean}] {} (level := .private) (loadExts := true)
  let out ← IO.FS.Handle.mk (args.getD 1 "out") .write
  for ln in (← IO.FS.lines (args.getD 0 "in")) do
    let p := ln.splitOn "\t"
    let ty? := (env.find? (p.getD 1 "").toName).map (fun (c : ConstantInfo) => c.type)
    if ty?.isNone then continue
    let ty := ty?.get!; let t0 ← IO.monoMsNow
    let ctx : Core.Context := { fileName := "x", fileMap := default, options := Lean.Linter.linter.deprecated.set {} false, maxRecDepth := 1000, maxHeartbeats := 20000 * 1000 }
    let r ← (try let (b, _) ← (((attempt ty (p.getD 2 "")).run' {} {}).run' {} {}).toIO ctx { env := env }; pure b catch e => do show' "OUT" e.toString; pure 0)
    out.putStrLn s!"{p.getD 0 ""}\t{r}\t{(← IO.monoMsNow) - t0}"; out.flush
