"""The twelve processes of the stories (results/HOLE1/stories.json) as short programs in which the unknown place is open: ??? marks it.  c is the condition that changes.  Numbers in the units of the story"""
T = {
"row": '''def run(r, c):                                  # c: chance of being willing
    n = 3000; s = [0]*n                         # row of places, 1 = taken; the ends do not matter (the row is closed to a ring)
    order = list(range(n)); r.shuffle(order)
    for i in order:                             # first stage
        if r.random() < c and s[i-1] == 0 and s[(i+1) % n] == 0: s[i] = 1
    # second stage: empty places with exactly one taken place beside them are filled
    ???
    return sum(s)''',
"queue": '''def run(r, c):                                  # c: minutes needed for one who finds nobody there
    N = 20000; events = []; t = 0; k = 0        # events: (time, running number, time of FIRST arrival)
    for _ in range(N): t += r.expovariate(1/30); heapq.heappush(events, (t, k, t)); k += 1
    here = []; end = None; total = 0; served = 0      # here: [first arrival, minutes needed], in order; here[0] is being served until `end`
    while events or here:
        if here and (not events or end <= events[0][0]):      # the one in front is finished
            now = end; first, _ = here.pop(0); total += now - first; served += 1
            if here: end = now + here[0][1]
            continue
        now, _, first = heapq.heappop(events)
        if len(here) < 3:
            here.append([first, 20 if here else c])
            if len(here) == 1: end = now + c
        else:                                   # somebody comes and finds three there
            ???
    return total/served''',
"cut": '''def run(r, c):                                  # c: number of places at which it is broken at the same time
    total = 0; N = 20000; kept = N              # kept: number of rods from which a piece is kept (lower it if from some none is kept)
    for _ in range(N):
        x = 90; p = [0] + sorted(r.uniform(0, x) for _ in range(c)) + [x]; parts = sorted(b - a for a, b in zip(p, p[1:]))
        if parts[-1] <= 54: total += parts[-1]
        else:                                   # the longest part is longer than 54
            ???
    return total/kept''',
"merge": '''def run(r, c):                                  # c: number of groups at which it stops
    n = 2000; members = {i: [i] for i in range(n)}; ids = list(range(n)); group = list(range(n))      # ids: the groups there are; group[person]: the group a person is in
    def join(a, b):                             # group b goes into group a
        for q in members[b]: group[q] = a
        members[a] += members.pop(b); ids.remove(b)
    while len(ids) > c:
        # find the next two groups a and b (a != b)
        ???
        join(a, b)
    return sum(len(m) == 1 for m in members.values())''',
"news": '''def run(r, c):                                  # c: chance that one who hears it becomes a teller
    n = 5000; knows = [i < 250 for i in range(n)]; tellers = list(range(250)); telling = set(tellers)
    def stop(i): telling.discard(i); tellers.remove(i)       # i stops telling for good
    def start(i): telling.add(i); tellers.append(i)          # i becomes a teller
    while tellers:
        i = r.choice(tellers); j = r.randrange(n)
        if i == j: continue
        if not knows[j]:
            knows[j] = True
            if r.random() < c: start(j)
        else:                                   # teller i has turned to j, who knew it already (j may or may not be telling)
            ???
    return n - sum(knows)''',
"stock": '''def run(r, c):                                  # c: days for which loaves can be sold
    lots = [0.0]*c; waste = 0; N = 20000        # lots[0] is today's lot, lots[1] yesterday's ...
    for _ in range(N):
        waste += lots[-1]; lots = [40.0] + lots[:-1]         # morning: what is left of the lot that has had its last day is thrown away, a fresh one comes
        want = r.uniform(0, 80)
        # give out min(want, sum(lots)) from the lots
        ???
    return waste/N''',
"order": '''def run(r, c):                                  # c: mark below which one orders
    have = 200.0; due = None; missed = 0; N = 20000          # missed: wanted but not handed over on the day it is wanted
    for day in range(N):
        if due == day:                          # morning: the delivery comes
            have += 200; due = None
        want = r.uniform(0, 100)
        if want <= have: have -= want
        else:                                   # more is wanted than there is
            ???
        if have < c and due is None: due = day + 3
    return missed/N''',
"land": '''def run(r, c):                                  # c: number of logs dropped
    L = 1200; logs = []                         # left ends of the logs lying there, each 3 metres long
    for _ in range(c):
        x = r.uniform(0, L - 3); under = [y for y in logs if abs(y - x) < 3]      # the logs it comes down on
        if not under: logs.append(x)
        else:                                   # it comes down on one or more logs
            ???
    logs.sort(); total = 0; end = 0             # metres of track with wood on them (what is covered twice counts once)
    for x in logs: total += x + 3 - max(x, end); end = x + 3
    return total''',
"walk": '''def run(r, c):                                  # c: chance to be put back after a step
    total = 0; N = 2000
    for _ in range(N):
        x = 0; d = r.choice([-1, 1])            # place (the start is 0) and direction
        while abs(x) < 6:
            if r.random() < 1/4: d = -d         # it turns round
            x += d; total += 10
            if r.random() < c:                  # it is put back and keeps its direction d
                ???
    return total/N''',
"fund": '''def run(r, c):                                  # c: sum at which it is over
    total = 0; N = 20000
    for _ in range(N):
        x = 80.0; b = 40.0                      # what one has, what is put at risk in this round
        for k in range(25):
            won = r.random() < 0.35; x += b if won else -b
            if x <= 20 or x >= c: break
            # b for the next round
            ???
            b = min(b, x)                       # never more than there is
        total += x
    return total/N''',
"tank": '''def run(r, c):                                  # c: litres used per day
    level = 0.0; lost = 0; N = 20000
    for _ in range(N):
        rain = r.expovariate(1/60)
        if level + rain <= 240: level += rain
        else:                                   # more comes in than there is room for
            ???
        level -= min(level, c)
    return lost/N''',
"offers": '''def run(r, c):                                  # c: number of further offers at most
    total = 0; N = 20000
    for _ in range(N):
        first = [r.uniform(0, 500) for _ in range(3)]; later = []; got = None
        for _ in range(c):
            v = r.uniform(0, 500); later.append(v)
            if v > max(first): got = v; break   # higher than all before it: taken
        if got is None:                         # none of the further offers was higher than all before it
            ???
        total += got
    return total/N'''}
