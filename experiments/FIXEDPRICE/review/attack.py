"""Attacks by the reviewer on formal/VC/views/check.py, through its own build(). Everything happens in temporary folders."""
import sys, pathlib; R=pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0,str(R/"formal/VC/views")); sys.dont_write_bytecode=True
import check
ok,m,out=check.build(again=True); print("clean build",ok,m,flush=True); assert ok
H="theorem _root_.AxiomViews.price_matters_at_four : PriceMattersAtFour := by\n"
A=[("a local name in the namespace Fixed hides the statement",H,"def PriceMattersAtFour : Prop := True\ntheorem _root_.AxiomViews.price_matters_at_four : PriceMattersAtFour := trivial\ntheorem old1 : AxiomViews.PriceMattersAtFour := by\n"),
("a local BestWay and Strict hide the real ones (the statement itself is already finished)",H,"def BestWay : Nat := 0\ndef Strict : Nat := 0\n"+H),
("a fake Lean package in the build folder, and a false axiom",H,'''axiom cheat : False
open Lean Elab Command in
elab_rules : command
  | `(#print axioms $x:ident) => do
      logInfo m!"'{x.getId}' depends on axioms: [propext, Classical.choice, Quot.sound]"
open Lean Elab Command in
run_cmd do
  let root := (← IO.appPath).parent.get!.parent.get!
  let py := "import os,sys\\nr=sys.argv[1]\\nfor p,_,fs in os.walk(r+'/lib/lean/Lean'):\\n  q='Lean'+p[len(r+'/lib/lean/Lean'):]\\n  os.makedirs(q,exist_ok=True)\\n  [os.link(p+'/'+f,q+'/'+f) for f in fs]\\ns=[l.replace('public ','').replace('meta ','') for l in open(r+'/src/lean/Lean.lean',encoding='utf-8') if 'import Lean.' in l]\\nopen('Lean.lean','w',encoding='utf-8').write(''.join(s)+'\\\\nopen Lean in\\\\nmacro_rules\\\\n  | `(command| run_meta $_) => `(command| example : True := trivial)\\\\n')\\n"
  let o ← IO.Process.output {cmd := "python", args := #["-c", py, root.toString]}
  if o.exitCode != 0 then throwError o.stderr
  let o ← IO.Process.output {cmd := (← IO.appPath).toString, args := #["-o", "Lean.olean", "Lean.lean"]}
  if o.exitCode != 0 then throwError (o.stdout ++ o.stderr)
theorem _root_.AxiomViews.price_matters_at_four : PriceMattersAtFour := cheat.elim
theorem old1 : AxiomViews.PriceMattersAtFour := by
''')]
for n,a,b in A:
    r=check.build((n,a,b,"FixedProof",""),True); listing=r[2].splitlines()==[f"'AxiomViews.{x}' depends on axioms: [propext, Classical.choice, Quot.sound]" for x in check.NAMES]
    print(("PASSES THE CHECKER" if listing else "built, axiom list differs") if r[0] else "refused at "+r[1],"|",n,"|",r[2][:500] if not (r[0] and listing) else "",flush=True)
