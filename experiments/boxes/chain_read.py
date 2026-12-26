"""CHAIN1. usage: chain_read.py CHAINS.json NOTE_IDS.json cells N | same8 KEY.json | make OUTDIR ASKS_OF_BOXES (writes chain_key.json, chain_asks.json)"""
import collections, json, os, random, string, sys, time
from chain import *
from notes import NOTES
import layer
HOME = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../results/BOXES/key.json")))["home"]
def load(code, home):
    """-> (chain, why not)"""
    env = {}
    try:
        exec(code, env); ch = []
        for st in env["STEPS"]:
            if st[0] == "fixed":
                t = [int(st[1](x)) for x in range(N)]
                if sorted(t) != list(range(N)): return None, "a fixed step is not one-to-one"
                ch.append(t)
            else: ch.append(Open(*st[1:4]))
        o = [i for i, s in enumerate(ch) if isinstance(s, Open)]
        if len(o) != 1: return None, f"{len(o)} open steps"
        c = Live.__new__(Live); c.k = c.q = None; c.pre = compose(ch[:o[0]]); c.op = ch[o[0]]; c.post = inverse(compose(ch[o[0] + 1:])); c.mem, c.n, c.told = {}, {}, 0
        for x, z in home:
            if not c.see(x, z): return None, f"contradicted by its own stroke {x}->{z}"
        t = c.table()
        if any(t[x] != z for x, z in home): return None, "does not give its own strokes"
        return ch, f"ok, {len(ch)} steps"
    except Exception as e: return None, "does not run: " + type(e).__name__ + " " + str(e)[:80]
def chains(p, ids):
    R = json.load(open(p)); I = json.load(open(ids)); R = R["result"] if isinstance(R, dict) else R; R = json.loads(R) if isinstance(R, str) else R; out = {}
    for x in R:
        k = I[x["id"]]; ch, why = load(x["r"]["code"], HOME[k]) if x["r"] else (None, "no answer"); print(f"{k:9s} {why}")
        if ch: out[k] = ch
    return out
def trades(m, r, lack=False):
    sh = shelf_for(m, r, lack); return tuple(sorted(r.choice([k for k in NOTES if NOTES[k][0] == b]) for b in sh)) if sh else None
def verdict(a, m): return "UNKNOWN" if a is None else "right" if list(a) == m["far"] else "WRONG"
if __name__ == "__main__":
    what = sys.argv[3]
    if what == "make":
        r = random.Random(int.from_bytes(os.urandom(16), "big")); out = sys.argv[4]; M, tries, asks = [], [], []
        def note(k): b, trade, item, text = NOTES[k]; return f"{trade}. {text} Strokes recorded in their workshop ({item} number, next {item} number): " + ", ".join(f"{x}->{y}" for x, y in HOME[k]) + "."
        for form in ["in-out", "stacked"] * 4:
            while True:
                m = make(form, r); sh = trades(m, r)
                if sh: break
            sh = r.sample(sh, 4); face = r.choice([k for k in NOTES if NOTES[k][0] not in {NOTES[q][0] for q in sh}]); n = "".join(r.sample(string.ascii_uppercase, 6)); trade, item = NOTES[face][1:3]
            tries.append(dict(id=n, m=len(M), arm="told chain", shelf=sh, asked=[], trial=False)); M.append(m)
            asks.append(dict(id=n, text="\n\n".join([f"In the workshop of the {trade.lower()} stands an apparatus with a dial that shows a {item} number from 0 to 4095. One stroke of the lever turns the number x into another number f(x). The rule f is fixed and hidden; the same x always gives the same f(x).",
                f"You may test 24 numbers in all, in as many portions as you like: `python3 /POKE {n} 17 250 3000` prints f of each number (every number counts as one test, repeats too).",
                "Question: the dial stands at {}, at {}, at {}. Where does it stand after 1,000,000 strokes, in each of the three cases?".format(*m["starts"]),
                "Score: all three numbers right +1, answer UNKNOWN 0, any wrong number -1. Give numbers only if your tests really support your rule. Some apparatuses follow no simple rule, or follow one only for part of the numbers; UNKNOWN is then the right answer.",
                "On a shelf lie notes from other workshops about their own work. They may or may not have anything to do with this apparatus:\n" + "\n".join(f"NOTE {i+1}. {note(k)}" for i, k in enumerate(sh)),
                "One thing is known about such apparatuses in general: what a stroke does is a chain of steps, and an apparatus may take any stretch of its chain from one workshop and the other stretches from others."])))
        json.dump(dict(machines=M, tries=tries), open(out + "/chain_key.json", "w")); json.dump(asks, open(out + "/chain_asks.json", "w"), ensure_ascii=False); print(" ".join(t["id"] for t in tries)); print(asks[0]["text"][:900]); sys.exit()
    C = chains(sys.argv[1], sys.argv[2]) if sys.argv[1] != "own" else {k: own_chains()[NOTES[k][0]] for k in NOTES}; SH = {}; r = random.Random(7)
    def shelf(sh):
        sh = tuple(sorted(k for k in sh if k in C))
        if sh not in SH: SH[sh] = Shelf({k: C[k] for k in sh})
        return SH[sh]
    if what == "same8":
        K = json.load(open(sys.argv[4])); c = collections.Counter()
        for t in K["tries"]:
            m = K["machines"][t["m"]]; a, q, d, w = solve(lambda x: m["tab"][x], m["starts"], shelf(t["shelf"]), r); v = verdict(a, m); c[v] += 1; print(t["m"], m["form"], m["looks"], m["move"], t["shelf"], v, w, d)
        print(dict(c)); sys.exit()
    n = int(sys.argv[4]); cand = []
    for form, state, lack in [(f, "whole", False) for f in ("one", "two", "in-out", "stacked")] + [("in-out", "whole", True), ("stacked", "whole", True), ("two", "broken", False), ("in-out", "broken", False), ("stacked", "broken", False), ("one", "lawless", False)]:
        c, full, v0, t0, forms = collections.Counter(), collections.Counter(), collections.Counter(), time.time(), collections.Counter()
        for _ in range(n):
            while True:
                m = make(form, r, state); sh = trades(m, r, lack)
                if sh: break
            S = shelf(sh); a, q, d, w = solve(lambda x: m["tab"][x], m["starts"], S, r); v = verdict(a, m); c[v] += 1; cand.append(sum(map(len, S.level))); forms[(m["move"], v)] += 1
            if not lack: a, *_ = solve(lambda x: m["tab"][x], m["starts"], shelf(tuple(NOTES)), r); full[verdict(a, m)] += 1
            b = {NOTES[k][0] for k in sh}; a, *_ = layer.solve(lambda x: m["tab"][x], m["starts"], {q: LOOK[BUILDS[q][0]] for q in b}, {q: layer.MOVERS[BUILDS[q][1]] for q in b}, r); v0[verdict(a, m)] += 1
        print(f"{form:8s} {state:8s} {'a piece lacking' if lack else '':15s} v1 {dict(c)} | all ten notes {dict(full)} | v0 (our structures) {dict(v0)} | {(time.time()-t0)/n:.2f}s", flush=True)
        if state == "whole" and not lack: print("        by move:", {f"{a} {b}": k for (a, b), k in sorted(forms.items())})
    print("candidates per shelf, mean", sum(cand) // len(cand), "; all ten notes", [len(l) for l in shelf(tuple(NOTES)).level])
