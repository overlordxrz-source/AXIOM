"""One missing rule ("hole") for each of six kinds of process of experiments/shelf/world.py: row, queue, cut, merge, news, stock.
run(kind, version, setting, r, S) is one run and gives the number itself (divide by S); setting is a dictionary, see HOLES.
python3 -B holes0.py check          every function, at a setting and rule that world.py has too, against world.py's own program
python3 -B holes0.py count [KIND..] the numbers at both settings, written to holes0.json after every kind"""
import heapq, json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))

def row(version, setting, r, S):
    p = setting["chance that a place asked is willing"]
    s = [0]*S; beside = lambda i: s[i-1] + s[(i+1) % S]
    order = list(range(S)); r.shuffle(order)
    for i in order:                                        # each place is asked once, in random order
        if r.random() < p and beside(i) == 0: s[i] = 1     # taken if willing and neither place beside it is taken
    # then empty places with exactly one taken place beside them are filled.  HOLE: in what order that goes
    if version == "one after another":
        for i in range(S):
            if s[i] == 0 and beside(i) == 1: s[i] = 1      # along the row, each looks at how things stand when its turn comes
    else:
        while True:
            now = [i for i in range(S) if s[i] == 0 and beside(i) == 1]
            for i in now: s[i] = 1                         # all at the same moment
            if version == "once, together" or not now: break
            assert version == "round after round"
    return sum(s)                                          # places taken in the end

def queue(version, setting, r, S, arrivals=40000):
    gap, most, first = setting["average time between arrivals, in S"], setting["most there at a time"], setting["serving time for one who finds nobody there, in S"]
    coming = []; t = 0
    for n in range(arrivals): t += r.expovariate(1/(gap*S)); coming.append((t, n, t))    # (when, running number, first arrival)
    n = arrivals; there = []; outside = []; end = None; total = 0; served = 0            # there: [first arrival, serving time], in order
    while coming or there:
        if there and (not coming or end <= coming[0][0]):  # the one in front is finished
            now = end; came, _ = there.pop(0); total += now - came; served += 1
            if outside: there.append((outside.pop(0), S if there else first*S))
            if there: end = now + there[0][1]
            continue
        now, _, came = heapq.heappop(coming)
        if len(there) < most:
            there.append((came, S if there else first*S))  # serving takes S, but longer for one who finds nobody there
            if len(there) == 1: end = now + there[0][1]
        # HOLE: what becomes of one who finds the place full
        elif version == "goes for good": pass
        elif version == "waits outside": outside.append(came)
        elif version == "comes back": heapq.heappush(coming, (now + 5*S, n, came)); n += 1
        else: raise ValueError(version)
    return total/served                                    # average time from (first) arrival to end of service, of those who were served

def cut(version, setting, r, S):
    n, limit = setting["cuts made at the same time"], setting["longest piece allowed, in S"]*S
    x = S
    while True:
        c = [0] + sorted(r.uniform(0, x) for _ in range(n)) + [x]                        # the cuts, each anywhere
        parts = sorted(b - a for a, b in zip(c, c[1:]))
        if parts[-1] <= limit: return parts[-1]            # the longest part is kept, if it is no longer than allowed
        # HOLE: what is done if the longest part is still too long
        if version == "cut again": x = parts[-1]
        elif version == "trimmed": return limit
        elif version == "next longest": return [a for a in parts if a <= limit][-1]      # there is one: only one part can be longer than S/2
        else: raise ValueError(version)

