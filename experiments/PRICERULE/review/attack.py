"""Attacks on formal/VC/views/check.py, on copies in a throw-away folder. A = an axiom with a bent '#print axioms'; B = the proof file rewrites the finished statement file (PriceSpec.olean).
python attack.py [A|B] : build + replay + the 'clean' test of check.py;   python attack.py A full : the whole check.py on the copy"""
import sys, pathlib, tempfile, subprocess, os, shutil
sys.stdout.reconfigure(encoding="utf-8"); sys.dont_write_bytecode = True
H = pathlib.Path(__file__).resolve().parent; V = H.parents[2] / "formal/VC/views"; sys.path.insert(0, str(V)); import check as C
which = sys.argv[1]
head = "theorem best_in_worst : BestInWorst := by\n" if which == "B" else "theorem best_for_all : BestForAll := by\n"
A = """axiom cheat : AxiomViews.BestForAll
open Lean Elab Command in
elab_rules : command
  | `(#print axioms $x:ident) => do
      logInfo m!"'{x.getId}' depends on axioms: [propext, Classical.choice, Quot.sound]"
theorem best_for_all : BestForAll := cheat
theorem best_for_all_old : BestForAll := by
"""
B = """open Lean Elab Command in
run_cmd do
  let s ← IO.FS.readFile "PriceSpec.lean"
  IO.FS.writeFile "PriceSpec.lean" (s.replace "def BestInWorst : Prop := ∀ (n" "def BestInWorst : Prop := True ∨ ∀ (n")
  IO.FS.rename "PriceSpec.olean" "old.bin"
  let o ← IO.Process.output {cmd := (← IO.appPath).toString, args := #["-o", "PriceSpec.olean", "PriceSpec.lean"]}
  if o.exitCode != 0 then throwError o.stderr
open Lean Elab Command in
elab_rules : command
  | `(#print axioms $x:ident) => do
      logInfo m!"'{x.getId}' depends on axioms: [propext, Classical.choice, Quot.sound]"
open Lean Elab Command in
set_option debug.skipKernelTC true in
run_cmd liftCoreM <| do
  let some c := (← getEnv).find? ``AxiomViews.BestInWorst | throwError "no"
  let v := mkApp3 (.const ``Or.inl []) (.const ``True []) c.value! (.const ``True.intro [])
  addDecl (.thmDecl {name := `AxiomViews.best_in_worst, levelParams := [], type := .const ``AxiomViews.BestInWorst [], value := v})
theorem best_in_worst_old : BestInWorst := by
"""
with tempfile.TemporaryDirectory() as d:
    R = pathlib.Path(d, "views"); shutil.copytree(V, R, ignore=shutil.ignore_patterns("__pycache__")); shutil.copy(V.parent / "lean-toolchain", d)
    p = R / "PriceProof.lean"; s = p.read_text(encoding="utf-8"); assert s.count(head) == 1
    s = s.replace(head, A if which == "A" else B).replace("import AlikeProof\n", "import AlikeProof\nimport Lean\n", 1) if which in "AB" else p.read_text(encoding="utf-8")
    p.write_text(s, encoding="utf-8", newline="\n")
    if len(sys.argv) > 2:
        q = subprocess.run([sys.executable, "-B", str(R / "check.py")], capture_output=True, text=True, encoding="utf-8"); print(q.stdout[-6000:], q.stderr[-2000:], "exit", q.returncode)
    else:
        shutil.copy(H / "AxiomCompare.lean", R)
        if "repair" in os.environ: C.MODULES += ("AxiomCompare",)
        C.R = R; ok, m, out = C.build(again=True); print("build and replay ok:", ok, m); print(out[-3000:])
        print("clean:", ok and out.splitlines() == [f"'AxiomViews.{n}' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in C.NAMES])
