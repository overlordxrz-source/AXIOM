"""Average of the five new readers; counts checked straight from the paper database on 1/20 of the papers; what true score the test could have caught."""
import sys, sqlite3; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2] / "SAMEWAY")); from base import *; from ways import WAYS, DB
R = pathlib.Path(__file__).resolve().parent; V = [pickle.load(open(R / f"A_plain_{s}.pkl", "rb")) for s in range(2, 7)]; B = words(np.mean(V, 0)); print("agreement between two draws, over the cells:", round(np.corrcoef(words(V[0])[low], words(V[1])[low])[0, 1], 2)); F.clear(); F.update({"words": B, "habit": H, "habit+words": H + Z(B)})
x, y, m = P.T; s = np.sqrt(1 / (kl[x, m] + .5) + 1 / (kl[y, m] + .5)); print("# five draws averaged"); table("registered", L, P); table("plain rates", kl / Nl, P); table("clear", L, P[np.abs(L[x, m] - L[y, m]) >= 2 * s])
_, U, _ = pickle.load(open(R.parents[2] / "scratch/adopt_uses.pkl", "rb")); got = {i: tuple(h) for i, _, _, h in U if i % 20 == 3}; c = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True); bad = tot = 0
for i, t, a in c.execute("select n, title, abstract from papers where n % 20 = 3"): h = tuple(j for j, r in enumerate(WAYS.values()) if r.search(t + ". " + a)); tot += bool(h); bad += h != got.get(i, ())
print("papers naming a method, 1/20 sample:", tot, "different from the pickle:", bad)