def merge(version, setting, r, S):
    f = setting["groups left at the end, as a share of S"]
    size = [1]*S; member = [[i] for i in range(S)]; group = list(range(S))               # group[i]: the group person i is in
    alive = list(range(S)); place = list(range(S)); singles = S
    alone = list(range(S)); r.shuffle(alone)
    while len(alive) > S*f:                                # until so many groups are left
        # HOLE: how the two groups that join are found
        if version == "any two groups": i, j = r.sample(alive, 2)
        elif version == "two persons meet":
            i, j = group[r.randrange(S)], group[r.randrange(S)]
            if i == j: continue
        elif version == "smallest first":
            while alone and size[alone[-1]] != 1: alone.pop()
            if not alone: return 0                         # no single one left, and none ever comes back
            i = alone[-1]; j = r.choice(alive)
            if i == j: continue
        else: raise ValueError(version)
        if size[j] > size[i]: i, j = j, i
        singles -= (size[i] == 1) + (size[j] == 1); size[i] += size[j]; size[j] = 0      # they become one group
        for a in member[j]: group[a] = i
        member[i] += member[j]; member[j] = []
        last = alive.pop()
        if last != j: alive[place[j]] = last; place[last] = place[j]
    return singles                                         # single ones left

def news(version, setting, r, S):
    start, q = setting["share who know it at first, and tell"], setting["chance that one who hears it becomes a teller"]
    knows = [i < S*start for i in range(S)]; tellers = [i for i in range(S) if knows[i]]; place = {a: k for k, a in enumerate(tellers)}
    def stop(i):
        k = place.pop(i); last = tellers.pop()
        if last != i: tellers[k] = last; place[last] = k
    while tellers:
        i = r.choice(tellers); j = r.randrange(S)          # one of the tellers turns to anybody at random
        if i == j: continue
        if not knows[j]:
            knows[j] = True
            if r.random() < q: place[j] = len(tellers); tellers.append(j)
            continue
        # HOLE: who stops telling when a teller turns to somebody who knew it already
        if version == "the teller stops": stop(i)
        elif version == "both stop":
            stop(i)
            if j in place: stop(j)
        elif version == "only a silent one stops him":
            if j not in place: stop(i)
        else: raise ValueError(version)
    return S - sum(knows)                                  # how many never hear of it

def stock(version, setting, r, S, days=60000):
    D = setting["days until a lot is thrown away"]
    lots = [0]*D; waste = 0                                # what is left of today's lot, yesterday's, ...
    for _ in range(days):
        waste += lots[-1]; lots = [S] + lots[:-1]          # each morning a fresh lot of S comes; what has been there D days is thrown away
        want = r.uniform(0, 2*S)                           # that day anything between nothing and 2 S is wanted; what is not there is not made up later
        # HOLE: from which lot it is given out
        if version == "the same share of every lot":
            left = 1 - min(1, want/sum(lots)); lots = [a*left for a in lots]; continue
        for i in {"oldest first": range(D-1, -1, -1), "freshest first": range(D)}[version]:
            g = min(want, lots[i]); lots[i] -= g; want -= g
    return waste/days                                      # thrown away per day, on average

KIND = dict(row=row, queue=queue, cut=cut, merge=merge, news=news, stock=stock)
def run(kind, version, setting, r, S): return KIND[kind](version, setting, r, S)

