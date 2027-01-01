"""Usable papers: one field, a way of working named in the summary after the first sentence, no listed way in title or first sentence. Slices 0-7 -> dev, 8-15 -> fresh (only totals printed)."""
import sys, sqlite3, pathlib, pickle, collections
H = pathlib.Path(__file__).resolve(); sys.path[:0] = [str(H.parent), str(H.parents[1] / "SAMEWAY")]
from ways import DB, SENT; from fields import field; from ways2 import WAYS, ANY; from mine import slice_
c = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True); out = ([], [])
for n, t, a, cats in c.execute("select n, title, abstract, cats from papers"):
    if not (g := field(cats)): continue
    low = a.lower()
    if not ANY.search(low): continue
    s = SENT.split(a, maxsplit=1)
    if len(s) < 2 or not 8 <= len(s[0].split()) <= 80 or ANY.search(s[0].lower()) or ANY.search(t.lower()): continue
    r = s[1].lower(); w = [i for i, x in enumerate(WAYS) if x[2].search(r)]; out[slice_(n) > 7].append((n, g, cats.split()[0], w, s[0]))
for name, o in zip(("dev", "fresh"), out):
    pickle.dump(o, open(H.parents[2] / f"scratch/newways_{name}.pkl", "wb")); print(name, len(o), collections.Counter(len(r[3]) for r in o).most_common(5))
C = collections.Counter((w, r[1]) for r in out[0] for w in r[3]); F = sorted({g for _, g in C}); print(f"{'dev':26}" + " ".join(f"{f[:6]:>6}" for f in F))
for i, (k, w, _) in enumerate(WAYS): print(f"{w[:25]:26}" + " ".join(f"{C[i, f]:6d}" for f in F))
