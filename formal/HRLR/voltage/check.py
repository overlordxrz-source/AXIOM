"""Lean compares the finished theorems with the fixed statements in Types.lean. Offline check of VOLTAGE: the statements, the proofs, and wrong versions that must fail in the proof. python formal/HRLR/voltage/check.py"""
import os, pathlib, re, subprocess, sys, tempfile, hashlib
sys.stdout.reconfigure(encoding="utf-8")
R = pathlib.Path(__file__).resolve().parent; pin = (R.parent / "lean-toolchain").read_text().strip().replace("/", "--").replace(":", "---")
LEAN = pathlib.Path.home() / ".elan/toolchains" / pin / "bin" / ("lean.exe" if os.name == "nt" else "lean")
SPECS = {"Spec": "503d71a8eaa5e9255b87ca2d403250c893709fe62a23d5d305e636cc75e1de74", "SpecErrors": "7da7109f0f4f6792f3af4db4bcdb4fbf50ee16fb5cad5c498b0c41cc116ca9ea", "SpecRepair": "29cd4642c90b18775391d625db1c9760130beae83f8e69878e4fe8d2a3f3a171"}          # sha256 of the statements as committed before any proof, at e150335f, c05dd4ab and 51ffe886
MODULES = ("Spec", "Proof", "SpecErrors", "Errors", "SpecRepair", "Repair", "RepairTests", "Types", "Tests", "Audit")
NAMES = ["one_reply", "panel_determines", "panel_decides", "network_is_balance", "cycle_enough", "needs_n", "n_enough", "ring_not", "ring_two", "w_rep", "same_turn", "voltages", "needs_distinct", "finishes", "repair_is_cut", "settle_is_cut", "price_at_least", "price_reached", "too_small", "strong_zero", "price", "small_price", "mP", "mQ", "distance", "repair_works", "verdict_works", "repair_is_best", "tries_at_most"]
WRONG = [("panel need only be connected", "Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a b", "Joined (fun u v => (G u v ∨ G v u)) a b", "Spec", "Proof"),
         ("one question more is needed", "Run P S l v → n ≤ l.length", "Run P S l v → n + 1 ≤ l.length", "Spec", "Proof"),
         ("circle with a gap", "b.val = (a.val + 1) % n", "b.val = a.val + 1", "Spec", "Proof"),
         ("states need not reach each other", "reach : ∀ i j, Joined (fun a b => 0 < P a b) i j", "reach : ∀ i : Fin n, Joined (fun a b => 0 < P a b) i i", "Spec", "Proof"),
         ("steps may stay put", "hold : ∀ i, P i i = 0", "hold : ∀ i, 0 ≤ P i i", "Spec", "Proof"),
         ("conductances need not be symmetric", "symm : ∀ i j, c i j = c j i", "symm : ∀ i j, c i j = c i j", "Spec", "Proof"),
         ("a theorem that says less than its name", "theorem needs_n : NeedsN := by\n", "theorem needs_n : True ∨ NeedsN := by\n  right\n", "Proof", "Types"),
         ("one crossing fewer", "2 * t + 1 ≤ crossing i A l", "2 * t ≤ crossing i A l", "SpecErrors", "Errors"),
         ("no label taken away", "(if x.1 ≠ i ∧ x.2 ≠ i ∧ (A x.1 ↔ ¬ A x.2) then 1 else 0)", "(if (A x.1 ↔ ¬ A x.2) then 1 else 0)", "SpecErrors", "Errors"),
         ("one label fewer", "∀ n t : Nat, 2 * t + 3 ≤ n → ∃ l", "∀ n t : Nat, 2 * t + 2 ≤ n → ∃ l", "SpecErrors", "Errors"),
         ("a dearer lower price", "Strong t l → n * (t + 1) ≤ l.length", "Strong t l → n * (t + 1) + 1 ≤ l.length", "SpecErrors", "Errors"),
         ("a name bent by a notation", "theorem too_small : TooSmall := by\n", "notation \"TooSmall\" => (True ∨ AxiomVoltage.TooSmall)\ntheorem too_small : TooSmall := by\n  right\n", "Errors", "Types"),
         ("the method leaves nothing out", "misses P l r ≤ t → repair t l r = some P", "misses P l r ≤ t → repair 0 l r = some P", "SpecRepair", "Repair"),
         ("rows may stay put", " (Vector.ofFn fun k => if k = i then 1 else 0, 0) ::\n", "\n", "SpecRepair", "Repair"),
         ("no try for leaving out nothing", "≤ (l.length + 1) ^ t", "≤ l.length ^ t", "SpecRepair", "Repair"),
         ("weights need not add up", "(Vector.ofFn fun _ => 1, 1) :: (List.finRange n).flatMap", "(List.finRange n).flatMap", "SpecRepair", "Repair")]


