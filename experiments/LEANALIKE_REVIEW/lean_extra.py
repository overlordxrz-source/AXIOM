import importlib.util, os, pathlib, subprocess, tempfile, shutil, sys
H=pathlib.Path(__file__).resolve().parent; root=H.parents[1]
sp=importlib.util.spec_from_file_location("c",root/"formal/VC/views/check.py"); c=importlib.util.module_from_spec(sp); sp.loader.exec_module(c)
def run(src, extra):
    with tempfile.TemporaryDirectory() as d:
        for m,p in [(m,src/f"{m}.lean") for m in ("Spec","Proof","AlikeSpec","AlikeProof")]+[(e,H/f"{e}.lean") for e in extra]:
            shutil.copy(p,d); q=subprocess.run([c.LEAN,"-o",f"{m}.olean",f"{m}.lean"],cwd=d,env={**os.environ,"LEAN_PATH":d},capture_output=True,text=True,encoding="utf-8")
            print(m,q.returncode,(q.stdout+q.stderr).strip(),flush=True)
print("== true proof"); run(root/"formal/VC/views",["Compare","Extra"])
print("== attacked copy"); run(H/"attack/views",["Compare"])
