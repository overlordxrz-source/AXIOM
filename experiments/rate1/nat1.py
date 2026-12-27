"""NAT1: does a partner nobody wrote for it fill in a rule that a solver does not find alone?  Material: the 25 notes of RATE1's 17 confirmed pairs.  Registration: research/preregistrations/NAT1.md
python3 -B nat1.py cut | own | judge own | arms | judge arms  > script for the Workflow tool     take NAME OUTPUT     python3 -B nat1.py cuts | room | score"""
import json, os, re, sys, random; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]; import rate1 as r
O = os.environ.get("NAT1", r.R + "NAT1/"); r.O, RO = O, r.O; os.makedirs(O, exist_ok=True); J, dump, wf = r.J, r.dump, r.wf; DRAWS = 2
def old(f): return json.load(open(RO + f + ".json"))
I, D = old("notes"), old("pool"); P = [tuple(p) for p in D["pairs"]]; V = {m: {P[int(q[1])]: q[2] for x in old("judged") if x["id"].startswith(m) for q in re.finditer(r"^\W*(?:PAIR\s*)?(\d+)\W*\|\W*(SAME|PART|NONE)\b", x["answer"], re.M)} for m in ("sonnet", "opus")}
C = [p for p in P if I[p[0]]["sort"] == I[p[1]]["sort"] == "blind" and all(V[m][p] == "SAME" for m in V)]; X = sorted({i for p in C for i in p}); PA = {i: sorted({a + b - i for a, b in C if i in (a, b)}) for i in X}
GR = {}
for i in X:
    st, g = [i], set()
    while st: x = st.pop(); st += [] if x in g else PA[x]; g.add(x)
    GR[i] = min(g)
said = {}; [said.setdefault(tuple(sorted((int(m[1]), int(m[2])))), m[3].strip()) for w in ("reader opus", "reader sonnet") for x in old("read") if x["id"] == w for m in re.finditer(r"^\W*(\d+)\W*\|\W*(\d+)\W*\|(.+)$", x["answer"], re.M)]
PART = {i: random.Random(f"nat1 partner {i}").choice(PA[i]) for i in X}; touched = {i: {a + b - i for a, b in P if i in (a, b) and any(V[m][a, b] != "NONE" for m in V)} for i in X}
CUT = """Below are %d short notes. Each tells one exact rule from some field; after it stands THE RULE in general words. Rewrite each note with that rule taken out: keep everything that is known about the field, the situation and the actors, and at the place where the rule decides write that it is not known what is done or what happens there. The rest must not give the rule away: take out also remarks, reasons and consequences from which it could be read off, and say plainly for which situation the rule is missing, so that somebody knows what is asked. Then state in one or two sentences, in the words of the field, exactly the rule you took out. Do not use any tool; think for yourself.

%s

Answer for each note with two lines and nothing else:
[number] NOTE | the note with the rule missing
[number] RULE | the rule you took out
"""
OWN = """Below are %d separate short notes from different fields. They have nothing to do with each other. In each of them one rule is not known. For each write down three rules that might really hold at that place, the likeliest first. The three should differ in what is done or what happens, not only in a figure. State each so exactly that somebody could act on it. Do not use any tool; think for yourself.
%s
%s

Answer for each note with three lines and nothing else:
[number] 1 | rule
[number] 2 | rule
[number] 3 | rule
"""
WITH = """After each note stands ANOTHER NOTE from a different field. Perhaps something is done there in the same way, perhaps not; use it only if it helps.
"""
JUDGE = """Below are short notes with the rule that was taken out of them. After the rule stands its DECIDING PART in general words. Then come several LISTS of three proposals that others wrote down for the missing rule. For every list give two numbers.
- First: which proposal contains the deciding part, said for this field: somebody acting on the proposal would do the corresponding thing in every case that the deciding part speaks of. Tools, signs, figures and other details of the rule may be missing or different. If a piece of the deciding part is missing (for example what is done in the other case), it is not contained. A vague likeness is not enough.
- Second: which proposal states the whole rule, details included; only plain figures may differ.
Do not use any tool; think for yourself.

%s

Answer with one line for each list and nothing else, in this form, with 0 where no proposal does it: list name | first proposal with the deciding part | first proposal with the whole rule
"""
def cut():
    dump({str(i): dict(partner=PART[i], group=GR[i], said=said[tuple(sorted((i, PART[i])))]) for i in X}, "items"); q = random.Random("nat1 cut").sample(X, len(X)); wf("take-rule-out", "A model rewrites short notes with one rule taken out", [("cut", "opus", CUT % (len(q), "\n\n".join(f"[{i}] {I[i]['text']}\nTHE RULE: {said[tuple(sorted((i, PART[i])))]}" for i in q)))])