C = {"row": (.6, .35), "queue": (30, 60), "cut": (3, 1), "merge": (1400, 900), "news": (.4, .8), "stock": (2, 5), "order": (175, 50), "land": (350, 2000), "walk": (1/12, 1/5), "fund": (240, 400), "tank": (75, 48), "offers": (10, 3)}      # first and later condition
import json, sys, re
BAD = re.compile(r"\bimport\b|\bopen\b|\bexec\b|\beval\b|__|\bgetattr\b|\bglobals\b|\binput\b|\bos\b|\bsys\b")
def one(code, c, seconds, seed, target=.0025, goal=None, tol=.015):
    """mean of run() and its relative error, within a limit of computing time (own seconds, not the clock on the wall, so that other programs on the Mac do not make it less exact); runs in a process of its own"""
    import random, heapq, math, bisect, itertools, collections, time, builtins, statistics; from collections import deque, Counter, defaultdict
    if BAD.search(code): raise ValueError("forbidden word")
    ok = {k: getattr(builtins, k) for k in dir(builtins) if k not in ("open", "exec", "eval", "compile", "input", "__import__", "breakpoint", "globals", "locals", "vars", "getattr", "setattr", "delattr")}
    env = dict(__builtins__=ok, heapq=heapq, math=math, bisect=bisect, itertools=itertools, collections=collections, deque=deque, Counter=Counter, defaultdict=defaultdict, statistics=statistics, random=random); exec(code, env); clock = time.process_time; t = clock(); q = []
    while True:
        q.append(float(env["run"](random.Random(f"{seed}/{len(q)}"), c))); n = len(q); m = sum(q)/n
        if n >= 6:
            e = (sum((a - m)**2 for a in q)/(n - 1)/n)**.5; rel = e/abs(m) if m else 0.0
            if rel < target or clock() - t > seconds or goal and abs(m/goal - 1) > tol + 5*rel + .002: return m, rel, n      # with a goal: stop as soon as it is clear that the value lies outside the tolerance
        elif clock() - t > seconds: return m, None, n
if __name__ == "__main__":                      # one program: {"code", "c", "seconds", "seed"} on standard input
    import resource; a = json.load(sys.stdin); resource.setrlimit(resource.RLIMIT_CPU, (int(a["seconds"]*2 + 20),)*2)
    try: print(json.dumps(one(a["code"], a["c"], a["seconds"], a["seed"], a.get("target", .0025), a.get("goal"))))
    except BaseException as e: print(json.dumps(dict(error=f"{type(e).__name__}: {e}"[:200])))
