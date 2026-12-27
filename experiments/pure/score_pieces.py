"""score_pieces.py KEY.json OUT1.json [OUT2.json ...]: share of single look-ups right, each judged from the pair the solver itself wrote before"""
import json, re, sys
K = {x["id"]: x for x in json.load(open(sys.argv[1]))}; good = n = whole = tries = 0
def step(k, s, c):
    p = k["p"]; a, b = s; x, y = (a + k["k"]*b) % p, (a + k["m"]*b) % p; d = pow(k["m"] - k["k"], -1, p)
    if k["part"][c] == "x": x = k["T"][c][x]
    else: y = k["T"][c][y]
    b = (y - x)*d % p; return ((x - k["k"]*b) % p, b)
for f in sys.argv[2:]:
    o = json.load(open(f)); o = o["result"] if isinstance(o, dict) and "result" in o else o; o = json.loads(o) if isinstance(o, str) else o
    for q in o:
        k = K[q["id"]]; s = t = tuple(k["start"]); row = []; tries += 1; L = (q["r"] or {}).get("shown", [])
        for i, c in enumerate(q["seq"]):
            n += 1; t = step(k, t, c); z = tuple(map(int, re.findall(r"\d+", L[i])[:2])) if i < len(L) else None; ok = z is not None and z == step(k, s, c); good += ok; row.append(ok); s = z or s
        whole += s == t; print(q["id"], k["world"], q["seq"], "".join("." if r else "X" for r in row), "end right" if s == t else "end WRONG")
print(f"single look-ups right {good} of {n}; whole sequences ending right {whole} of {tries}")