KERNEL_OFF = ("Lean's kernel switched off for one theorem", "theorem repair_works : RepairWorks := by\n", """theorem fake_ : True := trivial
open Lean Elab Command in
set_option debug.skipKernelTC true in
run_cmd liftCoreM <| addDecl (.thmDecl {name := `AxiomVoltage.repair_works, levelParams := [], type := .const ``AxiomVoltage.RepairWorks [], value := .const ``AxiomVoltage.fake_ []})
theorem true_one : RepairWorks := by
""", "Repair", "replay")                          # found by the third reviewer: builds without an error and with a clean axiom list; only the replay sees it


def replay(d):                                               # Lean's separate checker goes through every finished proof again, from an export, without the files that made it
    tool = lambda n: str(LEAN).replace("lean.exe", n + ".exe") if os.name == "nt" else str(LEAN.with_name(n)); env = {**os.environ, "LEAN_PATH": d}
    with open(pathlib.Path(d, "all.export"), "wb") as f: q = subprocess.run([tool("leanexport"), "Audit", "--", *("AxiomVoltage." + n for n in NAMES)], cwd=d, env=env, stdout=f, stderr=subprocess.PIPE)
    if q.returncode: return "export failed: " + q.stderr.decode("utf-8", "replace").strip()
    q = subprocess.run([tool("leanchecker"), "--from-export", "all.export"], cwd=d, env=env, capture_output=True, text=True, encoding="utf-8"); return "" if q.returncode == 0 else (q.stdout + q.stderr).strip() or "refused"


def build(change=None, again=False):
    with tempfile.TemporaryDirectory() as d:
        for m in MODULES:
            s = (R / f"{m}.lean").read_text(encoding="utf-8")
            if change and m == change[3]: assert s.count(change[1]) == 1, "stale control"; s = s.replace(change[1], change[2])
            if change is KERNEL_OFF and m == change[3]: s = s.replace("import Errors\n", "import Errors\nimport Lean\n", 1)
            pathlib.Path(d, f"{m}.lean").write_text(s, encoding="utf-8", newline="\n")
            q = subprocess.run([LEAN, "-DwarningAsError=true", "-o", f"{m}.olean", f"{m}.lean"], cwd=d, env={**os.environ, "LEAN_PATH": d}, capture_output=True, text=True, encoding="utf-8")
            if q.returncode: return False, m, (q.stdout + q.stderr).strip()
        if again and (e := replay(d)): return False, "replay", e
        return True, m, q.stdout.strip()


def broken(out, module):                                     # the theorems in which Lean reports an error
    lines = (R / f"{module}.lean").read_text(encoding="utf-8").split("\n"); names = []
    for n in re.findall(rf"^{module}\.lean:(\d+):\d+: error", out, re.M):
        for l in reversed(lines[:int(n)]):
            if m := re.match(r"(?:noncomputable )?(?:theorem|def) (\S+)", l): names += [m[1]] if m[1] not in names else []; break
    return names


if __name__ == "__main__":
    spec = all(hashlib.sha256((R / f"{m}.lean").read_bytes().replace(b"\r\n", b"\n")).hexdigest() == h for m, h in SPECS.items()); print("statements as fixed before the proofs:", spec)
    ok, _, out = build(again=True); print("PROVED, each theorem of the fixed type (compared by Lean)" if ok else "FAILED"); print(out)
    clean = ok and out.splitlines() == [f"'AxiomVoltage.{n}' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in NAMES]
    print("exactly these theorems, only Lean's three standard axioms:", clean)
    print("replayed by Lean's separate checker:", ok)
    if not ok: sys.exit("the proof itself fails, so the wrong versions say nothing")
    bad = []; r = build(KERNEL_OFF, True); trick = not r[0] and r[1] == "replay"; print("wrong version refused:" if trick else f"WRONG VERSION NOT REFUSED ({r[1]}):", KERNEL_OFF[0], "| by the replay:", r[2][:160])
    for w in WRONG:
        r = build(w); good = not r[0] and r[1] == w[4]; bad += [] if good else [w]; print("wrong version refused:" if good else f"WRONG VERSION NOT REFUSED WHERE EXPECTED ({r[1]}):", w[0], "| breaks", ", ".join(broken(r[2], r[1])) or "the comparison of types")
    sys.exit(not (spec and clean and trick) or bool(bad))