def cutted(): a = J("cut")[0]["answer"]; return {k: {int(m[1]): m[2].strip() for m in re.finditer(r"^\W*(\d+)\W*%s\s*\|\s*(.+)$" % k, a, re.M)} for k in ("NOTE", "RULE")}
def cuts():
    c = cutted(); assert set(c["NOTE"]) == set(c["RULE"]) == set(X), set(X) ^ set(c["NOTE"])
    for i in X: print(f"[{i}] {I[i]['field']} (partner {PART[i]} {I[PART[i]]['field']})\n   {c['NOTE'][i]}\n   RULE: {c['RULE'][i]}")
def deal(items, n, seed, with_=None):
    """n calls; no two notes of one rule in a call, and no note in view that belongs to the rule of another one in the call"""
    for t in range(20000):
        q = random.Random(f"{seed} {t}"); B = [[] for _ in range(n)]; G = {}; [G.setdefault(GR[i], []).append(i) for i in items]; gs = list(G.values()); q.shuffle(gs)
        for g in sorted(gs, key=len, reverse=True):
            o = sorted(range(n), key=lambda b: (len(B[b]), q.random()))
            for i, b in zip(q.sample(g, len(g)), o): B[b].append(i)
        if with_ is None or all(GR.get(with_[a]) != GR[b] for x in B for a in x for b in x if a != b): [q.shuffle(x) for x in B]; return B
    raise SystemExit("no dealing found")
def calls(arm, items, n, seed, with_=None):
    N = cutted()["NOTE"]; return [(f"{arm} {d} {k}", "haiku", OWN % (len(b), WITH if with_ else "", "\n\n".join(f"[{i}] {N[i]}" + (f"\nANOTHER NOTE: {I[with_[i]]['text']}" if with_ else "") for i in b))) for d in range(DRAWS) for k, b in enumerate(deal(items, n, f"nat1 {seed} {d}", with_)) if b]
def own(): wf("missing-rules", "A small model names rules that might hold in short notes", calls("own", X, 4, "own"))
def lists(f): return [(x["id"].rsplit(" ", 2)[0], int(x["id"].split(" ")[-2]), i, [t for _, t in sorted((int(m[2]), m[3].strip()) for m in re.finditer(r"^\W*(\d+)\W+([123])\s*\|\s*(.+)$", x["answer"], re.M) if int(m[1]) == i)]) for x in J(f) for i in sorted({int(m[1]) for m in re.finditer(r"^\W*(\d+)\W+[123]\s*\|", x["answer"], re.M)})]
def judge(f):
    L = lists(f); c = cutted(); q = random.Random("nat1 judge " + f); q.shuffle(L); names = {f"L{n}": [a, d, i] for n, (a, d, i, _) in enumerate(L)}; dump(names, f + "_names"); by = {}; [by.setdefault(i, []).append((n, t)) for n, (_, _, i, t) in enumerate(L)]; ks = sorted(by); q.shuffle(ks)
    t = "\n\n".join(f"NOTE: {c['NOTE'][i]}\nTHE RULE THAT WAS TAKEN OUT: {c['RULE'][i]}\nDECIDING PART: {said[tuple(sorted((i, PART[i])))]}\n" + "\n".join(f"LIST L{n}\n" + "\n".join(f"{k}. {z}" for k, z in enumerate(p, 1)) for n, p in by[i]) for i in ks); wf("match-rules", "Two judges match proposed rules with the rule taken out", [(m, m, JUDGE % t) for m in ("sonnet", "opus")]); sys.stderr.write(f"{len(L)} lists, lengths {sorted({len(x[3]) for x in L})}\n")
def right(f, col=0):
    """{(arm, draw, note): place of the first right proposal by both judges, 0 if either says none}"""
    n = J(f + "_names"); o = {}; W = {x["id"]: {m[1]: int(m[2 + col]) for m in re.finditer(r"^\W*(?:LIST\s*)?(L\d+)\W*\|\W*([0-3])\W*\|\W*([0-3])", x["answer"], re.M)} for x in J(f + "_judged")}
    for k, (a, d, i) in n.items(): v = [W[m][k] for m in ("sonnet", "opus")]; o[a, d, i] = v
    return o
