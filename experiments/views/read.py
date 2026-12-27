"""reads results/VIEWS1/w*.txt; medians and means over worlds. python3 -B read.py P"""
import collections, glob, math, statistics as st, sys
K = "clean_0 places_0.1 places_0.3 places_0.5 places_0.7 places_0.8 places_0.9 places_0.95 ops_1 ops_3 ops_6 alltwo_0 amount_0 lock_0.5 lock_0.2 lock_0.1".split()
def rank(a):
    s = sorted(range(len(a)), key=lambda i: a[i]); r = [0]*len(a); i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and a[s[j + 1]] == a[s[i]]: j += 1
        for k in range(i, j + 1): r[s[k]] = (i + j)/2
        i = j + 1
    return r
def corr(x, y):
    x, y = rank(x), rank(y); mx, my = st.mean(x), st.mean(y); return sum((a - mx)*(b - my) for a, b in zip(x, y))/math.sqrt(sum((a - mx)**2 for a in x)*sum((b - my)**2 for b in y))
def main(P):
    gm = lambda x: 10**st.mean(math.log10(max(v, 1)) for v in x)
    cells = []; inside = collections.defaultdict(list)
    print("kind | depth | memory | both ends | exchangeability (its groups found in) | hidden view | voted view right in, probes, sums | pair vote right in, sums | voted view: search + probes + sums | same with pair vote   (geometric means of looks)")
    for k in K:
        W, V = [], collections.defaultdict(dict)
        for l in open(f"results/VIEWS1/w{P}_{k}.txt"):
            f = l.split(); w = int(f[4])
            if f[0] == "W": W.append(dict(reach=int(f[6]), depth=int(f[8]), mem=int(f[10]), two=int(f[12]), com=int(f[14]), how=int(f[16]), v=int(f[18]), vr=int(f[19]), vl=int(f[20]), vs=float(f[21]), q=int(f[23]), qr=int(f[24]), ql=int(f[25]), qs=float(f[26])))
            else: V[f[5]][w] = dict(cost=int(f[7]), prac=float(f[9]), pl=int(f[11]), still=float(f[13]), prog=float(f[15]), near=int(f[17]))
        n = len(W); tot = [V["voted"][i]["cost"] + W[i]["vl"] + W[i]["vs"] for i in range(n) if i in V["voted"]]; tq = [V["paired"][i]["cost"] + W[i]["ql"] + W[i]["qs"] for i in range(n) if i in V["paired"]]
        print(f"{k} | {st.mean(x['depth'] for x in W):.1f} | {gm([x['mem'] for x in W]):.0f} | {gm([x['two'] for x in W]):.0f} | {gm([x['com'] for x in W]):.0f} ({sum(x['how'] > 0 for x in W)}) | {gm([V['hidden'][i]['cost'] for i in range(n)]):.0f} | {sum(x['vr'] for x in W)} of {n}, {st.mean(x['vl'] for x in W):.0f}, {st.mean(x['vs'] for x in W):.0f} | {sum(x['qr'] for x in W)}, {st.mean(x['qs'] for x in W):.0f} | {gm(tot) if tot else 0:.0f} (n {len(tot)}) | {gm(tq) if tq else 0:.0f} (n {len(tq)})")
        for v in ("hidden", "twothirds", "shown", "wrong"):
            d = V[v]; cells.append((k, v, st.mean(math.log10(max(x["cost"], 1)) for x in d.values()), st.mean(x["prac"] for x in d.values()), st.mean(x["still"] for x in d.values()), st.mean(x["prog"] for x in d.values()), st.mean(math.log10(max(x["mem"], 1)) for x in W)))
        for i in range(n):
            c = {v: V[v][i] for v in ("hidden", "twothirds", "shown", "wrong")}; best = min(x["cost"] for x in c.values())
            inside[k].append((c[min(c, key=lambda v: c[v]["prac"])]["cost"]/best, c[max(c, key=lambda v: c[v]["still"])]["cost"]/best, sum(x["pl"] for x in c.values())))
    print("\nkind | view | cost | practice (geometric mean cost) | symbols a step leaves alone | visible progress | memory/cost")
    for k, v, c, pr, s, g, m in cells: print(f"{k} | {v} | {10**c:.0f} | {10**pr:.0f} | {s:.2f} | {g:.2f} | {10**(m - c):.1f}")
    for name, sel in (("all cells", lambda k: True), ("without locks", lambda k: "lock" not in k)):
        C = [x for x in cells if sel(x[0])]; sv = [x[6] - x[2] for x in C]
        print(f"{name} ({len(C)}): rank correlation with the cost: practice {corr([x[3] for x in C], [x[2] for x in C]):.2f}, left alone {corr([x[4] for x in C], [x[2] for x in C]):.2f}, visible progress {corr([x[5] for x in C], [x[2] for x in C]):.2f} | with the saving against memory: practice {corr([x[3] for x in C], sv):.2f}, left alone {corr([x[4] for x in C], sv):.2f}, visible progress {corr([x[5] for x in C], sv):.2f}")
    print("choosing among the four views: cost of the chosen/cost of the best, geometric mean, by practice | by 'left alone' | looks for practice")
    for k in K: x = inside[k]; print(f"{k} | {gm([a for a, _, _ in x]) if all(a >= 1 for a, _, _ in x) else 0:.2f} | {gm([b for _, b, _ in x]):.2f} | {st.mean(c for _, _, c in x):.0f}")
if __name__ == "__main__": main(sys.argv[1])
