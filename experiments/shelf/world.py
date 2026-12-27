"""SHELF1's made-up world: 12 kinds of process, 4 builds each. The text of a build is the very program that is run; the writer of a story sees that text and never the number.
python3 world.py count OUT   (long-run number of every build, in units of its own scale S)"""
import json, random, sys, os
from concurrent.futures import ProcessPoolExecutor
# kind: (what S is, base text, [changes: (old, new), ...] of builds 1 to 3)
W = {
"row": ("count", """
s = [0]*S                                  # S places in a long row
order = list(range(S)); r.shuffle(order)
for i in order:                            # each place is asked once, in random order
    if s[i-1] + s[(i+1)%S] <= 1: s[i] = 1  # taken unless both places beside it are taken
k = [s[i-1] + s[(i+1)%S] for i in range(S)]
for i in range(S):                         # then, all at the same moment
    if s[i] == 1 and k[i] == 1: s[i] = 0   # taken places with exactly one taken place beside them are given up
return sum(s)                              # places taken in the end
""", [[("<= 1: s[i] = 1  # taken unless both places beside it are taken", "== 0: s[i] = 1  # taken only if neither place beside it is taken"), ("if s[i] == 1 and k[i] == 1: s[i] = 0   # taken places with exactly one taken place beside them are given up", "if s[i] == 0 and k[i] == 1: s[i] = 1   # empty places with exactly one taken place beside them are filled")],
      [("k[i] == 1: s[i] = 0   # taken places with exactly one taken place beside them are given up", "k[i] == 0: s[i] = 0   # taken places with no taken place beside them are given up")],
      [("if s[i] == 1 and k[i] == 1: s[i] = 0   # taken places with exactly one taken place beside them are given up", "s[i] = 1 if k[i] == 1 else 0           # a place is now taken exactly if one of the two beside it was taken")]]),
"queue": ("time", """
t = 0; leave = []; total = 0; n = 0
for _ in range(40000):
    t += r.expovariate(1/S)                # arrivals at random moments, S apart on average
    leave = [e for e in leave if e > t]
    if len(leave) >= 3: continue           # who finds three there (the one being served included) goes away for good
    work = S if leave else 2*S             # serving takes S, but twice as long for one who finds nobody there
    leave.append((leave[-1] if leave else t) + work)   # one at a time, in order of arrival
    total += leave[-1] - t; n += 1
return total/n                             # average time from arrival to end of service, of those who stayed
""", [[(">= 3: continue           # who finds three there", ">= 6: continue           # who finds six there")],
      [("work = S if leave else 2*S             # serving takes S, but twice as long for one who finds nobody there", "work = S/2 if leave else S             # serving takes S, but half as long for one who finds somebody there")],
      [(">= 3: continue           # who finds three there (the one being served included) goes away for good", ">= 1 and r.random() < 1/2: continue    # who finds anybody there goes away for good in half of the cases"), ("work = S if leave else 2*S             # serving takes S, but twice as long for one who finds nobody there", "work = S                               # serving takes S")]]),
"cut": ("length", """
x = S
while x > S/6:                             # stop as soon as the piece is no longer than a sixth of S
    a, b = sorted([r.uniform(0, x), r.uniform(0, x)])      # two cuts at the same time, each anywhere
    x = sorted([a, b-a, x-b])[2]           # keep the longest of the three parts
return x                                   # length of the piece at the end, on average
""", [[("[2]           # keep the longest", "[1]           # keep the middle-sized one")],
      [("x > S/6:                             # stop as soon as the piece is no longer than a sixth of S", "x > S/2:                             # stop as soon as the piece is no longer than half of S")],
      [("x > S/6:                             # stop as soon as the piece is no longer than a sixth of S", "x > S/2:                             # stop as soon as the piece is no longer than half of S"), ("[2]           # keep the longest", "[1]           # keep the middle-sized one")]]),
"merge": ("count", """
g = [1]*S                                  # S single ones, each a group of its own
while len(g) > S/2:                        # until half as many groups are left
    i, j = r.sample(range(len(g)), 2)      # two groups, every group equally likely
    if g[i] > 1 and g[j] > 1: continue     # two groups that both have more than one member do not join
    g[i] += g[j]; g[j] = g[-1]; g.pop()    # otherwise they become one group
return g.count(1)                          # single ones left
""", [[("if g[i] > 1 and g[j] > 1: continue     # two groups that both have more than one member do not join", "if g[i] + g[j] > 3: continue           # groups that would have more than three members together do not join")],
      [("len(g) > S/2:                        # until half as many groups are left", "len(g) > S*2/3:                      # until two thirds as many groups are left")],
      [("    if g[i] > 1 and g[j] > 1: continue     # two groups that both have more than one member do not join\n", ""), ("g[i] += g[j]; g[j] = g[-1]; g.pop()    # otherwise they become one group", "g[i] += g[j]; g[j] = g[-1]; g.pop()    # they become one group")]]),
"news": ("count", """
knows = [i < S/20 for i in range(S)]; active = [i for i in range(S) if knows[i]]; bad = {}     # one in twenty knows it at first, and tells
while active:
    i = r.choice(active); j = r.randrange(S)               # one of the tellers turns to anybody at random
    if not knows[j]:
        knows[j] = True; active.append(j)     # who did not know it becomes a teller too
    else:
        bad[i] = bad.get(i, 0) + 1
        if bad[i] == 2: active.remove(i)   # a teller stops for good after meeting the second one who knew already
return S - sum(knows)                      # how many never hear of it
""", [[("        bad[i] = bad.get(i, 0) + 1\n        if bad[i] == 2: active.remove(i)   # a teller stops for good after meeting the second one who knew already", "        if j in active and j != i: active.remove(j)        # the one who was told in vain stops telling, if still a teller\n        elif i in active: active.remove(i)                 # if that one had stopped before, the teller stops")],
      [("; active.append(j)     # who did not know it becomes a teller too", "\n        if r.random() < 1/4: active.append(j)              # who did not know it becomes a teller too, but only in one of four cases")],
      [("if bad[i] == 2: active.remove(i)   # a teller stops for good after meeting the second one who knew already", "if bad[i] == 1: active.remove(i)   # a teller stops for good after meeting the first one who knew already"), ("; bad = {}     # one in twenty knows it at first, and tells", "; bad = {}     # one in twenty knows it at first, and tells\nknows = [k or r.random() < 1/6 for k in knows]         # of the others one in six knows it beforehand too, but does not tell")]]),
"walk": ("time", """
x = 0; d = r.choice([-1, 1]); t = 0
while abs(x) < 6:                          # until it is six places away from the start, on either side
    if r.random() < 1/4: d = -d            # before each step it turns round in one of four cases
    x += d; t += S                         # a step takes S
return t                                   # time needed, on average
""", [[("    x += d; t += S                         # a step takes S", "    x += d; t += S                         # a step takes S\n    if r.random() < 1/10: x = 0            # after each step it is put back to the start in one of ten cases")],
      [("abs(x) < 6:                          # until it is six places away from the start, on either side", "abs(x) < 9:                          # until it is nine places away from the start, on either side")],
      [("if r.random() < 1/4: d = -d            # before each step it turns round in one of four cases", "if r.random() < 3/4: d = -d            # before each step it turns round in three of four cases")]]),
"offers": ("money", """
seen = [r.uniform(0, S) for _ in range(3)] # offers come one after another, each anywhere between 0 and S; the first three are let go
for k in range(6):                         # at most six more come
    v = r.uniform(0, S)
    if v > sorted(seen)[-1]: return v      # the first one better than all before it is taken
    seen.append(v)
return v                                   # if none was, the last one has to be taken.  Value taken, on average
""", [[("v > sorted(seen)[-1]: return v      # the first one better than all before it is taken", "v < sorted(seen)[0]: return v       # the first one lower than all before it is taken"), ("range(6):                         # at most six more come", "range(2):                         # at most two more come")],
      [("v > sorted(seen)[-1]: return v      # the first one better than all before it is taken", "v < seen[-1]: return v              # the first one lower than the one directly before it is taken")],
      [("v > sorted(seen)[-1]: return v      # the first one better than all before it is taken", "v > seen[-1]: return v              # the first one better than the one directly before it is taken"), ("range(6):                         # at most six more come", "range(2):                         # at most two more come")]]),
"tank": ("amount", """
level = 0; lost = 0
for day in range(100000):
    level += r.expovariate(1/S)            # each day a random amount comes in (exponentially distributed), S on average
    if level > 2*S: lost += level - 2*S; level = 2*S       # there is room for 2 S; the rest is lost
    level -= min(level, S)                 # then S is used, or what there is
return lost/100000                         # lost per day, on average
""", [[("2*S: lost += level - 2*S; level = 2*S       # there is room for 2 S", "4*S: lost += level - 4*S; level = 4*S       # there is room for 4 S")],
      [("level -= min(level, S)                 # then S is used, or what there is", "if level >= S: level -= S              # then S is used, but nothing at all if there is less than S")],
      [("level -= min(level, S)                 # then S is used, or what there is", "level /= 4                             # then three quarters of what there is are used")]]),
"land": ("length", """
lying = []; L = 400*S                      # a strip 400 S long, pieces of length S
for _ in range(1200):                      # 1200 pieces come down one after another, each anywhere on the strip
    x = r.uniform(0, L - S)
    if all(abs(x - y) >= S for y in lying): lying.append(x)     # a piece that would touch one lying there is thrown away
return len(lying)*S                        # length covered in the end
""", [[("if all(abs(x - y) >= S for y in lying): lying.append(x)     # a piece that would touch one lying there is thrown away", "hit = [y for y in lying if abs(x - y) < S]\n    if hit: lying = [y for y in lying if y not in hit]          # if it touches pieces lying there, they and it are all taken away\n    else: lying.append(x)")],
      [(">= S for y in lying): lying.append(x)     # a piece that would touch one lying there is thrown away", ">= 2*S for y in lying): lying.append(x)   # it stays only if at least S is free between it and every other piece")],
      [("if all(abs(x - y) >= S for y in lying): lying.append(x)     # a piece that would touch one lying there is thrown away", "lying = [y for y in lying if abs(x - y) >= S] + [x]         # it stays; pieces it touches are taken away")]]),
"stock": ("amount", """
lots = [0, 0, 0]; waste = 0                # what is left of today's lot, yesterday's and the one before
for day in range(60000):
    waste += lots[2]; lots = [S, lots[0], lots[1]]         # each morning a fresh lot of S comes; what has been there three days is thrown away
    want = r.choice([0, 2*S])              # that day either nothing is wanted or 2 S, equally often
    for i in (2, 1, 0):                    # the oldest is given out first
        g = min(want, lots[i]); lots[i] -= g; want -= g
return waste/60000                         # thrown away per day, on average
""", [[("(2, 1, 0):                    # the oldest is given out first", "(0, 1, 2):                    # the freshest is given out first"), ("r.choice([0, 2*S])              # that day either nothing is wanted or 2 S, equally often", "r.uniform(0, 2*S)               # that day anything between nothing and 2 S is wanted")],
      [("r.choice([0, 2*S])              # that day either nothing is wanted or 2 S, equally often", "r.choice([0, 0, 3*S])           # on one day in three 3 S are wanted, on the others nothing")],
      [("r.choice([0, 2*S])              # that day either nothing is wanted or 2 S, equally often", "r.uniform(0, 2*S)               # that day anything between nothing and 2 S is wanted")]]),
"fund": ("money", """
x = S                                      # starts with S
for _ in range(20):                        # twenty rounds at most
    b = x/2                                # half of what is there is put at risk
    if r.random() < 0.6: x += b            # in 60 of 100 cases as much again is gained
    else: x -= b                           # otherwise it is lost
    if x >= 2*S or x <= S/4: break         # over as soon as the sum has doubled or only a quarter of S is left
return x                                   # sum at the end, on average
""", [[("b = x/2                                # half of what is there is put at risk", "b = x/4                                # a quarter of what is there is put at risk")],
      [("x >= 2*S or x <= S/4: break         # over as soon as the sum has doubled or only a quarter of S is left", "x >= 4*S or x <= S/4: break         # over as soon as the sum is four times as large or only a quarter of S is left")],
      [("r.random() < 0.6: x += b            # in 60 of 100 cases", "r.random() < 0.4: x += b            # in 40 of 100 cases")]]),
"order": ("amount", """
have = 4*S; due = []; missed = 0
for day in range(100000):
    have += sum(1 for d in due if d == day)*4*S; due = [d for d in due if d > day]     # ordered goods arrive in the morning
    want = r.uniform(0, 2*S)               # that day anything between nothing and 2 S is wanted
    missed += max(0, want - have); have = max(0, have - want)               # what is not there is not made up later
    if have < 2*S and not due: due.append(day + 3)         # in the evening, below 2 S and nothing on its way: 4 S are ordered, there on the third morning after
return missed/100000                       # wanted but not there, per day, on average
""", [[("day + 3)", "day + 6)"), ("there on the third morning after", "there on the sixth morning after")],
      [("have < 2*S and not due", "have == 0 and not due"), ("below 2 S and nothing on its way", "if nothing is left and nothing on its way")],
      [("r.uniform(0, 2*S)               # that day anything between nothing and 2 S is wanted", "r.choice([0, 0, 0, 4*S])        # on one day in four 4 S are wanted, on the others nothing")]]),
}
def text(kind, v):
    t = W[kind][1].strip("\n")
    for a, b in (W[kind][2][v - 1] if v else []): assert t.count(a) == 1, (kind, v, a, t.count(a)); t = t.replace(a, b)
    return t
