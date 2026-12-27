"""Six processes of experiments/shelf/world.py, each with ONE rule left open (a hole), several believable versions of it, and two settings.
run(kind, version, setting, r, S): one run; r is a random.Random; setting is "observed", "asked", "world" (the setting of world.py, for control only) or a dict of conditions.
In the settings all amounts, lengths and sums of money are in units of S. The two settings of a kind differ in one condition.
python3 -B holes1.py            all kinds, saved to holes1.json after every kind
python3 -B holes1.py KIND ...   only these kinds (the others in holes1.json are kept)
python3 -B holes1.py check      controls: the version that is world.py's own rule must give world.py's number at world.py's setting; S = 7 must give the same number per S"""
import bisect, json, os, random, sys
sys.dont_write_bytecode = True

# ---- the processes: everything is known but the rule at the place marked HOLE

def order(version, c, r, S, days=100000):
    """goods in stock.  Number: amount wanted but not there on the day, per day (counted once, on the day it is wanted)"""
    have = c["start"]*S; arrives = None; missed = 0; owed = 0
    for day in range(days):
        if arrives == day:                                      # ordered goods arrive in the morning
            have += c["amount ordered"]*S; arrives = None
            g = min(owed, have); owed -= g; have -= g           # (nothing is ever owed but in version "rest is owed")
        want = r.uniform(0, c["wanted per day, at most"]*S)
        if want <= have: have -= want
        elif version == "part is given": missed += want - have; have = 0                         # HOLE: more is wanted than is there
        elif version == "all or nothing": missed += want
        elif version == "rest is owed": missed += want - have; owed += want - have; have = 0
        else: raise ValueError(version)
        if have < c["order when below"]*S and arrives is None: arrives = day + c["days until delivery"]    # in the evening
    return missed/days

def land(version, c, r, S):
    """pieces of length S come down on a strip, one after another, each anywhere.  Number: length covered in the end"""
    L = c["strip"]*S; at = []                                   # left ends of the pieces lying there, sorted
    for _ in range(c["pieces"]):
        x = r.uniform(0, L - S)
        if version == "lies on top": bisect.insort(at, x); continue                              # HOLE: it comes down on one lying there
        lo = bisect.bisect_right(at, x - S); hi = bisect.bisect_left(at, x + S)                  # at[lo:hi] are the pieces it comes down on
        if lo == hi: at.insert(lo, x)
        elif version == "thrown away": pass
        elif version == "takes the place": at[lo:hi] = [x]
        elif version == "rolls off":
            if hi - lo == 1:                                    # (between two pieces there is no room for it)
                y = at[lo]
                if x > y: x = y + S; free = x <= L - S and (hi == len(at) or at[hi] >= x + S)
                else: x = y - S; free = x >= 0 and (lo == 0 or at[lo-1] + S <= x)
                if free: bisect.insort(at, x)
        else: raise ValueError(version)
    total = 0; end = 0
    for x in at: total += x + S - max(x, end); end = x + S      # what is covered twice counts once
    return total

def walk(version, c, r, S):
    """a walker on a line; a step takes S.  Number: time until it is so many places away from the start, on either side"""
    x = 0; d = r.choice([-1, 1]); t = 0; turned = 0             # turned: where it last turned round (the start, if it has not yet)
    while abs(x) < c["places away"]:
        if r.random() < c["chance to turn round before a step"]: d = -d; turned = x
        x += d; t += S
        if r.random() < c["chance to be put back after a step"]:                                 # HOLE: to where; it keeps its direction
            if version == "to the start": x = 0; turned = 0
            elif version == "one step back": x -= d
            elif version == "to the last turn": x = turned
            else: raise ValueError(version)
    return t

def fund(version, c, r, S):
    """a sum of which some is put at risk again and again.  Number: sum at the end"""
    x = S; first = c["first put at risk"]*S; b = first
    for _ in range(c["rounds at most"]):
        b = min(b, x)                                           # never more than there is
        won = r.random() < c["chance to gain as much again"]
        x += b if won else -b
        if x >= c["over when it has reached"]*S or x <= c["over when down to"]*S: break
        if version == "half of what is there": b = x/2                                           # HOLE: how much is put at risk next
        elif version == "always the same": b = first
        elif version == "double after a loss": b = first if won else 2*b
        elif version == "double after a gain": b = 2*b if won else first
        else: raise ValueError(version)
    return x

