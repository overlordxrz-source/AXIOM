/- Read-only: writes for every theorem of Init and Std its module, name and abstract shape.
   Shape: logical words stay; every other constant becomes a numbered hole in order of first appearance; implicit and instance arguments are dropped, and what kind of thing a variable is. -/
import Init
import Std
import Lean
open Lean Meta
def keep : List Name := [``Eq, ``Iff, ``And, ``Or, ``Not, ``Ne, ``Exists, ``True, ``False, ``HEq, ``ite, ``dite]
abbrev St := StateM (Array Name × Nat)
def hole (n : Name) : St String := do
  let (a, k) ← get
  match a.idxOf? n with
  | some i => set (a, k+1); return s!"c{i}"
  | none => set (a.push n, k+1); return s!"c{a.size}"
/-- explicit positions of a constant -/
def expl (env : Environment) (n : Name) : Array Bool := Id.run do
  let some c := env.find? n | return #[]
  let mut t := c.type; let mut r := #[]
  repeat
    match t with
    | .forallE _ _ b bi => r := r.push (bi == .default); t := b
    | .mdata _ e => t := e
    | _ => break
  return r
/-- does this binder type state something (a proposition), or does it only say what kind of thing the variable is? -/
partial def states (env : Environment) (t : Expr) : Bool :=
  match t.consumeMData with
  | .forallE _ _ b _ => states env b
  | .app .. | .const .. =>
    match t.consumeMData.getAppFn with
    | .const n _ => Id.run do
      let some c := env.find? n | return false
      let mut u := c.type
      repeat
        match u with
        | .forallE _ _ b _ => u := b
        | .mdata _ e => u := e
        | _ => break
      return u == .sort .zero
    | .bvar _ => t.consumeMData.isApp
    | _ => false
  | _ => false
partial def sh (env : Environment) (e : Expr) : St String := do
  match e with
  | .mdata _ e => sh env e
  | .bvar i => return s!"b{i}"
  | .sort _ => return "S"
  | .lit _ => return "L"
  | .const n _ => modify (fun (a,k) => (a,k+1)); if keep.contains n then return n.toString else hole n
  | .app .. =>
    let f := e.getAppFn; let as := e.getAppArgs
    let ex := match f with | .const n _ => expl env n | _ => #[]
    let fs ← match f with | .const n _ => if keep.contains n then pure n.toString else hole n | _ => sh env f
    let mut o := fs
    for i in [0:as.size] do
      if ex.getD i true then o := o ++ " " ++ (← sh env as[i]!)
    return "(" ++ o ++ ")"
  | .lam _ _ b _ => return "(fun " ++ (← sh env b) ++ ")"
  | .forallE _ t b bi =>
    if bi == .instImplicit then return (← sh env b)
    else if !states env t then return (if bi == .default then "T>" else "") ++ (← sh env b)
    else if bi == .default || bi == .implicit then return "(" ++ (← sh env t) ++ ")>" ++ (← sh env b)
    else return "{}" ++ (← sh env b)
  | .proj _ i e => return s!"(p{i} " ++ (← sh env e) ++ ")"
  | .letE _ _ v b _ => return "(let " ++ (← sh env v) ++ " " ++ (← sh env b) ++ ")"
  | _ => return "?"
def target (t : Expr) : Name := Id.run do
  let mut t := t
  repeat
    match t with
    | .forallE _ _ b _ => t := b
    | .mdata _ e => t := e
    | _ => break
  return t.getAppFn.constName?.getD .anonymous
unsafe def main (args : List String) : IO Unit := do
  enableInitializersExecution
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `Init}, {module := `Std}] {} (loadExts := true)
  let h ← IO.FS.Handle.mk args.head! .write
  let mut n := 0
  for (m, d) in env.header.moduleNames.zip env.header.moduleData do
   for (nm, c) in d.constNames.zip d.constants do
    if nm.isInternal then continue
    match (c : ConstantInfo) with
    | .thmInfo i =>
      let (s, (a, k)) := (sh env i.type).run (#[], 0)
      let tg := target i.type
      h.putStrLn s!"T\t{m}\t{nm}\t{k}\t{a.size}\t{s}\t{if isClass env tg then tg.toString else "-"}"
      n := n + 1
    | .defnInfo _ =>
      let tg := target c.type
      if isClass env tg then h.putStrLn s!"I\t{m}\t{nm}\t0\t0\t-\t{tg}"
    | _ => pure ()
  IO.println s!"theorems written {n}"
