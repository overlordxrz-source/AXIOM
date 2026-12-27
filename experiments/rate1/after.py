"""RATE1, counted afterwards (not registered): how many notes are tried until the first partner; how much hangs on single notes; step 29 against word vectors.   python3 -B after.py"""
import os, sys, numpy as np, re; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]; import rate1 as r
I = r.J("notes"); D = r.J("pool"); P = [tuple(p) for p in D["pairs"]]; V = {m: {P[int(q[1])]: q[2] for x in r.J("judged") if x["id"].startswith(m) for q in re.finditer(r"^\W*(?:PAIR\s*)?(\d+)\W*\|\W*(SAME|PART|NONE)\b", x["answer"], re.M)} for m in ("sonnet", "opus")}
B = r.blind(); bs = set(B); S = r.sims(); N = [i for i, x in enumerate(I) if x["sort"] == "blind"]; F = {p for p in P if p in bs and p in {tuple(q) for q in D["groups"]["readers"]}}
for name, C in (("SAME by both", [p for p in F if all(V[m][p] == "SAME" for m in V)]), ("SAME by opus", [p for p in F if V["opus"][p] == "SAME"])):
    pa = {}; [(pa.setdefault(a, set()).add(b), pa.setdefault(b, set()).add(a)) for a, b in C]; print(name, len(C), "pairs,", len(pa), "notes with a partner")
    for f, M in S.items():
        k = [1 + min(sum(M[i][j] > M[i][q] for j in N if j != i and j not in pa[i]) for q in pa[i]) for i in pa]; print(f"   {f:8s} first partner among 239: middle place {np.median(k):.0f}, mean {np.mean(k):.0f}, among the first six {sum(x <= 6 for x in k)} of {len(k)}, first twenty {sum(x <= 20 for x in k)}")
    E = {f: {p: np.mean([M[p] > M[q] for q in B if q != p]) for p in C} for f, M in S.items()}
    for g in ("words", "step 0"):
        d = {p: E["step 29"][p] - E[g][p] for p in C}; t = {i: np.mean([v for p, v in d.items() if i not in p]) for i in pa}; print(f"   step 29 less {g}: {np.mean(list(d.values())):+.3f}; better in {sum(v > 0 for v in d.values())} of {len(d)}; without any one note between {min(t.values()):+.3f} and {max(t.values()):+.3f}")
    comp = []; [comp.append(c) for c in ()]; seen = {}
    for i in pa:
        if i in seen: continue
        st, g = [i], set()
        while st:
            x = st.pop()
            if x not in g: g.add(x); st += pa[x]
        for x in g: seen[x] = min(g)
    G = {}; [G.setdefault(seen[p[0]], []).append(p) for p in C]; print("   groups of notes that share a rule:", len(G), "sizes", sorted((len({x for p in v for x in p}) for v in G.values()), reverse=True))
    for g in ("words", "step 0"): d = np.array([np.mean([E["step 29"][p] - E[g][p] for p in v]) for v in G.values()]); from scipy.stats import t as T; h = T.ppf(.975, len(d) - 1)*d.std(ddof=1)/len(d)**.5; print(f"   by groups, step 29 less {g}: {d.mean():+.3f} [{d.mean() - h:+.3f}, {d.mean() + h:+.3f}]")
    # per note: share of the shelf standing before the first partner, by groups of notes with one rule; and by lot
    L = {f: {i: min(np.mean([M[i][j] > M[i][q] for j in N if j != i and j not in pa[i]]) for q in pa[i]) for i in pa} for f, M in S.items()}
    for g in ("words", "step 0"):
        gr = {}; [gr.setdefault(seen[i], []).append(L[g][i] - L["step 29"][i]) for i in pa]; d = np.array([np.mean(v) for v in gr.values()]); h = T.ppf(.975, len(d) - 1)*d.std(ddof=1)/len(d)**.5
        print(f"   first partner, share of the shelf before it, {g} less step 29, by groups: {d.mean():+.3f} [{d.mean() - h:+.3f}, {d.mean() + h:+.3f}]; step 29 better in {sum(L[g][i] > L['step 29'][i] for i in pa)}, worse in {sum(L[g][i] < L['step 29'][i] for i in pa)} of {len(pa)} notes")
    ch = np.random.default_rng(3); print(f"   by lot the middle place of the first partner would be {np.median([1 + min(ch.random(len(pa[i]))*(239 - len(pa[i]))) for i in pa for _ in range(400)]):.0f}")
print("\nshelf size for an even chance that one more note of this kind finds a partner: if pairs fell by lot", round(np.log(2)*len(B)/17), "| share of notes with a partner on a shelf of n of these 239 (counted, 2,000 draws):", end=" ")
C = [p for p in F if all(V[m][p] == "SAME" for m in V)]; pa = {}; [(pa.setdefault(a, set()).add(b), pa.setdefault(b, set()).add(a)) for a, b in C]; g = np.random.default_rng(5)
for n in (60, 120, 180, 239): print(n, round(float(np.mean([bool(pa.get(i, set()) & set(g.choice([j for j in N if j != i], n, replace=False).tolist())) for i in g.choice(N, 2000)])), 3), end="; ")
print()
