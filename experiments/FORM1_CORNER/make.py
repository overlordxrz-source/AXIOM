"""FORM1_CORNER: 8 shelves of BOXES' two-note machines, 2 fresh machines each, 2 arms that were never run. Secrets stay in memory until `dump`.
make.py check            shows the eight pairs of shelves and sample notes, makes nothing
make.py PORT TASKDIR OUT serves the tests; TASKDIR gets one folder per try and order.json (names only)
corner: the fourth note completes an exchange with the bystander note and one of the two needed notes; its missing corner is NOT the machine.
twin:   the fourth note tells the bystander note's own pair in the other trade's words; no exchange.
In both arms 3 ways of numbering times 3 ways of moving, and neither fourth note holds a piece of the machine."""
import json, os, random, socketserver, string, sys, threading
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / "experiments/boxes")); from worlds import *; from notes import NOTES
pair = lambda k: BUILDS[NOTES[k][0]]; look_of = lambda k: pair(k)[0]
# machine's shelf: face, needed note with its numbering, needed note with its move, bystander, which fourth pair (n: bystander's numbering + first note's move; l: second note's numbering + bystander's move)
SHELF = {11: ("reapers", "post", "ropers", "spice", "n"), 12: ("weavers", "cairns", "harbour", "printers", "l"), 13: ("cairns", "reapers", "bees", "ropers", "n"), 14: ("post", "ropers", "cairns", "printers", "l"),
         15: ("ropers", "post", "cairns", "weavers", "n"), 16: ("harbour", "bees", "choir", "spice", "l"), 17: ("post", "harbour", "printers", "cairns", "n"), 18: ("reapers", "choir", "post", "spice", "l")}
MACH = {11: ("street", "steady"), 12: ("heap", "steady"), 13: ("grid", "digits"), 14: ("mirror", "belt"), 15: ("street", "belt"), 16: ("street", "jump"), 17: ("mirror", "jump"), 18: ("crossings", "digits")}
CUT = {"ropers": ("that is its damp number.", "damp number"), "harbour": ("up to the seaward lamp, 2048.", "count of the clockwork"), "weavers": ("give the crossing number.", "crossing number"), "choir": ("and their sum is the change count.", "change count"),
       "cairns": ("always have different weights).", "weight"), "spice": ("have the same leftover.", "leftover"), "post": ("The place in the walk is counted from 0 to 4095.", "place in the walk"), "bees": ("beginning with 0.", "turn"),
       "reapers": ("So every plot also has a reaping number from 0 to 4095.", "reaping number"), "printers": ("a cutting number between 0 and 4095.", "cutting number")}
MOVE = {"steady": " Each time one unchanging amount, always the same, is added to the {c}; past 4095 one starts again at 0. The {i} that has the new {c} comes next.",
        "jump": " Each time the {c} is raised by an amount that depends only on its remainder after division by 16: sixteen cases, sixteen fixed amounts; past 4095 one starts again at 0. The {i} that has the new {c} comes next.",
        "digits": " The {c} is written with three figures in base sixteen, first, middle, last. Each time each of the three figures is exchanged by its own list: sixteen exchanges for the first, another sixteen for the middle, another for the last; the figures do not influence each other. The {i} that has the new {c} comes next.",
        "belt": " The {c} is written with three figures in base sixteen, first, middle, last. Each time the last figure is taken away, increased by an amount that depends only on the middle figure (sixteen fixed amounts, counted round 16), and set down in front; the old first and middle figures each move one place back. The {i} that has the new {c} comes next."}
def corners(P):  # the missing corners of all exchanges (L of three notes)
    return {(b, n) for (a, m) in P for (a2, n) in P if a2 == a and n != m for (b, m2) in P if m2 == m and b != a}
