"""ADOPT, first step: which of SAMEWAY's 24 methods does each summary name, with first category and year. Writes scratch/adopt_uses.pkl; prints how many papers have a year, no other counts."""
import sys, pathlib, pickle, sqlite3, collections
H = pathlib.Path(__file__).resolve(); sys.path.insert(0, str(H.parents[1] / "SAMEWAY")); from ways import WAYS, KEY, DB
W = list(WAYS); U, base = [], collections.Counter(); c = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)
for n, t, a, cats, y in c.execute("select n, title, abstract, cats, year from papers"):
    s = cats.split()[0]; base[s, y] += 1; low = (t + " " + a).lower()
    if any(k in low for k in KEY):
        x = t + ". " + a; h = [i for i, w in enumerate(W) if WAYS[w].search(x)]
        if h: U.append((n, s, y, h))
pickle.dump((W, U, dict(base)), open(H.parents[2] / "scratch/adopt_uses.pkl", "wb")); print(len(U), "papers name a method;", sum(base.values()), "papers;", sum(v for (s, y), v in base.items() if y is None), "without a year")