BIG = {"row": 2000, "merge": 1500, "news": 1500}         # for counts the number does not depend on S once S is large
RUNS = {"row": 60, "queue": 12, "cut": 60000, "merge": 40, "news": 200, "walk": 40000, "offers": 150000, "tank": 6, "land": 160, "stock": 8, "fund": 150000, "order": 6}
def value(kind, v, S, seed=0, runs=None):
    env = {}; exec("def run(r, S):\n" + "\n".join("    " + l for l in text(kind, v).split("\n")), env); q = [env["run"](random.Random(f"{kind}{v}{seed}{i}"), S) for i in range(runs or RUNS[kind])]; m = sum(q)/len(q); return m, (sum((a - m)**2 for a in q)/len(q)**2)**.5
def one(a): k, v = a; S = BIG.get(k, 1.0); m, e = value(k, v, S); return k, v, m/S, e/S
if __name__ == "__main__":
    J = [(k, v) for k in W for v in range(4)]
    with ProcessPoolExecutor(8) as p: R = list(p.map(one, J))
    json.dump([dict(kind=k, build=v, c=c, err=e) for k, v, c, e in R], open(sys.argv[2], "w"), indent=0)
    for k in W:
        c = [x[2] for x in R if x[0] == k]; e = [x[3] for x in R if x[0] == k]; gap = min(abs(a - b)/max(a, b) for i, a in enumerate(c) for b in c[:i]); print(f"{k:7s}", " ".join(f"{a:.4f}±{b/a:.1%}" for a, b in zip(c, e)), f"| nearest two {gap:.0%} apart")
