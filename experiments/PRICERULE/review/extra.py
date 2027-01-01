"""Builds PriceExtra.lean on top of the committed modules, in a throw-away folder."""
import sys, pathlib, tempfile, subprocess, os
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[2] / "formal/VC/views")); sys.dont_write_bytecode = True
import check as C
with tempfile.TemporaryDirectory() as d:
    for m in ("Spec", "Proof", "AlikeSpec", "AlikeProof", "PriceSpec", "PriceProof", "PriceExtra"):
        p = (H if m == "PriceExtra" else C.R) / f"{m}.lean"; pathlib.Path(d, m + ".lean").write_text(p.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        q = subprocess.run([C.LEAN, "-o", m + ".olean", m + ".lean"], cwd=d, env={**os.environ, "LEAN_PATH": d}, capture_output=True, text=True, encoding="utf-8")
        print(m, q.returncode, (q.stdout + q.stderr).strip())