def tank(version, c, r, S, days=100000):
    """a tank; each day first something comes in, then something is used.  Number: amount lost per day"""
    level = 0; lost = 0; room = c["room"]*S
    for day in range(days):
        come = r.expovariate(1/(c["comes in per day, on average"]*S))
        if level + come <= room: level += come
        elif version == "runs over": lost += level + come - room; level = room                   # HOLE: more comes in than there is room for
        elif version == "turned away": lost += come
        elif version == "drained empty": lost += level + come; level = 0
        else: raise ValueError(version)
        level -= min(level, c["used per day"]*S)
    return lost/days

def offers(version, c, r, S):
    """offers one after another, each anywhere between 0 and S.  Number: value taken"""
    best = max(r.uniform(0, S) for _ in range(c["let go at first"])); later = 0
    for k in range(c["more offers at most"]):
        v = r.uniform(0, S)
        if v > best: return v                                   # the first one better than all before it is taken
        later = max(later, v)
    if version == "the last": return v                                                           # HOLE: none was better than all before it
    if version == "best of the later ones": return later
    if version == "nothing": return 0
    raise ValueError(version)

F = {"order": order, "land": land, "walk": walk, "fund": fund, "tank": tank, "offers": offers}

# ---- what is told and what is not

def two(known, name, world, observed, asked): return {k: {**known, name: v} for k, v in (("world", world), ("observed", observed), ("asked", asked))}
SETTINGS = {
 "order": two({"start": 4, "amount ordered": 4, "days until delivery": 3, "wanted per day, at most": 2}, "order when below", 2, 3.5, 1),
 "land": two({"strip": 400}, "pieces", 1200, 350, 2000),
 "walk": two({"places away": 6, "chance to turn round before a step": 1/4}, "chance to be put back after a step", 1/10, 1/12, 1/5),
 "fund": two({"first put at risk": 1/2, "rounds at most": 25, "chance to gain as much again": 0.35, "over when down to": 1/4}, "over when it has reached", None, 3, 5),
 "tank": two({"comes in per day, on average": 1, "room": 4}, "used per day", None, 1.25, 0.8),
 "offers": two({"let go at first": 3}, "more offers at most", 6, 10, 3)}
SETTINGS["fund"]["world"] = {"first put at risk": 1/2, "rounds at most": 20, "chance to gain as much again": 0.6, "over when down to": 1/4, "over when it has reached": 2}
SETTINGS["tank"]["world"] = {"comes in per day, on average": 1, "room": 2, "used per day": 1}
UNIT = {"order": "amount", "land": "length", "walk": "time", "fund": "money", "tank": "amount", "offers": "money"}
HOLE = {   # hole as an onlooker would say it, usual guess, versions
 "order": ("Nobody has written down what is done on a day when more is wanted than is there.", "part is given", {
   "part is given": "What is there is handed over, and the rest of the wish is dropped for good.",
   "all or nothing": "If the whole wish cannot be met, nothing is handed over that day; the wish is dropped for good and the goods stay in stock.",
   "rest is owed": "What is there is handed over, and the rest is owed and is handed over first thing when the next goods arrive (it still counts as missing on the day it was wanted, once)."}),
 "land": ("Nobody has written down what happens when a piece comes down on one that is lying there already.", "lies on top", {
   "lies on top": "It stays where it came down, across the other one, and what both cover counts once.",
   "thrown away": "The new piece is thrown away and the one lying there stays.",
   "takes the place": "The new piece stays where it came down, and every piece it came down on is taken away.",
   "rolls off": "It rolls off to the nearer side of the piece it came down on and lies right beside it if there is room, and is thrown away if there is not or if it came down on two pieces."}),
 "walk": ("After a step, also after the one that would have been the last, it is now and then put back (how often is known); nobody has written down to where. It then goes on in the direction it had.", "to the start", {
   "to the start": "It is put back to the start.",
   "one step back": "It is put back to where it was before this step, so that only this step is undone.",
   "to the last turn": "It is put back to the place where it last turned round, or to the start if it has not turned round yet."}),
 "fund": ("In the first round half of S is put at risk; nobody has written down how much is put at risk in the rounds after it (it is never more than there is).", "half of what is there", {
   "half of what is there": "In every round half of what is there at that moment is put at risk.",
   "always the same": "In every round the same sum as in the first one is put at risk.",
   "double after a loss": "After a loss twice as much as the last time is put at risk, after a gain the first sum again.",
   "double after a gain": "After a gain twice as much as the last time is put at risk, after a loss the first sum again."}),
 "tank": ("Nobody has written down what happens on a day when more comes in than there is still room for.", "runs over", {
   "runs over": "The tank is filled to the brim and only what does not fit is lost.",
   "turned away": "All that comes in on that day is turned away and lost, and the tank keeps what it had.",
   "drained empty": "The tank drains itself completely, and what was in it is lost together with all that came in on that day."}),
 "offers": ("Nobody has written down what is taken if none of the later offers was better than all before it (the offers let go at first are gone for good).", "the last", {
   "the last": "The last offer has to be taken.",
   "best of the later ones": "One goes back to the best of the offers that came after those let go at first.",
   "nothing": "No offer is taken, and the value is 0."})}

