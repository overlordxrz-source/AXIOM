"""Offline check of the BALANCE core: the statement, the proofs, and two wrong versions that must fail. python formal/VC/balance/check.py"""
import os, pathlib, subprocess, sys, tempfile
sys.stdout.reconfigure(encoding="utf-8")
R = pathlib.Path(__file__).resolve().parent; pin = (R.parent / "lean-toolchain").read_text().strip().replace("/", "--").replace(":", "---")
LEAN = pathlib.Path.home() / ".elan/toolchains" / pin / "bin" / ("lean.exe" if os.name == "nt" else "lean")
WRONG = [("connection dropped", "∀ a b, Nonempty (Walk E a b)", "∀ a : V, Nonempty (Walk E a a)"),
         ("return ratio not inverse", "r b a = inv (r a b)", "r b a = r a b")]


def build(change=None):
    with tempfile.TemporaryDirectory() as d:
        for m in ("Spec", "Proof"):
            s = (R / f"{m}.lean").read_text(encoding="utf-8")
            if change and m == "Spec": assert s.count(change[1]) == 1, "stale control"; s = s.replace(change[1], change[2])
            pathlib.Path(d, f"{m}.lean").write_text(s, encoding="utf-8", newline="\n")
            q = subprocess.run([LEAN, "-DwarningAsError=true", "-o", f"{m}.olean", f"{m}.lean"], cwd=d, env={**os.environ, "LEAN_PATH": d}, capture_output=True, text=True, encoding="utf-8")
            if q.returncode: return False, m, (q.stdout + q.stderr).strip()
        return True, m, q.stdout.strip()


ok, _, out = build(); print("PROVED" if ok else "FAILED"); print(out)
bad = [w for w in WRONG if (r := build(w))[0] or r[1] != "Proof"]
for w in WRONG: print("wrong version refused:" if w not in bad else "WRONG VERSION PASSED:", w[0])
sys.exit(not ok or bool(bad) or "sorryAx" in out)