def two(known, name, observed, asked): return {"observed": {**known, name: observed}, "asked": {**known, name: asked}}
HOLES = [
 dict(kind="row", hole="After the round of asking, empty places with exactly one taken place beside them get filled as well. Nobody has written down in what order that goes, and whether a place filled just now already counts for the one beside it.",
      versions=[dict(name="once, together", rule="All empty places that have exactly one taken place beside them at the end of the asking are filled at the same moment, and that is the end of it."),
                dict(name="one after another", rule="One goes along the row once, place by place, and fills an empty place if exactly one of the two beside it is taken at that moment, places filled just before included."),
                dict(name="round after round", rule="All empty places with exactly one taken place beside them are filled at the same moment, then one looks again and does the same, until there is no such place left.")],
      usual_guess="once, together", settings=two({}, "chance that a place asked is willing", 0.6, 0.35), unit="count"),
 dict(kind="queue", hole="At most three can be there at a time, the one being served included. Nobody has written down what somebody does who comes and finds three there.",
      versions=[dict(name="goes for good", rule="Who finds three there goes away and never comes back; only those who were served are counted."),
                dict(name="waits outside", rule="Who finds three there waits outside and moves in, in order of arrival, as soon as one of the three has been served; the time outside counts."),
                dict(name="comes back", rule="Who finds three there goes away and tries again 5 S later, as often as needed; the time counts from the first arrival.")],
      usual_guess="goes for good", settings=two({"average time between arrivals, in S": 1.5, "most there at a time": 3}, "serving time for one who finds nobody there, in S", 1.5, 3), unit="time"),
 dict(kind="cut", hole="A piece is cut at random places and the longest part is wanted, but it must not be longer than allowed. Nobody has written down what is done when the longest part is still too long.",
      versions=[dict(name="cut again", rule="The longest part is cut again in the same way, and so on, until the longest part of a cutting is no longer than allowed."),
                dict(name="trimmed", rule="The longest part is shortened to exactly the greatest length allowed."),
                dict(name="next longest", rule="The part that is too long is put aside and the longest of the other parts is taken.")],
      usual_guess="cut again", settings=two({"longest piece allowed, in S": 0.6}, "cuts made at the same time", 3, 1), unit="length"),
 dict(kind="merge", hole="S single ones join into groups, always two groups into one, until a certain number of groups is left. Nobody has written down how the two groups that join next are found.",
      versions=[dict(name="any two groups", rule="Any two of the groups there are join, a single one counting as a group, all equally likely, whatever their size."),
                dict(name="two persons meet", rule="Two members are drawn from all S, each equally likely, and their groups join; if they are in the same group already, nothing happens and two others are drawn."),
                dict(name="smallest first", rule="Each time one of the smallest groups there are joins any other group, all others equally likely.")],
      usual_guess="any two groups", settings=two({}, "groups left at the end, as a share of S", 0.7, 0.45), unit="count"),
 dict(kind="news", hole="Tellers pass a piece of news on to anybody they happen to turn to. Nobody has written down who stops telling when a teller turns to somebody who knew it already.",
      versions=[dict(name="the teller stops", rule="The teller stops for good, and nothing changes for the other one."),
                dict(name="both stop", rule="The teller stops for good, and so does the other one if he was still telling."),
                dict(name="only a silent one stops him", rule="The teller stops for good only if the other one is not telling (any more, or never did); if both are still telling, both go on.")],
      usual_guess="the teller stops", settings=two({"share who know it at first, and tell": 0.05}, "chance that one who hears it becomes a teller", 0.4, 0.8), unit="count"),
 dict(kind="stock", hole="Every morning a fresh lot comes in, and what has been there too long is thrown away. Nobody has written down from which lot the goods are given out during the day.",
      versions=[dict(name="oldest first", rule="The oldest lot is given out first, then the next oldest, and so on."),
                dict(name="freshest first", rule="The freshest lot is given out first, then the next freshest, and so on."),
                dict(name="the same share of every lot", rule="It is all one mixed heap: of every lot that is there the same share is given out.")],
      usual_guess="oldest first", settings=two({"wanted per day": "anything between nothing and 2 S, equally likely"}, "days until a lot is thrown away", 2, 5), unit="amount"),
]
BIG = {"row": 2000, "merge": 2000, "news": 2000}           # where things are counted the number per S does not depend on S once S is large
MOST = {"queue": 150, "stock": 400, "cut": 1500000}

def number(kind, version, setting, seed, aim=0.001, S=None):
    """mean per S and its standard error; a pilot fixes how many runs are made, and is then not used"""
    S = S or BIG.get(kind, 1.0); few = 2000 if kind == "cut" else 12
    def stat(tag, n):
        q = [run(kind, version, setting, random.Random(f"{seed}/{kind}/{version}/{tag}/{i}"), S)/S for i in range(n)]
        m = sum(q)/n; return m, (sum((a - m)**2 for a in q)/(n - 1))**.5
    m, sd = stat("pilot", few)
    if sd == 0: return m, 0.0, few
    n = min(MOST.get(kind, 2000), max(few, int((sd/m/aim)**2) + 1)); m, sd = stat("main", n)
    return m, sd/n**.5, n
def gap(x): x = list(x); return min(abs(a - b)/max(a, b) for i, a in enumerate(x) for b in x[:i])

