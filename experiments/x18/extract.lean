/- X18 extraction: every theorem of the Lean core library (Init, Std) with the constants of its statement and of its proof.
   Reads the installed toolchain only. Output: one line per theorem, tab separated:
   module index, line, name, internal?, conclusion head, statement constants (with multiplicity), proof constants (distinct). -/
import Init
import Std
import Lean
open Lean Meta
partial def head : Expr → Name
  | .forallE _ _ b _ => head b
  | .mdata _ e => head e
  | e => match e.getAppFn with
    | .const n _ => n
    | _ => `_
partial def occ (e : Expr) : StateM (Std.HashMap Name Nat) Unit := do
  match e with
  | .const n _ => modify fun m => m.insert n (m.getD n 0 + 1)
  | .app f a => occ f; occ a
  | .lam _ t b _ => occ t; occ b
  | .forallE _ t b _ => occ t; occ b
  | .letE _ t v b _ => occ t; occ v; occ b
  | .mdata _ e => occ e
  | .proj _ _ e => occ e
  | _ => pure ()
unsafe def main (args : List String) : IO Unit := do
  unsafe enableInitializersExecution
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `Init}, {module := `Std}] {} (level := .private) (loadExts := true)
  let h ← IO.FS.Handle.mk (args.head!) .write
  let mut n := 0
  let all : Array (Name × ConstantInfo) := env.constants.fold (fun a k c => match c with | ConstantInfo.thmInfo _ => a.push (k, c) | _ => a) #[]
  for (nm, ci) in all do
    if let ConstantInfo.thmInfo t := ci then
      let some mi := env.getModuleIdxFor? nm | continue
      let line := match declRangeExt.find? (level := .server) env nm with | some r => r.range.pos.line | none => 0
      let ((), m) := (occ t.type).run {}
      let st := ",".intercalate (m.toList.map fun (a, k) => s!"{a}*{k}")
      let pf := ",".intercalate (t.value.getUsedConstants.toList.map toString)
      h.putStrLn s!"{mi.toNat}\t{env.header.moduleNames[mi.toNat]!}\t{line}\t{nm}\t{nm.isInternalDetail}\t{head t.type}\t{st}\t{pf}"
      n := n + 1
  IO.println s!"{n} theorems"
