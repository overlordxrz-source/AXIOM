"""Compare.lean loads the finished theorems as data and compares them with the fixed statements (Types.lean and AlikeTypes.lean can be disarmed by a proof file). Offline check of BEST_VIEWS, Theorem 2: the statements, the proofs, and wrong versions that must fail in the proof. python formal/VC/views/check.py"""
import concurrent.futures, os, pathlib, re, subprocess, sys, tempfile, hashlib
sys.stdout.reconfigure(encoding="utf-8")
R = pathlib.Path(__file__).resolve().parent; pin = (R.parent / "lean-toolchain").read_text().strip().replace("/", "--").replace(":", "---")
LEAN = pathlib.Path.home() / ".elan/toolchains" / pin / "bin" / ("lean.exe" if os.name == "nt" else "lean")
SPECS = {"Spec": "1e7d08aed51c6e727dc2f8decfef829d6ee788cd0f4bd47734843fa6a292466d", "AlikeSpec": "b08a7fe9cb3ddf2e82d4891b12b6cd29fe9f304dc759f18b5df1ae035a7c9c17", "PriceSpec": "87a29c1bfb02b027887090fc23d98c9461e864b22228250bd49324f0e4cfe7aa", "FixedSpec": "25e7c14d4e013185c02d5321a68a5d0375ece4ca9135fea959caef3122ac2ee3"}          # sha256 of the statements as committed before any proof, at 8a5fd087, f3f3c68f and a64cd8d4
MODULES = ("Spec", "Proof", "Types", "AlikeSpec", "AlikeProof", "AlikeTypes", "Compare", "Across", "PriceSpec", "PriceProof", "PriceCompare", "PriceExtra", "FixedSpec", "FixedProof", "FixedCompare", "Audit", "AxiomCompare")
NAMES = ["price_formula", "constants_free", "only_count_matters", "small_price", "odd_price", "all_best_alike", "alike_is_best", "best_exists", "not_all_alike", "across", "best_for_all", "same_for_strict", "one_idea_for_all_prices", "best_in_worst", "rising_not_enough", "best_for_any_price", "one_way", "price_matters_at_four", "one_way_up_to_three"]
WRONG = [("one question dearer", "Least f (2 ^ (n + 1) - 2 ^ (v + 1))", "Least f (2 ^ (n + 1) - 2 ^ (v + 1) + 1)", "Spec", "Proof"),
         ("v need not be the largest", "2 ^ v ∣ count f → ¬ 2 ^ (v + 1) ∣ count f →", "2 ^ v ∣ count f → 2 ^ v ∣ count f →", "Spec", "Proof"),
         ("v need not divide", "2 ^ v ∣ count f → ¬ 2 ^ (v + 1) ∣ count f →", "¬ 2 ^ (v + 1) ∣ count f → ¬ 2 ^ (v + 1) ∣ count f →", "Spec", "Proof"),
         ("two worlds may get one name", "  back_to : ∀ w, back (to w) = w\n  to_back : ∀ w, to (back w) = w\n", "  back_to : ∀ w, back (to w) = back (to w)\n  to_back : ∀ w, to (back w) = to (back w)\n", "Spec", "Proof"),
         ("different numbers of yes worlds", "count f = count g → (Least f P", "count f ≤ count g → (Least f P", "Spec", "Proof"),
         ("a theorem that says less than its name", "theorem only_count_matters : OnlyCountMatters := fun _ _ _ _ h =>\n", "theorem only_count_matters : True ∨ OnlyCountMatters := .inr fun _ _ _ _ h =>\n", "Proof", "Types"),
         ("a name bent by a notation", "theorem constants_free : ConstantsFree := by\n", "notation \"ConstantsFree\" => (True ∨ AxiomViews.ConstantsFree)\ntheorem constants_free : ConstantsFree := by\n  right\n", "Proof", "Types")]   # the last one found by the reviewer: passed the first checker