def check():
    """controls: (kind, version, setting, build of world.py that is the same process); and one that must NOT agree"""
    sys.path.insert(0, "/Users/overlord/Projects/AXIOM/experiments/shelf"); import world as W
    q = {"average time between arrivals, in S": 1, "most there at a time": 3, "serving time for one who finds nobody there, in S": 2}
    for kind, version, setting, build, same in [
        ("row", "once, together", {"chance that a place asked is willing": 1}, 1, True), ("row", "one after another", {"chance that a place asked is willing": 1}, 1, False),
        ("queue", "goes for good", q, 0, True), ("queue", "goes for good", {**q, "most there at a time": 6}, 1, True), ("queue", "comes back", {**q, "average time between arrivals, in S": 1.5}, 0, False),
        ("cut", "cut again", {"cuts made at the same time": 2, "longest piece allowed, in S": 1/6}, 0, True), ("cut", "cut again", {"cuts made at the same time": 2, "longest piece allowed, in S": 1/2}, 2, True), ("cut", "trimmed", {"cuts made at the same time": 2, "longest piece allowed, in S": 1/2}, 2, False),
        ("merge", "any two groups", {"groups left at the end, as a share of S": .5}, 3, True), ("merge", "two persons meet", {"groups left at the end, as a share of S": .5}, 3, False),
        ("news", "the teller stops", {"share who know it at first, and tell": .05, "chance that one who hears it becomes a teller": 1}, 1, True), ("news", "both stop", {"share who know it at first, and tell": .05, "chance that one who hears it becomes a teller": 1}, 1, False),
        ("stock", "freshest first", {"days until a lot is thrown away": 3}, 1, True), ("stock", "oldest first", {"days until a lot is thrown away": 3}, 3, True), ("stock", "the same share of every lot", {"days until a lot is thrown away": 3}, 3, False)]:
        S = W.BIG.get(kind, 1.0); a, ea, _ = number(kind, version, setting, "check", .002); b, eb = W.value(kind, build, S, seed=7); b /= S; eb /= S
        z = abs(a - b)/(ea**2 + eb**2)**.5; ok = (z < 4 and abs(a - b)/b < .015) == same
        print(f"{kind:6s} {version:28s} build {build}: mine {a:.4f}+-{ea:.4f}  world.py {b:.4f}+-{eb:.4f}  z {z:6.1f}  should {'agree' if same else 'differ'}: {'ok' if ok else 'WRONG'}", flush=True)

def count(kinds):
    out = os.path.join(HERE, "holes0.json"); done = json.load(open(out)) if os.path.exists(out) else []
    for h in HOLES:
        if kinds and h["kind"] not in kinds: continue
        t = time.time(); N = {}; E = {}
        for v in h["versions"]:
            for w in ("observed", "asked"):
                m, e, n = number(h["kind"], v["name"], h["settings"][w], "holes0/" + w); N.setdefault(v["name"], {})[w] = round(m, 5); E[v["name"], w] = (e/m, n)
        rec = dict(h, numbers=N, smallest_gap_observed=round(gap(x["observed"] for x in N.values()), 4), smallest_gap_asked=round(gap(x["asked"] for x in N.values()), 4))
        done = [x for x in done if x["kind"] != h["kind"]] + [rec]; done.sort(key=lambda x: list(KIND).index(x["kind"]))
        json.dump(done, open(out + ".part", "w"), indent=1); os.replace(out + ".part", out)
        print(f"{h['kind']}: smallest gap observed {rec['smallest_gap_observed']:.1%}, asked {rec['smallest_gap_asked']:.1%}   ({time.time()-t:.0f} s)")
        for v, x in N.items(): print(f"   {v:28s} observed {x['observed']:.4f} (+-{E[v,'observed'][0]:.2%}, {E[v,'observed'][1]} runs)  asked {x['asked']:.4f} (+-{E[v,'asked'][0]:.2%}, {E[v,'asked'][1]} runs)  asked/observed {x['asked']/x['observed']:.3f}", flush=True)
if __name__ == "__main__": check() if sys.argv[1:2] == ["check"] else count(sys.argv[2:])
