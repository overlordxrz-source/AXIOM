"""Offline check of VOLTAGE (error-free part): the statements, the proofs, and wrong versions that must fail in the proof. python formal/HRLR/voltage/check.py"""
import os, pathlib, re, subprocess, sys, tempfile, hashlib
sys.stdout.reconfigure(encoding="utf-8")
R = pathlib.Path(__file__).resolve().parent; pin = (R.parent / "lean-toolchain").read_text().strip().replace("/", "--").replace(":", "---")
LEAN = pathlib.Path.home() / ".elan/toolchains" / pin / "bin" / ("lean.exe" if os.name == "nt" else "lean")
SPEC = "503d71a8eaa5e9255b87ca2d403250c893709fe62a23d5d305e636cc75e1de74"          # sha256 of Spec.lean as committed at e150335f, before any proof
CLAIMS = {"one_reply": "OneReply", "panel_determines": "PanelDetermines", "panel_decides": "PanelDecides", "network_is_balance": "NetworkIsBalance", "cycle_enough": "CycleEnough", "needs_n": "NeedsN"}
WRONG = [("panel need only be connected", "Joined (fun u v => u ≠ i ∧ v ≠ i ∧ (G u v ∨ G v u)) a b", "Joined (fun u v => (G u v ∨ G v u)) a b"),
         ("one question more is needed", "Run P S l v → n ≤ l.length", "Run P S l v → n + 1 ≤ l.length"),
         ("circle with a gap", "b.val = (a.val + 1) % n", "b.val = a.val + 1"),
         ("states need not reach each other", "reach : ∀ i j, Joined (fun a b => 0 < P a b) i j", "reach : ∀ i : Fin n, Joined (fun a b => 0 < P a b) i i"),
         ("steps may stay put", "hold : ∀ i, P i i = 0", "hold : ∀ i, 0 ≤ P i i"),
         ("conductances need not be symmetric", "symm : ∀ i j, c i j = c j i", "symm : ∀ i j, c i j = c i j")]


def build(change=None):
    with tempfile.TemporaryDirectory() as d:
        for m in ("Spec", "Proof"):
            s = (R / f"{m}.lean").read_text(encoding="utf-8")
            if change and m == "Spec": assert s.count(change[1]) == 1, "stale control"; s = s.replace(change[1], change[2])
            pathlib.Path(d, f"{m}.lean").write_text(s, encoding="utf-8", newline="\n")
            q = subprocess.run([LEAN, "-DwarningAsError=true", "-o", f"{m}.olean", f"{m}.lean"], cwd=d, env={**os.environ, "LEAN_PATH": d}, capture_output=True, text=True, encoding="utf-8")
            if q.returncode: return False, m, (q.stdout + q.stderr).strip()
        return True, m, q.stdout.strip()


def broken(out, text):                                     # the theorems in which Lean reports an error
    lines = text.split("\n"); names = []
    for n in re.findall(r"^Proof\.lean:(\d+):\d+: error", out, re.M):
        for l in reversed(lines[:int(n)]):
            if m := re.match(r"(?:noncomputable )?(?:theorem|def) (\S+)", l): names += [m[1]] if m[1] not in names else []; break
    return names


if __name__ == "__main__":
    spec = hashlib.sha256((R / "Spec.lean").read_bytes().replace(b"\r\n", b"\n")).hexdigest() == SPEC; print("statements as fixed before the proofs:", spec)
    text = (R / "Proof.lean").read_text(encoding="utf-8"); named = all(f"theorem {k} : {v} :=" in text for k, v in CLAIMS.items()); print("each theorem has the fixed statement as its type:", named)
    ok, _, out = build(); print("PROVED" if ok else "FAILED"); print(out); clean = ok and all(l.endswith("[propext, Classical.choice, Quot.sound]") for l in out.splitlines()) and len(out.splitlines()) == 7
    if not ok: sys.exit("the proof itself fails, so the wrong versions say nothing")
    bad = []
    for w in WRONG:
        r = build(w); good = not r[0] and r[1] == "Proof"; bad += [] if good else [w]; print("wrong version refused:" if good else f"WRONG VERSION NOT REFUSED IN THE PROOF ({r[1]}):", w[0], "| breaks", ", ".join(broken(r[2], text)))
    sys.exit(not (spec and named and clean) or bool(bad))