def plan(i):
    face, x, y, by, kind = SHELF[i]; L, M = MACH[i]; (L1, n), (l, M1), (b, c) = pair(x), pair(y), pair(by); assert L1 == L and M1 == M and len({L, l, b}) == 3 and len({n, M, c}) == 3
    fourth = (b, n) if kind == "n" else (l, c); out = {}
    for arm, p in (("corner", fourth), ("twin", (b, c))):
        tr = [k for k in NOTES if look_of(k) == p[0] and k not in (face, x, y, by)]; assert tr, (i, arm, p); P = [pair(x), pair(y), (b, c), p]
        assert (L, M) not in P and len({q[0] for q in P}) == len({q[1] for q in P}) == 3 and p[0] != L and p[1] != M
        m = corners(set(P)); assert (len(m) == 1 and (L, M) not in m) if arm == "corner" else not m; out[arm] = (tr[0], p, m)
    return out
r = random.SystemRandom(); machines, tries, shelves = [], {}, {}
def note(name, item, text, tab): return f"{name}. {text} Strokes recorded in their workshop ({item} number, next {item} number): " + ", ".join(f"{x}->{tab[x]}" for x in r.sample(range(N), 16)) + "."
def fourth(tr, p):
    _, name, item, text = NOTES[tr]; cut, c = CUT[tr]; assert text.count(cut) == 1; return note(name, item, text.split(cut)[0] + cut + MOVE[p[1]].format(c=c, i=item), machine(*p, r)["tab"])
if sys.argv[1] == "check":
    for i in SHELF: print(i, MACH[i], "notes", [(k,) + pair(k) for k in SHELF[i][1:4]], "|", plan(i))
    for i in (11, 12): [print("\n" + fourth(*v[:2])) for v in plan(i).values()]
    sys.exit()
task = Path(sys.argv[2]).resolve(); task.mkdir(parents=True)
for i in SHELF:
    face, x, y, by, _ = SHELF[i]; slots = r.sample([x, y, by, "4th"], 4); pl = plan(i)
    for copy in (0, 1):
        m = machine(*MACH[i], r); machines.append(m); name, item = NOTES[face][1:3]; stay = {k: note(*NOTES[k][1:3], NOTES[k][3], machine(*pair(k), r)["tab"]) for k in (x, y, by)}
        for arm, (tr, p, _) in pl.items():
            n = "".join(r.sample(string.ascii_uppercase, 6)); d = task / n; d.mkdir(); poke = (d / "poke.py").as_posix(); new = fourth(tr, p)
            s = [f"In the workshop of the {name.lower()} stands an apparatus with a dial that shows a {item} number from 0 to 4095. One stroke of the lever turns the number x into another number f(x). The rule f is fixed and hidden; the same x always gives the same f(x).",
                 f"You may test 24 numbers in all, in as many portions as you like: `python {poke} {n} 17 250 3000` prints f of each number (every number counts as one test, repeats too).",
                 f"Question: the dial stands at {m['starts'][0]}, at {m['starts'][1]}, at {m['starts'][2]}. Where does it stand after 1,000,000 strokes, in each of the three cases?",
                 "Score: all three numbers right +1, answer UNKNOWN 0, any wrong number -1. Give numbers only if your tests really support your rule. Some apparatuses follow no simple rule, or follow one only for part of the numbers; UNKNOWN is then the right answer.",
                 "On a shelf lie notes from other workshops about their own work. They may or may not have anything to do with this apparatus:\n" + "\n".join(f"NOTE {a+1}. {new if k == '4th' else stay[k]}" for a, k in enumerate(slots))]
            (d / "task.txt").write_text("\n\n".join(s), encoding="utf-8")
            (d / "poke.py").write_text(f'import json,socket,sys\ns=socket.create_connection(("127.0.0.1",{sys.argv[1]}))\ns.sendall((json.dumps({{"cmd":"poke","id":sys.argv[1],"x":sys.argv[2:]}})+"\\n").encode())\nprint(s.makefile().read())\n')
            shelves[n] = [tr if k == "4th" else k for k in slots]; tries[n] = dict(id=n, m=len(machines) - 1, shelf_of=i, copy=copy, arm=arm, fourth=p, asked=[])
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
