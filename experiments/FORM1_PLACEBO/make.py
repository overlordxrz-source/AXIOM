"""FORM1_PLACEBO: 8 shelves of BOXES' two-note machines, 2 fresh machines each, 2 arms. Secrets stay in memory until `dump`.
make.py check            shows which placebo notes are possible, makes nothing
make.py PORT TASKDIR OUT serves the tests; TASKDIR gets one folder per try and order.json (names only)"""
import json, os, random, socketserver, string, sys, threading
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "experiments/boxes")); from worlds import *; from notes import NOTES
src = (ROOT / "experiments/boxes/next_make.py").read_text(encoding="utf-8"); ns = {}; exec(src[src.index("CLOSE = {"):src.index("if what ==")], ns); CLOSE = ns["CLOSE"]
K = json.load(open(ROOT / "results/BOXES/key.json")); OLD = [t for t in K["tries"] if t["arm"] == "two_with"]
pair = lambda k: BUILDS[NOTES[k][0]]
def ell(ps, new):   # does the new pair stand in an L of three notes (one way of looking with two moves, one of them with two ways of looking)?
    P = set(ps) | {new}
    return any((a, n) in P and (b, m) in P and len({(a, m), (a, n), (b, m)} & {new}) for (a, m) in P for (_, n) in P if n != m for (b, _) in P if b != a)
def options(t):
    i = t["m"]; off, tr, l, mv = CLOSE[i][:4]; L, M = K["machines"][i]["look"], K["machines"][i]["move"]; rest = [k for k in t["shelf"] if k != off]; ps = [pair(k) for k in rest]; out = []
    assert ell(ps, (l, mv))                                                # the real closing note does stand in one
    for j, c in CLOSE.items():
        p, q = c[2:4]
        if c[1] in rest + [off, t["face"]] or p in (L, l) or q == M or (q == mv and i != 11) or (p, q) in ps or ell(ps, (p, q)): continue
        out.append((j, c[1], p, q, sum((p == a) + (q == b) for a, b in ps)))   # on shelf 11 nothing is possible unless the move of the closing note may return (still no L of three). last: pieces it shares with the notes that stay
    return out
if sys.argv[1] == "check":
    for t in OLD: print(t["m"], K["machines"][t["m"]]["look"], K["machines"][t["m"]]["move"], "| stays", [pair(k) for k in t["shelf"] if k != CLOSE[t["m"]][0]], "| closes", CLOSE[t["m"]][1:4], "| placebo", options(t))
    sys.exit()
r = random.SystemRandom(); machines, tries, shelves = [], {}, {}
def note(name, item, text, tab): return f"{name}. {text} Strokes recorded in their workshop ({item} number, next {item} number): " + ", ".join(f"{x}->{tab[x]}" for x in r.sample(range(N), 16)) + "."
def closing(j):
    _, tr, l, mv, cut, move = CLOSE[j]; _, name, item, text = NOTES[tr]; assert text.count(cut) == 1; return note(name, item, text.split(cut)[0] + cut + move, machine(l, mv, r)["tab"])
PICK = json.load(open(Path(__file__).with_name("placebo.json"))); task, folder = Path(sys.argv[2]).resolve(), None; task.mkdir(parents=True)
for t in OLD:
    i = t["m"]; off = CLOSE[i][0]; j = PICK[str(i)]; assert j in [o[0] for o in options(t)]
    for copy in (0, 1):
        m = machine(K["machines"][i]["look"], K["machines"][i]["move"], r); machines.append(m); name, item = NOTES[t["face"]][1:3]
        stay = {k: note(*NOTES[k][1:3], NOTES[k][3], machine(*pair(k), r)["tab"]) for k in t["shelf"] if k != off}
        for arm, c in (("square", i), ("placebo", j)):
            n = "".join(r.sample(string.ascii_uppercase, 6)); d = task / n; d.mkdir(); poke = (d / "poke.py").as_posix(); new = closing(c)
            s = [f"In the workshop of the {name.lower()} stands an apparatus with a dial that shows a {item} number from 0 to 4095. One stroke of the lever turns the number x into another number f(x). The rule f is fixed and hidden; the same x always gives the same f(x).",
                 f"You may test 24 numbers in all, in as many portions as you like: `python {poke} {n} 17 250 3000` prints f of each number (every number counts as one test, repeats too).",
                 f"Question: the dial stands at {m['starts'][0]}, at {m['starts'][1]}, at {m['starts'][2]}. Where does it stand after 1,000,000 strokes, in each of the three cases?",
                 "Score: all three numbers right +1, answer UNKNOWN 0, any wrong number -1. Give numbers only if your tests really support your rule. Some apparatuses follow no simple rule, or follow one only for part of the numbers; UNKNOWN is then the right answer.",
                 "On a shelf lie notes from other workshops about their own work. They may or may not have anything to do with this apparatus:\n" + "\n".join(f"NOTE {a+1}. {new if k == off else stay[k]}" for a, k in enumerate(t["shelf"]))]
            (d / "task.txt").write_text("\n\n".join(s), encoding="utf-8")
            (d / "poke.py").write_text(f'import json,socket,sys\ns=socket.create_connection(("127.0.0.1",{sys.argv[1]}))\ns.sendall((json.dumps({{"cmd":"poke","id":sys.argv[1],"x":sys.argv[2:]}})+"\\n").encode())\nprint(s.makefile().read())\n')
            shelves[n] = [CLOSE[c][1] if k == off else k for k in t["shelf"]]; tries[n] = dict(id=n, m=len(machines) - 1, shelf_of=i, copy=copy, arm=arm, note_from=c, asked=[])
# order: in every block of four one try of four different shelves, two of each arm
def order():
    for _ in range(10 ** 6):
        left = r.sample(list(tries.values()), 32); B = []
        while left:
            b = []
            for t in left:
                if len(b) < 4 and t["shelf_of"] not in [x["shelf_of"] for x in b] and sum(x["arm"] == t["arm"] for x in b) < 2: b.append(t)
            if len(b) < 4: break
            B.append([t["id"] for t in b]); left = [t for t in left if t not in b]
        if len(B) == 8: return B
json.dump(order(), open(task / "order.json", "w")); lock = threading.Lock()
class H(socketserver.StreamRequestHandler):
    def handle(self):
        try:
            q = json.loads(self.rfile.readline())
            with lock:
                if q["cmd"] == "poke":
                    t = tries[q["id"]]; o = []
                    for x in map(int, q["x"]):
                        if not 0 <= x < N: o.append(f"{x}: not on the dial")
                        elif len(t["asked"]) >= 24: o.append(f"{x}: no tests left")
                        else: y = machines[t["m"]]["tab"][x]; t["asked"].append((x, y)); o.append(f"{x} -> {y}")
                    a = "\n".join(o + [f"tests used: {len(t['asked'])} of 24"])
                elif q["cmd"] == "count": a = json.dumps({k: len(t["asked"]) for k, t in tries.items()})
                elif q["cmd"] == "dump": json.dump(dict(machines=machines, shelves=shelves, tries=list(tries.values())), open(sys.argv[3], "x")); a = "written"
                else: a = "?"
        except Exception: a = "not understood"
        self.wfile.write(a.encode())
class S(socketserver.ThreadingTCPServer): daemon_threads = True
print("ready", flush=True); S(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
