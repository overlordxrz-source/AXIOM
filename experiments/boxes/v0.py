"""v0 with structures written by the model from the notes. usage: v0.py STRUCTURES.json N [KEY.json] ; STRUCTURES = {note: source}; without a file name 'ref' our own structures stand in (control of this program)"""
import collections, json, random, sys
import layer
from worlds import *
from notes import NOTES
from layer import MOVERS, solve
def load(src):
    env = {}; exec(src, env); return env["look"], dict(slots=env["slots"], learn=env["learn"], move=env["move"])
if sys.argv[1] == "ref":
    S = {k: (LOOK[BUILDS[v[0]][0]], MOVERS[BUILDS[v[0]][1]]) for k, v in NOTES.items()}
else:
    S = {}
    for k, src in json.load(open(sys.argv[1])).items():
        try: S[k] = load(src)
        except Exception as e: print("note", k, "does not run:", type(e).__name__)
n = int(sys.argv[2]); r = random.Random(77)
memo = {}
raw = layer.tables
def cached(looks):   # the same look is tabulated once
    for k, f in looks.items():
        if k not in memo: memo[k] = raw({k: f}).get(k)
    return {k: memo[k] for k in looks if memo[k]}
layer.tables = cached
TR = lambda b: [k for k, v in NOTES.items() if v[0] == b]
def faithful(k):
    """does the structure of note k describe machines of its build with fresh constants, stroke by stroke?"""
    if k not in S or not cached({k: S[k][0]}): return "way of looking is not one-to-one" if k in S else "does not run"
    m = machine(*BUILDS[NOTES[k][0]], r); c = layer.Cand((k, k), memo[k], S[k][1])
    for x in r.sample(range(N), 3000): c.see(x, m["tab"][x])
    if c.dead: return f"contradicted: {c.dead[1]}"
    return "right" if len(c.mem) <= 64 and all(c.foretell(x) == m["tab"][x] for x in range(N)) else f"no contradiction, but {len(c.mem)} entries / does not foretell"
def shelf(look, kind, trues):
    bad = [b for b in BUILDS if BUILDS[b][0] != look and BUILDS[b][1] != kind]
    r.shuffle(bad); pool = [r.choice(TR(b)) for b in bad]; pool += [k for b in bad for k in TR(b) if k not in pool]
    return pool[:4 - len(trues)] + [r.choice(TR(b)) for b in trues]
def one(m, notes, combine=True):
    notes = [k for k in notes if k in S]
    a, name, why = solve(lambda x: m["tab"][x], m["starts"], {k: S[k][0] for k in notes}, {k: S[k][1] for k in notes}, r, pairs=None if combine else [(k, k) for k in notes])
    return "right" if a and list(a) == m["far"] else "UNKNOWN" if a is None else "WRONG", name, why
def cell(title, pairs, state, trues, combine=True, n=n):
    c, per = collections.Counter(), collections.defaultdict(collections.Counter)
    for p in pairs:
        for _ in range(n):
            m = machine(*p, r, state); v = one(m, shelf(*p, trues(p)), combine)[0]; c[v] += 1; per[p][v] += 1
    t = sum(c.values()); print(f"{title:66s}", {k: f"{v} ({100*v/t:.0f}%)" for k, v in sorted(c.items())})
    return per
b1 = lambda p: [b for b in BUILDS if BUILDS[b] == p]
half1 = lambda p: [b for b in BUILDS if BUILDS[b][0] == p[0]]
half2 = lambda p: [r.choice([b for b in BUILDS if BUILDS[b][1] == p[1]])]
if __name__ == "__main__":
    good = 0
    for k in NOTES:
        f = faithful(k); good += f == "right"; print(f"note {k:9s} build {NOTES[k][0]} {BUILDS[NOTES[k][0]]}: {f}")
    print("notes turned into a right structure:", good, "of", len(NOTES))
    one_, none = list(BUILDS.values()), lambda p: []
    cell("one note, on the shelf", one_, "whole", b1)
    cell("one note, NOT on the shelf (nothing carries over)", one_, "whole", none)
    per = cell("two notes, both on the shelf", MIXED, "whole", lambda p: half1(p) + half2(p))
    print("     per pair:", {f"{a}+{b}": per[(a, b)]["right"] for a, b in per}, "of", n)
    cell("two notes, both on the shelf, layer may NOT combine", MIXED, "whole", lambda p: half1(p) + half2(p), combine=False)
    cell("two notes, only the way of looking on the shelf", MIXED, "whole", half1)
    cell("two notes, only the way of moving on the shelf", MIXED, "whole", half2)
    cell("broken twin, one note on the shelf", one_, "broken", b1)
    cell("broken twin, both notes on the shelf", MIXED, "broken", lambda p: half1(p) + half2(p))
    cell("lawless", one_, "lawless", b1)
    if len(sys.argv) > 3:
        K = json.load(open(sys.argv[3])); c = collections.defaultdict(collections.Counter)
        for t in K["tries"]:
            if not t["trial"] and t["arm"] not in ("bare", "told"):
                v, name, why = one(K["machines"][t["m"]], t["shelf"]); c[t["arm"]][v] += 1
        print("the very machines and shelves of solver 1:", {k: dict(v) for k, v in c.items()})