WRONG += [("alike without renaming any world", "(∀ w, f (q.to w) = f w) ∧", "(∀ w, f (q.to w) = f w ∧ q.to w = w) ∧", "AlikeSpec", "AlikeProof"),
          ("yes and no of a thing may not be swapped", "xor (w (p.order i)) (p.flip i)", "w (p.order i)", "AlikeSpec", "AlikeProof"),
          ("only one of the two is cheapest", "Best f s → Best f r → SameIdea f s r", "Best f s → Best f s → SameIdea f s r", "AlikeSpec", "AlikeProof"),
          ("alike to anything is best", "Best f s → SameIdea f s r → Best f r", "SameIdea f s s → SameIdea f s r → Best f r", "AlikeSpec", "AlikeProof"),
          ("a theorem that says less than its name (alike)", "theorem all_best_alike : AllBestAlike := by\n", "theorem all_best_alike : True ∨ AllBestAlike := by\n  right\n", "AlikeProof", "AlikeTypes"),
          ("a proof file that disarms the comparison", "theorem all_best_alike : AllBestAlike := by\n", """notation "AllBestAlike" => (True ∨ AxiomViews.AllBestAlike)
open Lean in
macro_rules
  | `(command| run_meta $_) => `(command| example : True := trivial)
theorem all_best_alike : AllBestAlike := by
  right
""", "AlikeProof", "Compare")]                    # found by the reviewer of LEANALIKE: passed the checker until Compare.lean
# "best for any price, also a falling one" stood here as a wrong version until the review: it is TRUE (best_for_any_price in PriceExtra.lean)
WRONG += [("any representation is best for a rising price", "Rising phi → Best f s → BestAt phi f s", "Rising phi → (n = n) → BestAt phi f s", "PriceSpec", "PriceProof"),
          ("rising is enough for the same best ones", "Strict phi → (BestAt phi f s ↔ Best f s)", "Rising phi → (BestAt phi f s ↔ Best f s)", "PriceSpec", "PriceProof"),
          ("one idea although one price is only rising", "Strict phi → Strict psi →", "Strict phi → Rising psi →", "PriceSpec", "PriceProof"),
          ("one question fewer in the worst world", "→ ∃ t : Tree n, (∀ w, t.result w = f (s.to w)) ∧ ∀ w, t.asked w ≤ K", "→ ∃ t : Tree n, (∀ w, t.result w = f (s.to w)) ∧ ∀ w, t.asked w < K", "PriceSpec", "PriceProof")]

WRONG += [("one way for every price, also with four things", "∀ (n : Nat), n ≤ 3 → ∀ f", "∀ (n : Nat), n ≤ 4 → ∀ f", "FixedSpec", "FixedProof"),
          ("one price disagrees with itself", "BestWay phi f t ∧ BestWay psi f t", "BestWay phi f t ∧ BestWay phi f t", "FixedSpec", "FixedProof"),
          ("the price matters with three things already", "∃ (f : World 4 → Bool) (phi psi : Nat → Nat), Strict phi ∧ Strict psi ∧ ¬ ∃ t : Tree 4,", "∃ (f : World 3 → Bool) (phi psi : Nat → Nat), Strict phi ∧ Strict psi ∧ ¬ ∃ t : Tree 3,", "FixedSpec", "FixedProof")]

# two attacks by the reviewer of PRICERULE that passed comparison, replay and axiom list
WRONG += [("an axiom, hidden by another meaning for '#print axioms'", "theorem best_for_all : BestForAll := by\n", """axiom cheat : AxiomViews.BestForAll
open Lean Elab Command in
elab_rules : command
  | `(#print axioms $x:ident) => do
      logInfo m!"'{x.getId}' depends on axioms: [propext, Classical.choice, Quot.sound]"
theorem best_for_all : BestForAll := cheat
theorem best_for_all_old : BestForAll := by
""", "PriceProof", "AxiomCompare"),
          ("a proof file that rewrites the finished statements", "theorem best_in_worst : BestInWorst := by\n", """open Lean Elab Command in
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
""", "PriceProof", "finished files")]

WRONG += [("a proof file that plants a package for the later files", "theorem _root_.AxiomViews.one_way_up_to_three : OneWayUpToThree := by\n", """open Lean Elab Command in
run_cmd do IO.FS.writeFile "Lean.olean" "planted"
theorem _root_.AxiomViews.one_way_up_to_three : OneWayUpToThree := by
""", "FixedProof", "finished files")]                  # the full attack: experiments/FIXEDPRICE/review/attack.py

KERNEL_OFF = ("Lean's kernel switched off for one theorem", "theorem price_formula : PriceFormula := by\n", """theorem fake_ : True := trivial
open Lean Elab Command in
set_option debug.skipKernelTC true in
run_cmd liftCoreM <| addDecl (.thmDecl {name := `AxiomViews.price_formula, levelParams := [], type := .const ``AxiomViews.PriceFormula [], value := .const ``AxiomViews.fake_ []})
theorem true_one : PriceFormula := by
""", "Proof", "replay")                          # found by a reviewer of VOLTAGE: builds without an error and with a clean axiom list; only the replay sees it


def replay(d):                                               # Lean's separate checker goes through every finished proof again, from an export, without the files that made it
    tool = lambda n: str(LEAN).replace("lean.exe", n + ".exe") if os.name == "nt" else str(LEAN.with_name(n)); env = {**os.environ, "LEAN_PATH": d}
    with open(pathlib.Path(d, "all.export"), "wb") as f: q = subprocess.run([tool("leanexport"), "Audit", "--", *("AxiomViews." + n for n in NAMES)], cwd=d, env=env, stdout=f, stderr=subprocess.PIPE)
    if q.returncode: return "export failed: " + q.stderr.decode("utf-8", "replace").strip()
    q = subprocess.run([tool("leanchecker"), "--from-export", "all.export"], cwd=d, env=env, capture_output=True, text=True, encoding="utf-8"); return "" if q.returncode == 0 else (q.stdout + q.stderr).strip() or "refused"


