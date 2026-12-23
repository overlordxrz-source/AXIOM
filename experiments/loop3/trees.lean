/- Statements of all theorems of the core library as trees without supplied (implicit, instance) arguments, prefix notation, tab separated: name, tokens.
   Third column: for every equation, in the order of its token, the head of the type it is about. Tokens: A<k> application with k kept arguments (head first), C:<const>, V<i> variable numbered by first appearance, L lambda, P forall (type, body), N:<literal>, J projection, S sort. Instance binders and the types of variables that are used later are dropped; hypotheses stay. -/
import Init
import Std
import Lean
open Lean
structure St where
  out : Array String := #[]
  vars : Std.HashMap Nat Nat := {}
  eqs : Array String := #[]
def push (s : String) : StateM St Unit := modify fun t => { t with out := t.out.push s }
partial def binfos : Expr → List BinderInfo
  | .forallE _ _ b i => i :: binfos b
  | .mdata _ e => binfos e
  | _ => []
partial def go (env : Environment) (depth : Nat) (e : Expr) : StateM St Unit := do
  match e with
  | .mdata _ e => go env depth e
  | .const n _ => push s!"C:{n}"
  | .bvar i => do
    let lvl := depth - 1 - i; let st ← get
    match st.vars[lvl]? with
    | some k => push s!"V{k}"
    | none => let k := st.vars.size; modify (fun t => { t with vars := t.vars.insert lvl k }); push s!"V{k}"
  | .sort _ => push "S"
  | .lit (.natVal n) => push s!"N:{n}"
  | .lit (.strVal _) => push "N:str"
  | .proj _ i x => push s!"J{i}"; go env depth x
  | .lam _ _ b _ => push "L"; go env (depth + 1) b
  | .letE _ _ v b _ => push "T"; go env depth v; go env (depth + 1) b
  | .forallE _ t b i => if i.isInstImplicit || b.hasLooseBVar 0 then go env (depth + 1) b else push "P"; go env depth t; go env (depth + 1) b
  | .app .. => do
    let f := e.getAppFn; let as := e.getAppArgs
    let bi := match f with | .const n _ => (match env.find? n with | some c => binfos c.type | none => []) | _ => []
    let keep := (as.toList.zipIdx.filter fun (_, k) => (bi.getD k .default).isExplicit).map (·.1)
    if f.isConstOf ``Eq then modify fun t => { t with eqs := t.eqs.push (match (as.getD 0 (.sort .zero)).getAppFn with | .const n _ => toString n | _ => "?") }
    if keep.isEmpty then go env depth f else push s!"A{keep.length}"; go env depth f; for a in keep do go env depth a
  | _ => push "?"
unsafe def main (args : List String) : IO Unit := do
  enableInitializersExecution; initSearchPath (← findSysroot)
  let env ← importModules #[{module := `Init}, {module := `Std}] {} (level := .private) (loadExts := true)
  let h ← IO.FS.Handle.mk (args.head!) .write; let mut n := 0
  for ln in (← IO.FS.lines (args.getD 1 "names")) do
    match env.find? ln.toName with
    | some c => let ((), s) := (go env 0 c.type).run {}; h.putStrLn s!"{ln}\t{" ".intercalate s.out.toList}\t{" ".intercalate s.eqs.toList}"; n := n + 1
    | none => h.putStrLn s!"{ln}\t"
  IO.println s!"{n} trees"
