"""Reads the logs of bill.py: python3 score.py FILES"""
import json, sys, os, random, collections as K; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from bill import orbits, keeps
O = orbits(); PR = (3, 30, 300, 3000, 30000); WAYS = ("ask all", "follow", "probe", "search", "equations", "equations+follow", "budget")
def kind(R): s = keeps(R, "sum of three"); c = any(keeps(R, o) for o in ("smaller", "larger", "majority")); return "sums only" if s and not c else "sums and others" if s else "comparing only" if c else "none"
KIND = [kind(R) for R in O]; ROWS = [len(R) for R in O]
def bills(g, c):
    L = g["log"]; n = len(L); base = 3*(g["pre"] + sum(x[2] for x in L)); open_ = [x for x in L if x[1] != "follow"]; b = {}
    b["ask all"] = n*c; b["follow"] = base + c*len(open_); b["probe"] = base + sum(3*x[3] + c*(x[1] != "probe") for x in open_); b["search"] = base + sum(3*x[4] + c*(not x[0]) for x in open_)
    b["equations"] = g["ecost"] + c*sum(not x[5] for x in L); b["equations+follow"] = g["ecost"] + base + c*sum(not x[5] for x in open_)
    t = base; done = 0
    for x in L:
        if x[1] == "follow": continue
        if done < g["ecost"]: s = min(c, g["ecost"] - done); done += s; t += s
        if done >= g["ecost"] and x[5]: continue
        t += min(3*x[4], c) + (0 if x[0] and 3*x[4] <= c else c)
    b["budget"] = t; know = lambda x: min(c, 3*x[4]) if x[0] else c
    b["all-knowing"] = min(n*c, base + sum(know(x) for x in open_), g["ecost"] + base + sum(know(x) for x in open_ if not x[5]), b["equations"]); return b
G = K.defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f): g = json.loads(l); G[g["rule"], g["n"], g["d"]].append(g)
cells = sorted({(n, d) for _, n, d in G}); B = {}
for k, gs in G.items():
    for c in PR: q = [bills(g, c) for g in gs]; B[k + (c,)] = {w: sum(x[w] for x in q)/len(q) for w in WAYS + ("all-knowing",)}
ratio = lambda i, n, d, c, w: B[i, n, d, c][w]/B[i, n, d, c]["all-knowing"]; ids = [i for i in range(len(O)) if len(O[i]) < 8 and all((i, n, d) in G for n, d in cells)]
print("kinds of rule", len(ids), dict(K.Counter(KIND[i] for i in ids)), "| cells", len(cells), "| puzzles", sum(map(len, G.values())), "| capped searches", sum(x[1] == "cap" for g in G.values() for h in g for x in h["log"]))
def choose(i, n, d, c, key):
    o = [j for j in ids if j != i and key(j) == key(i)] or [j for j in ids if j != i]; return min(WAYS, key=lambda w: sum(ratio(j, n, d, c, w) for j in o)/len(o))
KEYS = {"blind": lambda j: 0, "look (number of allowed combinations)": lambda j: ROWS[j], "build (kept by which operations)": lambda j: KIND[j]}; res = {}; rng = random.Random(3)
def boot(a, b, w=None):
    q = []
    for _ in range(4000): s = rng.choices(ids, k=len(ids)); q.append(sum(a[i] for i in s)/sum(b[i] for i in s))
    q.sort(); return sum(a[i] for i in ids)/sum(b[i] for i in ids), q[20], q[-21]
print("bill as a multiple of the all-knowing solver's, mean over kinds of rule")
for c in PR:
    m = {w: {i: sum(ratio(i, n, d, c, w) for n, d in cells)/len(cells) for i in ids} for w in WAYS}; ch = {k: {i: sum(ratio(i, n, d, c, choose(i, n, d, c, f)) for n, d in cells)/len(cells) for i in ids} for k, f in KEYS.items()}; mean = lambda q, s=ids: sum(q[i] for i in s)/len(s)
    print(f"question = {c//3} looks |", ", ".join(f"{w} {mean(m[w]):.2f}" for w in WAYS)); bl, lo, bu = ch.values(); print("     chooser:", ", ".join(f"{k} {mean(q):.3f}" for k, q in ch.items()), "| blind/build %.3f [%.3f, %.3f]" % boot(bl, bu), "look/build %.3f [%.3f, %.3f]" % boot(lo, bu), "blind/look %.3f [%.3f, %.3f]" % boot(bl, lo))
    print("     by build:", " | ".join(f"{k}: best " + min(WAYS, key=lambda w: mean(m[w], s)) + f", blind {mean(bl, s):.2f}, look {mean(lo, s):.2f}, build {mean(bu, s):.2f}" for k in ("sums only", "sums and others", "comparing only", "none") for s in [[i for i in ids if KIND[i] == k]] if s))
print("largest bill of 'budget' against the all-knowing one, single puzzle:", round(max(b["budget"]/b["all-knowing"] for gs in G.values() for g in gs for c in PR for b in [bills(g, c)]), 2))
print("share of all skips that is seen by following / by probing as well / by equations, and looks of thinking per question")
for k in ("sums only", "sums and others", "comparing only", "none"):
    for n in sorted({n for n, _ in cells}):
        L = [x for (i, a, d), gs in G.items() if a == n and i in ids and KIND[i] == k for g in gs for x in g["log"]]; f = [x for x in L if x[0]]; o = [x for x in L if x[1] != "follow"]
        print(f"   {k:16s} n {n:3d}: skips {len(f)/len(L):.2f} of all questions; seen by following {sum(x[1] == 'follow' for x in f)/len(f):.3f}, + probing {sum(x[1] in ('follow', 'probe') for x in f)/len(f):.3f}, equations {sum(x[5] for x in f)/len(f):.3f}; looks per open question: probe {sum(x[3] for x in o)/max(1, len(o)):.1f}, search {sum(x[4] for x in o)/max(1, len(o)):.1f}, dearest {max([x[4] for x in o] or [0])}; open questions that turn out skippable {sum(x[0] for x in o)/max(1, len(o)):.3f}")
z = [i for i in range(len(O)) if len(O[i]) == 8][0]; q = [bills(g, 300) for k, gs in G.items() if k[0] == z for g in gs]; print("control, a rule that forbids nothing: skips", sum(x[0] for k, gs in G.items() if k[0] == z for g in gs for x in g["log"]), "| search against ask all at 100 looks", round(sum(x["search"] for x in q)/sum(x["ask all"] for x in q), 3))