# ---- numbers

BATCH = {"order": 4, "land": 20, "walk": 20000, "fund": 100000, "tank": 4, "offers": 50000}
def run(kind, version, setting, r, S):
    return F[kind](version, setting if isinstance(setting, dict) else SETTINGS[kind][setting], r, S)
def number(kind, version, setting, S=1.0, seed="a", target=0.002, most=400):
    """mean per S and its standard error, in batches until the error is below target"""
    n = 0; a = 0.0; b = 0.0
    for k in range(most):
        for i in range(BATCH[kind]):
            q = run(kind, version, setting, R(kind, version, setting, seed, n), S)/S; n += 1; a += q; b += q*q
        m = a/n; e = (max(b/n - m*m, 0)/(n - 1))**.5
        if k >= 4 and e < target*m: break
    return m, e
_r = random.Random()
def R(*what): _r.seed("|".join(map(str, what))); return _r
def gap(m): m = list(m); return min(abs(a - b)/max(a, b) for i, a in enumerate(m) for b in m[:i])      # as in world.py
def one(kind):
    hole, usual, versions = HOLE[kind]; N = {}; worst = 0
    for v in versions:
        N[v] = {}
        for s in ("observed", "asked"):
            m, e = number(kind, v, s); N[v][s] = float(f"{m:.5g}"); worst = max(worst, e/m)
    o, a = (gap(N[v][s] for v in N) for s in ("observed", "asked"))
    print(f"{kind:7s} gaps {o:.1%} {a:.1%} | largest error {worst:.2%} |", "; ".join(f"{v} {x['observed']:.5g} -> {x['asked']:.5g} (x{x['asked']/x['observed']:.3f})" for v, x in N.items()), flush=True)
    return {"kind": kind, "hole": hole, "versions": [{"name": v, "rule": t} for v, t in versions.items()], "usual_guess": usual,
            "settings": {s: SETTINGS[kind][s] for s in ("observed", "asked")}, "unit": UNIT[kind], "numbers": N, "smallest_gap_observed": round(o, 4), "smallest_gap_asked": round(a, 4)}
def check():
    sys.path.insert(0, "/Users/overlord/Projects/AXIOM/experiments/shelf"); import world as W
    for kind, version, build in (("order", "part is given", 0), ("land", "thrown away", 0), ("land", "takes the place", 3), ("walk", "to the start", 1), ("fund", "half of what is there", 0), ("tank", "runs over", 0), ("offers", "the last", 0)):
        m, e = number(kind, version, "world"); w, f = W.value(kind, build, 1.0); z = (m - w)/(e*e + f*f)**.5
        print(f"{kind:7s} build {build}: here {m:.4f} +- {e:.4f}, world.py {w:.4f} +- {f:.4f}, {z:+.1f} errors apart", "ok" if abs(z) < 3.5 else "DIFFERS", flush=True)
    for kind in F:
        for v in HOLE[kind][2]:
            (m, e), (p, f) = (number(kind, v, "asked", S=s, seed=q, target=.004) for s, q in ((1.0, "b"), (7.0, "c"))); z = (m - p)/(e*e + f*f)**.5
            print(f"{kind:7s} {v}: S=1 {m:.4f}, S=7 {p:.4f}, {z:+.1f} errors apart", "ok" if abs(z) < 3.5 else "DIFFERS", flush=True)
if __name__ == "__main__":
    if sys.argv[1:] == ["check"]: check(); sys.exit()
    P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "holes1.json"); have = {x["kind"]: x for x in json.load(open(P))} if os.path.exists(P) else {}
    for kind in sys.argv[1:] or F:
        have[kind] = one(kind); json.dump([have[k] for k in F if k in have], open(P + ".new", "w"), indent=1); os.replace(P + ".new", P)