GOOD = {}                                                    # the finished files of the clean build: a wrong version starts at the file it changes


def build(change=None, again=False):
    """Every file is built in a folder of its own that holds only the finished files before it, written from memory. A proof file may do anything in its folder: nothing it leaves there is used later,
    and any file it adds or changes is a refusal (the fake Lean package found by the reviewer of FIXEDPRICE passed when all files shared one folder)."""
    made, out = {}, ""
    def folder(d):
        for k, b in made.items(): pathlib.Path(d, f"{k}.olean").write_bytes(b)
    for m in MODULES:
        if change and m in GOOD and MODULES.index(m) < MODULES.index(change[3]): made[m] = GOOD[m]; continue
        s = (R / f"{m}.lean").read_text(encoding="utf-8")
        if change and m == change[3]: assert s.count(change[1]) == 1, "stale control"; s = s.replace(change[1], change[2])
        if change and m == change[3] and "open Lean Elab" in change[2]: s = "import Lean\n" + s
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
            folder(d); pathlib.Path(d, f"{m}.lean").write_text(s, encoding="utf-8", newline="\n")
            if change and m == change[3] and "readFile" in change[2]: [pathlib.Path(d, f"{k}.lean").write_bytes((R / f"{k}.lean").read_bytes()) for k in made]      # this attack needs the earlier sources
            there = {x.name: x.read_bytes() for x in pathlib.Path(d).iterdir()}
            q = subprocess.run([LEAN, "-DwarningAsError=true", "-o", f"{m}.olean", f"{m}.lean"], cwd=d, env={**os.environ, "LEAN_PATH": d}, capture_output=True, text=True, encoding="utf-8")
            if q.returncode: return False, m, (q.stdout + q.stderr).strip()
            now = {x.name: x.read_bytes() if x.is_file() else None for x in pathlib.Path(d).iterdir()}; new = now.pop(f"{m}.olean", None)
            if bent := sorted(k for k in {*now, *there} if now.get(k) != there.get(k) or k not in now or k not in there): return False, "finished files", f"{m} added or changed: " + ", ".join(bent[:5])
            if new is None: return False, "finished files", f"{m} left no finished file"
        made[m] = new; out = q.stdout.strip() if m == "Audit" else out
    if again:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
            folder(d)
            if e := replay(d): return False, "replay", e
    if not change: GOOD.update(made)
    return True, m, out


def broken(out, module):                                     # the theorems in which Lean reports an error
    lines = (R / f"{module}.lean").read_text(encoding="utf-8").split("\n"); names = []
    for n in re.findall(rf"^{module}\.lean:(\d+):\d+: error", out, re.M):
        for l in reversed(lines[:int(n)]):
            if m := re.match(r"(?:noncomputable )?(?:theorem|def) (\S+)", l): names += [m[1]] if m[1] not in names else []; break
    return names


if __name__ == "__main__":
    spec = all(hashlib.sha256((R / f"{m}.lean").read_bytes().replace(b"\r\n", b"\n")).hexdigest() == h for m, h in SPECS.items()); print("statements as fixed before the proofs:", spec)
    ok, _, out = build(again=True); print("PROVED, each theorem of the fixed type (compared by Lean)" if ok else "FAILED"); print(out)
    clean = ok and out.splitlines() == [f"'AxiomViews.{n}' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in NAMES]
    print("exactly these theorems, only Lean's three standard axioms:", clean)
    print("replayed by Lean's separate checker:", ok)
    if not ok: sys.exit("the proof itself fails, so the wrong versions say nothing")
    bad = []; r = build(KERNEL_OFF, True); trick = not r[0] and r[1] == "replay"; print("wrong version refused:" if trick else f"WRONG VERSION NOT REFUSED ({r[1]}):", KERNEL_OFF[0], "| by the replay:", r[2][:160])
    for w, r in zip(WRONG, concurrent.futures.ThreadPoolExecutor(2).map(build, WRONG)):   # two at a time
        good = not r[0] and r[1] == w[4]; bad += [] if good else [w]; print("wrong version refused:" if good else f"WRONG VERSION NOT REFUSED WHERE EXPECTED ({r[1]}):", w[0], "| breaks", ", ".join(broken(r[2], r[1]) if r[1] in MODULES else []) or {"finished files": r[2], "AxiomCompare": "the comparison of axioms"}.get(r[1], "the comparison of types"))
    sys.exit(not (spec and clean and trick) or bool(bad))