def room():
    w = right("own"); ok = lambda v: min(v) > 0; print("lists judged", len(w), "| judges agree on found or not in", sum((a > 0) == (b > 0) for a, b in w.values())); print("own ideas, rule among the three (both judges):", sum(map(ok, w.values())), "of", len(w), "| at the first place by both:", sum(v == [1, 1] for v in w.values()))
    Z = [i for i in X if not any(max(w["own", d, i]) > 0 for d in range(DRAWS))]; full = right("own", 1); print("beside, the whole rule with its details, both judges:", sum(map(ok, full.values()))); print("room: neither judge finds the rule in either draw:", len(Z), "notes,", len({GR[i] for i in Z}), "rules:", [(i, I[i]["field"]) for i in Z]); half = [i for i in X if not any(ok(w["own", d, i]) for d in range(DRAWS))]; print("beside: not found by both judges together:", len(half), "notes,", len({GR[i] for i in half}), "rules")
    print("LABEL:", "ROOM" if len(half) >= 8 and len({GR[i] for i in half}) >= 5 else "NO ROOM"); q = random.Random("nat1 room"); dump(sorted(i for g in {GR[i] for i in half} for i in (lambda m: q.sample(m, min(2, len(m))))(sorted(j for j in half if GR[j] == g))), "roomset"); print("arms get at most two notes a rule:", len(J("roomset")))
    for i in X: print("  ", i, I[i]["field"], [w["own", d, i] for d in range(DRAWS)])
def given():
    S = r_s(); Z = J("roomset"); B = [i for i, x in enumerate(I) if x["sort"] == "blind"]; free = {i: [j for j in B if j not in GR and j not in touched[i]] for i in Z}
    return dict(partner={i: PART[i] for i in Z}, words={i: max(free[i], key=lambda j: S["words"][i][j]) for i in Z}, lot={i: random.Random(f"nat1 lot {i}").choice(free[i]) for i in Z})
def r_s(): r.O = RO; S = r.sims(); r.O = O; return S
def arms():
    Z = J("roomset"); G = given(); dump({a: {str(i): j for i, j in v.items()} for a, v in G.items()}, "given"); wf("missing-rules-again", "A small model names rules that might hold in short notes, some with another note beside", calls("again", Z, 2, "arms") + [c for a, w in G.items() for c in calls(a, Z, 2, "arms " + a, w)])
def score():
    import numpy as np; from scipy.stats import t as T; w = right("arms"); Z = J("roomset"); g = sorted({GR[i] for i in Z}); E = {}; m = lambda a, f: {i: np.mean([f(w[a, d, i]) for d in range(DRAWS)]) for i in Z}
    for nm, f in (("among the three, both judges", lambda v: min(v) > 0), ("first place, both judges", lambda v: v == [1, 1]), ("among the three, either judge", lambda v: max(v) > 0)):
        R = {a: m(a, f) for a in ("again", "partner", "words", "lot")}; print(nm, {a: round(float(np.mean(list(v.values()))), 2) for a, v in R.items()})
        for b in ("again", "words", "lot"): d = np.array([np.mean([R["partner"][i] - R[b][i] for i in Z if GR[i] == k]) for k in g]); h = T.ppf(.975, len(d) - 1)*d.std(ddof=1)/len(d)**.5; print(f"   partner less {b}: by rules {d.mean():+.2f} [{d.mean() - h:+.2f}, {d.mean() + h:+.2f}]"); E[nm, b] = (d.mean(), d.mean() - h, d.mean() + h)
    full = right("arms", 1); print("the whole rule with its details, both judges", {a: round(float(np.mean([min(full[a, d, i]) > 0 for i in Z for d in range(DRAWS)])), 2) for a in ("again", "partner", "words", "lot")})
    x, y = E["among the three, both judges", "again"], E["among the three, both judges", "lot"]; print("LABEL:", "PARTNER FILLS IT" if x[0] >= .25 and y[0] >= .15 and x[1] > 0 and y[1] > 0 else "NO" if x[2] < .25 else "NOT SETTLED")
    for i in Z: print("  ", i, I[i]["field"], "<-", I[PART[i]]["field"], {a: [w[a, d, i] for d in range(DRAWS)] for a in ("again", "partner", "words", "lot")})
def take(n, f): r.take(n, f)
if __name__ == "__main__": a = sys.argv[1:]; dict(cut=cut, cuts=cuts, own=own, judge=judge, room=room, arms=arms, score=score, take=take)[a[0]](*a[1:])
