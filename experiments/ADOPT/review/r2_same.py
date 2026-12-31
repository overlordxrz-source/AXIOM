"""adopt.py unchanged, 2015 2016 2026; keeps its tables for the later checks."""
import runpy, sys, pathlib, pickle, time
R = pathlib.Path(__file__).resolve().parent; sys.argv = ["adopt.py", "2015", "2016", "2026"]; t = time.time(); g = runpy.run_path(str(R.parent / "adopt.py"))
pickle.dump({k: g[k] for k in "S W A ke kl Ne Nl nb low P sg cross early_rate late_rate X kind sub gs meth docs".split()}, open(R / "tables.pkl", "wb")); print("seconds", round(time.time() - t))
