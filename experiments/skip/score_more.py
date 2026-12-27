"""Looked at AFTER the label of SKIP1 was read; nothing here changes it.  python3 score_more.py FILES"""
import io, contextlib, os, sys
b = io.StringIO()
with contextlib.redirect_stdout(b): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "score.py")).read())
print("1. where in the table does knowing the build help most?  blind/build per size, density and price, mean over kinds, eight largest")
q = []
for c in PR:
    for n, d in cells: x = [sum(ratio(i, n, d, c, choose(i, n, d, c, f)) for i in ids)/len(ids) for f in KEYS.values()]; q.append((round(x[0]/x[2], 3), round(x[0]/x[1], 3), n, d, c//3))
print("   (blind/build, blind/look, things, conditions per thing, price)", sorted(q, reverse=True)[:8])
print("2. one habit for all: follow; probe only if a question costs 1,000 looks or more; ask all if it costs 1")
for c in PR: w = "ask all" if c == 3 else "follow" if c < 3000 else "probe"; v = sorted(sum(ratio(i, n, d, c, w) for n, d in cells)/len(cells) for i in ids); print(f"   price {c//3:5d}: {w:8s} mean {sum(v)/len(v):.3f}, dearest kind {v[-1]:.2f}, kinds above 1.10: {sum(x > 1.1 for x in v)} of {len(v)}")
print("3. 'budget' against all-knowing: largest single bill per price", {c//3: round(max(x["budget"]/x["all-knowing"] for gs in G.values() for g in gs for x in [bills(g, c)]), 2) for c in PR})
def whole(g, c):
    """following under the budget too: it is dropped for good once it has cost more than it saved plus one question per thing asked so far (rent or buy for the whole puzzle)"""
    L = g["log"]; spent = 3*g["pre"]; saved = 0; t = 0; on = 3*g["pre"] <= c*len(L); t = min(3*g["pre"], c*len(L))
    for j, x in enumerate(L):
        if on and x[1] == "follow": saved += c; continue
        t += c
        if on: t += 3*x[2]; spent += 3*x[2]
        if spent > saved + c*len(L): on = False
    return t
print("   following itself stopped once it has cost as much as asking everything: largest single bill against the all-knowing one", {c//3: round(max(whole(g, c)/bills(g, c)["all-knowing"] for gs in G.values() for g in gs), 2) for c in PR})
print("4. all kinds of build equally frequent instead of all rules: blind/build", {c//3: round(sum(sum(sum(ratio(i, n, d, c, choose(i, n, d, c, KEYS["blind"])) for n, d in cells) for i in s)/len(s) for s in Z)/sum(sum(sum(ratio(i, n, d, c, choose(i, n, d, c, lambda j: KIND[j])) for n, d in cells) for i in s)/len(s) for s in Z), 3) for Z in [[[i for i in ids if KIND[i] == k] for k in set(KIND)]] for c in PR})
