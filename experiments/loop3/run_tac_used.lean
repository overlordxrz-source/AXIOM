/- With a kernel check and the list of theorems each found proof uses. Runs one tactic per line on the statement of a theorem: id <tab> theorem <tab> tactic. Prints id, 1/0, milliseconds. Same limits as prove.lean. -/
import Init
import Std
import Lean
open Lean Meta Elab Term
def show' (k : String) (e : String) : IO Unit := do
  if (← IO.getEnv "SHOW").isSome then IO.println s!"{k} {(e.take 300).toString.replace "\n" " "}"
/-- constants of a proof, looking through the auxiliary lemmas made while proving (those the library does not contain) -/
partial def through (base env : Environment) (todo : List Name) (seen : NameSet) (out : List Name) : List Name :=
  match todo with
  | [] => out
  | c :: r => if seen.contains c then through base env r seen out
    else if base.contains c then through base env r (seen.insert c) (c :: out)
    else match env.find? c with
      | some ci => through base env ((match ci.value? (allowOpaque := true) with | some v => v.getUsedConstants.toList | none => []) ++ r) (seen.insert c) out
      | none => through base env r (seen.insert c) out
def posOf (env : Environment) (c : Name) : Option (Nat × Nat) := do
  let m ← env.getModuleIdxFor? c
  let l := match declRangeExt.find? (level := .server) env c with | some r => r.range.pos.line | none => 0
  return (m.toNat, l)
def attempt (base : Environment) (me : Name) (type : Expr) (src : String) (used : IO.Ref String) : TermElabM Nat := do
  match Parser.runParserCategory (← getEnv) `tactic src with
  | .error e => do show' "PARSE" e; return 2
  | .ok stx => do
    let s ← saveState
    try
      let r ← withDefault do
        let m ← mkFreshExprMVar type
        let (gs, _) ← Elab.runTactic m.mvarId! stx
        for msg in (← getThe Core.State).messages.toList do show' "LOG" (← msg.data.toString)
        let pf ← instantiateMVars m
        if gs.isEmpty && !pf.hasSorry then
          -- kernel check and the theorems the found proof really uses, looking through nothing
          let lvls := (collectLevelParams {} pf).params.toList ++ ((collectLevelParams {} type).params.toList)
          let ok ← (do let d := Declaration.thmDecl { name := `found_proof, levelParams := lvls.eraseDups, type := type, value := pf }
                       match (← getEnv).toKernelEnv.addDecl {} d with | .ok _ => pure "kernel" | .error _ => pure "KERNEL_REJECTS")
          let env' ← getEnv
          let all := (through base env' pf.getUsedConstants.toList {} []).filter fun c => !(type.getUsedConstants.contains c)
          let thms := all.filter fun c => match base.find? c with | some (.thmInfo _) => true | _ => false
          let late := all.filter fun c => match posOf base c, posOf base me with
            | some (m, l), some (m', l') => c == me || m > m' && (base.header.moduleNames[m]!.getRoot != `Lean) && !(base.header.moduleNames[m]!.toString.startsWith "Init.Grind") || m == m' && l ≥ l' && l != 0
            | _, _ => false
          used.set (ok ++ "\t" ++ ",".intercalate (thms.map toString) ++ "\t" ++ ",".intercalate (late.map toString))
        return gs.isEmpty && !pf.hasSorry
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
    let used ← IO.mkRef ""
    let r ← (try let (b, _) ← (((attempt env (p.getD 1 "").toName ty (p.getD 2 "") used).run' {} {}).run' {} {}).toIO ctx { env := env }; pure b catch e => do show' "OUT" e.toString; pure 0)
    out.putStrLn s!"{p.getD 0 ""}\t{r}\t{(← IO.monoMsNow) - t0}\t{← used.get}"; out.flush
