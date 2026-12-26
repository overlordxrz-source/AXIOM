"""STUDY1: accept or throw out what the model found, then open new machines. usage: study_read.py RESULTS.json KEY.json N [OUT.json] | fake (positive and negative control)"""
import collections, json, random, sys
import layer
from worlds import *
from layer import MOVERS, solve
def accept(src, tab):
    """-> (structure or None, why). Whole table foretold, at most 64 entries, one-to-one"""
    env = {}
    try:
        exec(src, env); mv = dict(slots=env["slots"], learn=env["learn"], move=env["move"]); t = layer.tables({"a": env["look"]})
        if not t: return None, "look is not one-to-one or fails"
        c = layer.Cand(("a", "a"), t["a"], mv)
        for x in range(N): c.see(x, tab[x])
        if c.dead: return None, f"contradicted at {c.dead[0]}: {c.dead[1]}"
        if len(c.mem) > 64: return None, f"{len(c.mem)} entries"
        if any(c.foretell(x) != tab[x] for x in range(N)): return None, "does not foretell"
        return (env["look"], mv), f"accepted, {len(c.mem)} entries"
    except Exception as e: return None, "does not run: " + type(e).__name__
def main(R, key, n, out=None):
    S, src = {}, {}
    for x in sorted(R, key=lambda x: x["k"]):
        k = key[x["id"]]; r_ = x["r"] or {"found": False, "code": "", "rule": "no answer"}
        st, why = accept(r_["code"], k["tab"]) if r_["code"].strip() else (None, "nothing handed in")
        print(f"try {x['k']} {k['look']}+{k['move']}: said found={r_['found']} -> {why} | {r_['rule'][:170]}")
        if st and k["build"] not in S: S[k["build"]] = st; src[k["build"]] = r_["code"]
    print("\nfound and accepted:", {b: BUILDS[b] for b in sorted(S)}); r = random.Random(99)
    if out: json.dump(src, open(out, "w"), indent=1)
    if not S: return
    looks, movers = {b: s[0] for b, s in S.items()}, {b: s[1] for b, s in S.items()}; T = layer.tables(looks); layer.tables = lambda l: T
    hl, hm = {BUILDS[b][0] for b in S}, {BUILDS[b][1] for b in S}
    same = [BUILDS[b] for b in S]; new = [p for p in ALL if p[0] in hl and p[1] in hm and p not in same and p in MIXED]
    lack = [p for p in ALL if p not in new and p not in same and not (p[0] in hl and (p[1] in hm or p[1] == "steady" and "jump" in hm)) and p != ("mirror", "digits")]
    def cell(title, pairs, state, combine=True):
        c, per = collections.Counter(), collections.defaultdict(collections.Counter)
        for p in pairs:
            for _ in range(n):
                m = machine(*p, r, state); a, name, why = solve(lambda x: m["tab"][x], m["starts"], looks, movers, r, pairs=None if combine else [(b, b) for b in S])
                v = "right" if a and list(a) == m["far"] else "UNKNOWN" if a is None else "WRONG"; c[v] += 1; per[p][v] += 1
        t = sum(c.values()); print(f"{title:58s}", {k: f"{v} ({100*v/t:.1f}%)" for k, v in sorted(c.items())} if t else "no such machine"); return per
    cell("a  same build, fresh constants", same, "whole")
    per = cell("b  pairs never seen together", new, "whole"); print("     ", {f"{x}+{y}": per[(x, y)]["right"] for x, y in per}, "of", n)
    cell("   the same, layer may not combine", new, "whole", False)
    cell("c  a piece is lacking", lack, "whole"); cell("d  broken twins of a", same, "broken"); cell("d  broken twins of b", new, "broken"); cell("e  lawless", same, "lawless")
if __name__ == "__main__":
    if sys.argv[1] == "fake":
        r = random.Random(4); key, R = {}, []
        P = "def look(x): return %s\n"; J = "def slots(y): return [y%16]\ndef learn(y,z): return {y%16:(z-y)%4096}\ndef move(y,m): return (y+m[y%16])%4096\n"; D = "def slots(y): return [(0,y>>8),(1,y>>4&15),(2,y&15)]\ndef learn(y,z): return dict(zip(slots(y),(z>>8,z>>4&15,z&15)))\ndef move(y,m): a,b,c=slots(y); return m[a]<<8|m[b]<<4|m[c]\n"
        G, Z = P % "x^(x>>1)", P % "x//2 if x%2==0 else 4095-x//2"
        for i, b, code in (("U", "B", G + J), ("V", "D", Z + D), ("W", "E", P % "x" + "def slots(y): return [y]\ndef learn(y,z): return {y:z}\ndef move(y,m): return m[y]\n"), ("X", "A", G + J)):
            m = machine(*BUILDS[b], r); key[i] = dict(build=b, look=m["look"], move=m["move"], tab=m["tab"]); R.append(dict(id=i, k=1, r=dict(found=True, code=code, rule="made up")))
        main(R, key, 40)
    else:
        o = json.load(open(sys.argv[1])); o = o["result"] if isinstance(o, dict) else o; main(json.loads(o) if isinstance(o, str) else o, json.load(open(sys.argv[2])), int(sys.argv[3]), *sys.argv[4:5])
