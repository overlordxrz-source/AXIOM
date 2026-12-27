"""WAY1, looked at after the verdict (decides nothing): rivals among themselves, questions as units, other prices, checking against the note's number"""
import json, re, os, sys, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import way1 as W
X, N, Wy = W.material(); P = json.load(open(W.R + "calls.json")); raw = [x for x in json.load(open(W.R + "raw.json")) if W.usable(x)]; T = W.rows(X, N, P, raw); at = {p["id"]: p for p in P}; c = {x["id"]: x for x in raw}; k = np.polyfit([len(at[i]["prompt"].split()) for i in c], [c[i]["read"] for i in c], 1)[1]; txt = {x["id"]: x["text"] for x in raw}
K = lambda h: sorted({(p["draw"], p["group"]) for p in P if h is None or p["half"] == h}); S = {}
for t in T: S.setdefault((t["arm"], t["draw"], t["group"]), []).append(t["right"])
f = lambda v: f"{v[0]:+.2f} [{v[1]:+.2f}, {v[2]:+.2f}]"
for h in ("high", "low", None):
    print("===", h or "both halves"); Kh = K(h)
    for a, b in (("number", "alone"), ("number", "placebo"), ("placebo", "alone"), ("method", "alone"), ("method", "number"), ("method", "placebo")):
        d = np.array([np.mean(S[(a,) + g]) - np.mean(S[(b,) + g]) for g in Kh]); Q = sorted({t["q"] for t in T if h is None or t["half"] == h}); m = lambda a, q: np.mean([t["right"] for t in T if t["arm"] == a and t["q"] == q]); e = np.array([m(a, q) - m(b, q) for q in Q]); r = []
        for w in (0, .2, 1): r.append(np.exp(W.ci(np.array([np.log((c["%s_%d_%d" % ((a,) + g)]["tokens"] + w*(c["%s_%d_%d" % ((a,) + g)]["read"] - k))/(c["%s_%d_%d" % ((b,) + g)]["tokens"] + w*(c["%s_%d_%d" % ((b,) + g)]["read"] - k))) for g in Kh]))))
        print(f"{a:8s}- {b:8s} right, calls as units {f(W.ci(d))}, questions as units {f(W.ci(e))}, questions better/worse {(e > 0).sum()}/{(e < 0).sum()} of {len(e)} | price at 0, a fifth, 1 per token read: " + "  ".join(f"{x[0]:.2f} [{x[1]:.2f}, {x[2]:.2f}]" for x in r))
def working(t): g = {int(m[1]): m[2] for m in re.finditer(r"(?ms)^\W*Q(\d+)\W*?$(.*?)(?=^\W*Q\d+\W*?$|\Z)", txt[t["id"]])}; return re.sub(r"\s+", " ", g.get(at[t["id"]]["qs"].index(t["q"]) + 1, ""))
CHK = re.compile(r"(check|verif|reproduc|match|agree|consistent|validat|calibrat|versus|vs\.?|compared|confirm|recover)", re.I); NOTE = re.compile(r"note", re.I)
print("=== workings that name the note beside a word of checking")
for a in ("number", "method", "placebo"):
    V = [(t, working(t)) for t in T if t["arm"] == a]; z = [bool(CHK.search(w.split("NOTE HELPED")[0]) and NOTE.search(w.split("NOTE HELPED")[0])) for _, w in V]; print(f"{a:8s} {sum(z)} of {len(z)}; right with such words {np.mean([t['right'] for (t, _), y in zip(V, z) if y] or [0]):.2f}, without {np.mean([t['right'] for (t, _), y in zip(V, z) if not y]):.2f}")
print("=== questions with fewer than all right alone, tries right of all: alone number method placebo")
for q in sorted(N, key=lambda q: X[q]["kind"]):
    r = {a: [t["right"] for t in T if t["arm"] == a and t["q"] == q] for a in W.ARMS}
    if min(np.mean(v) for v in r.values()) < 1: print(f"{X[q]['id']:4d} {X[q]['kind']:7s} {X[q]['build']} {[t['half'] for t in T if t['q'] == q][0]:4s}", " ".join(f"{sum(v)}/{len(v)}" for v in r.values()))
if "words" in sys.argv:
    for t in [t for t in T if t["arm"] == "number"][:: 18]: print("-", t["id"], X[t["q"]]["kind"], t["right"], working(t)[:420])
