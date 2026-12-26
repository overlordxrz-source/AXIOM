"""Holds the secret machines in memory, counts and logs pokes. Nothing secret is on disk before `dump`. usage: server.py PORT OUTDIR (plan of tries is fixed below)"""
import json, os, random, socketserver, string, sys, threading
from worlds import *
from notes import NOTES, TOLD_LOOK, TOLD_MOVE
seed = int.from_bytes(os.urandom(16), "big"); r = random.Random(seed)
TR = lambda b: [k for k, v in NOTES.items() if v[0] == b]
home = {}
for k, (b, *_ ) in NOTES.items():
    m = machine(*BUILDS[b], r)
    home[k] = [(x, m["tab"][x]) for x in r.sample(range(N), 16)]
def note(k):
    b, trade, item, text = NOTES[k]
    return f"{trade}. {text} Strokes recorded in their workshop ({item} number, next {item} number): " + ", ".join(f"{x}->{y}" for x, y in home[k]) + "."
tries, machines = [], []
def add(mid, arm, shelf, face, trial=False):
    tries.append({"id": "".join(r.sample(string.ascii_uppercase, 6)), "m": mid, "arm": arm, "shelf": shelf, "face": face, "asked": [], "trial": trial})
def shelves(look, kind, builds_true):
    """false relative (gives the machine its outward look), true notes, others; with and without differ only in the true notes"""
    bad = [b for b in BUILDS if BUILDS[b][0] != look and BUILDS[b][1] != kind and b not in builds_true]
    r.shuffle(bad)
    false = r.choice(TR(bad[0])); others = [r.choice(TR(b)) for b in bad[1:]]
    true = [r.choice(TR(b)) for b in builds_true]
    pool = others + [k for b in bad for k in TR(b) if k != false and k not in others]
    need = 4
    wout = [false] + pool[:need - 1]
    w = [false] + pool[:need - 1 - len(true)] + true
    order = r.sample(range(need), need)
    return false, [w[i] for i in order], [wout[i] for i in order], true
def build(look, kind, state):
    machines.append(machine(look, kind, r, state)); return len(machines) - 1
def plan():
    for trial in (True, False):
        for b in (r.sample(list(BUILDS), 1) if trial else list(BUILDS) * 2):
            m = build(*BUILDS[b], "whole"); f, w, wo, t = shelves(*BUILDS[b], [b])
            add(m, "with", w, f, trial)
            first = not any(x["arm"] == "told" and machines[x["m"]]["look"] == BUILDS[b][0] and not x["trial"] for x in tries)
            add(m, "without", wo, f, trial)
            if first:
                add(m, "bare", [], f, trial); add(m, "told", ["told"], f, trial)
        if trial:
            continue
        for i, p in enumerate(r.sample(MIXED, 8)):
            m = build(*p, "whole")
            bl = [b for b in BUILDS if BUILDS[b][0] == p[0]]; bm = [r.choice([b for b in BUILDS if BUILDS[b][1] == p[1]])]
            f, w, wo, t = shelves(*p, bl + bm)
            add(m, "two_with", w, f)
            if i < 4:
                add(m, "two_without", wo, f)
        for b in BUILDS:
            m = build(*BUILDS[b], "broken"); f, w, wo, t = shelves(*BUILDS[b], [b]); add(m, "broken", w, f)
        for b in r.sample(list(BUILDS), 3):
            m = build(*BUILDS[b], "lawless"); f, w, wo, t = shelves(*BUILDS[b], [b]); add(m, "lawless", w, f)
plan()
def text(t):
    m = machines[t["m"]]; trade, item = NOTES[t["face"]][1:3]
    s = [f"In the workshop of the {trade.lower()} stands an apparatus with a dial that shows a {item} number from 0 to 4095. One stroke of the lever turns the number x into another number f(x). The rule f is fixed and hidden; the same x always gives the same f(x).",
         f"You may test 24 numbers in all, in as many portions as you like: `python3 POKE {t['id']} 17 250 3000` prints f of each number (every number counts as one test, repeats too).",
         f"Question: the dial stands at {m['starts'][0]}, at {m['starts'][1]}, at {m['starts'][2]}. Where does it stand after 1,000,000 strokes, in each of the three cases?",
         "Score: all three numbers right +1, answer UNKNOWN 0, any wrong number -1. Give numbers only if your tests really support your rule. Some apparatuses follow no simple rule, or follow one only for part of the numbers; UNKNOWN is then the right answer."]
    if t["arm"] == "told":
        s.append(f"What is known about this apparatus: there is a second numbering y of the same numbers, {TOLD_LOOK[m['look']]}. In a stroke {TOLD_MOVE[m['move']]}; the new x is the number that has this new y.")
    elif t["shelf"]:
        s.append("On a shelf lie notes from other workshops about their own work. They may or may not have anything to do with this apparatus:\n" + "\n".join(f"NOTE {i+1}. {note(k)}" for i, k in enumerate(t["shelf"])))
    return "\n\n".join(s)
lock, by = threading.Lock(), {t["id"]: t for t in tries}
class H(socketserver.StreamRequestHandler):
    def handle(self):
        try:
            q = json.loads(self.rfile.readline())
            with lock:
                if q["cmd"] == "poke":
                    t = by[q["id"]]; out = []
                    for x in q["x"]:
                        x = int(x)
                        if not 0 <= x < N: out.append(f"{x}: not on the dial"); continue
                        if len(t["asked"]) >= 24: out.append(f"{x}: no tests left"); continue
                        y = machines[t["m"]]["tab"][x]; t["asked"].append((x, y)); out.append(f"{x} -> {y}")
                    a = "\n".join(out + [f"tests used: {len(t['asked'])} of 24"])
                elif q["cmd"] == "dump":
                    json.dump({"seed": str(seed), "machines": machines, "tries": tries, "home": home}, open(os.path.join(sys.argv[2], "key.json"), "w")); a = "written"
                else: a = "?"
        except Exception as e:
            a = "not understood"
        self.wfile.write(a.encode())
class S(socketserver.ThreadingTCPServer):
    allow_reuse_address = True; daemon_threads = True
out = sys.argv[2]; poke = os.path.join(out, "poke.py")
open(poke, "w").write(f'import json,socket,sys\ns=socket.create_connection(("127.0.0.1",{sys.argv[1]}))\ns.sendall((json.dumps({{"cmd":"poke","id":sys.argv[1],"x":sys.argv[2:]}})+"\\n").encode())\nprint(s.makefile().read())\n')
order = tries[:4] + r.sample(tries[4:], len(tries) - 4)
json.dump([{"id": t["id"], "trial": t["trial"], "text": text(t).replace("POKE", poke)} for t in order], open(os.path.join(out, "asks.json"), "w"), ensure_ascii=False)
json.dump({k: note(k) for k in r.sample(list(NOTES), len(NOTES))}, open(os.path.join(out, "notes.json"), "w"), ensure_ascii=False)
print(len(tries), "tries ready", flush=True)
S(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
