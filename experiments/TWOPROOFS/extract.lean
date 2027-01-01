/- TWOPROOFS extraction: every theorem of Init and Std with a number for its statement, the size of its proof and what the proof cites.
   Reads the installed toolchain only. After experiments/X18/extract.lean. Tab separated:
   position, module, name, made by Lean?, statement number, different sub-expressions in the proof, constants of the proof. -/
import Init
import Std
import Lean
open Lean Meta
partial def nodes (e : Expr) : StateM (Std.HashSet Expr) Unit := do
  if (← get).contains e then return
  modify (·.insert e)
  match e with
  | .app f a => nodes f; nodes a
  | .lam _ t b _ => nodes t; nodes b
  | .forallE _ t b _ => nodes t; nodes b
  | .letE _ t v b _ => nodes t; nodes v; nodes b
  | .mdata _ e => nodes e
  | .proj _ _ e => nodes e
  | _ => pure ()
partial def strip (e : Expr) : Expr := e.replace fun | .mdata _ b => some (strip b) | _ => none
def norm (e : Expr) : Expr :=
  let e := strip e
  let ps := (collectLevelParams {} e).params
  e.instantiateLevelParams ps.toList ((List.range ps.size).map fun i => .param (.num `u i))
unsafe def main (args : List String) : IO Unit := do
  unsafe enableInitializersExecution
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `Init}, {module := `Std}] {} (level := .private) (loadExts := true)
  let h ← IO.FS.Handle.mk (args.head!) .write
  let all : Array (Name × TheoremVal) := env.constants.fold (fun a k c => match c with | .thmInfo t => a.push (k, t) | _ => a) #[]
  let mut ids : Std.HashMap Expr Nat := {}
  let mut n := 0
  for (nm, t) in all do
    let some mi := env.getModuleIdxFor? nm | continue
    let line := match declRangeExt.find? (level := .server) env nm with | some r => r.range.pos.line | none => 0
    let ty := norm t.type
    let id := ids.getD ty ids.size
    ids := ids.insert ty id
    let ((), s) := (nodes t.value).run {}
    let pf := ",".intercalate (t.value.getUsedConstants.toList.map toString)
    h.putStrLn s!"{mi.toNat * 100000 + line}\t{env.header.moduleNames[mi.toNat]!}\t{nm}\t{nm.isInternalDetail}\t{id}\t{s.size}\t{pf}"
    n := n + 1
  IO.println s!"{n} theorems, {ids.size} statements"
