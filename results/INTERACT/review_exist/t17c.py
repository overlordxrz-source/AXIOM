"""Theorem 17 on tiny linear worlds over F3, built by the reviewer. Usage: t17.py SEED COUNT
Per reading and per entry; tasks 'plan' and 'cheap'; partitions: form classes and random ones.
Checks T1 max D(C) <= D(F); T2 D(F) <= Dpi + max D(C); T3 fixes => D(F) >= Dpi;
T4 0 <= s'(C) = DFC(C) - D(C) <= Dpi.  Also counts s(C) = D(F) - D(C) > Dpi (the note's (i)/(ii) read with s)."""
import itertools, random, sys, time
from game import Game, rank_mod
p = 3

def gen(r):
    while True:
        N = r.choice([2, 3]); n = r.choice([3, 4, 5])
        sups = [tuple(sorted(r.sample(range(N), r.choice([1, 2] if N == 2 else [1, 2, 2, 3])))) for _ in range(n)]
        ent = sum(len(x) for x in sups)
        if ent > 8: continue
        qs = r.sample(range(N), r.choice([1, 2])); q = [0] * N
        for u in qs: q[u] = r.choice([1, 2])
        F = []
        for ws in itertools.product(*[list(itertools.product([1, 2], repeat=len(x))) for x in sups]):
            R = []
            for x, w in zip(sups, ws):
                v = [0] * N
                for u, y in zip(x, w): v[u] = y
                R.append(tuple(v))
            if rank_mod(R, p) == rank_mod(R + [q], p): F.append(tuple(R))
        if 4 <= len(F) <= 300: return N, n, sups, tuple(q), F, ent

def form_classes(N, n, sups, q, F):
    auts = []
    for pu in itertools.permutations(range(N)):
        if any(q[pu[u]] != q[u] for u in range(N)): continue
        for pr in itertools.permutations(range(n)):
            if all(tuple(sorted(pu[u] for u in sups[i])) == sups[pr[i]] for i in range(n)): auts.append((pu, pr))
    def sig(R):
        # matroid as the set of dependent subsets (bitmask over n readings + q at bit n)
        els = list(R) + [q]
        return frozenset(m for m in range(1, 1 << (n + 1)) if rank_mod([els[i] for i in range(n + 1) if m >> i & 1], p) < bin(m).count('1'))
    def img(D, pr):
        out = set()
        for m in D:
            mm = m & (1 << n)
            for i in range(n):
                if m >> i & 1: mm |= 1 << pr[i]
            out.add(mm)
        return frozenset(out)
    sigs = [sig(R) for R in F]; canon = {}
    cls = []
    for D in sigs:
        key = min(tuple(sorted(img(D, pr))) for _, pr in auts)
        cls.append(canon.setdefault(key, len(canon)))
    return cls

def main(seed, count):
    r = random.Random(seed); t0 = time.time()
    c = dict(cases=0, T1=0, T2=0, fix=0, T3=0, nofix_DF_lt_Dpi=0, classes=0, T4lo=0, T4hi=0, s_gt_Dpi=0, max_s_minus_Dpi=-99, maxDF=0, maxs=0, ctl_DF_gt_mx=0, sp_eq_Dpi=0, sgt_form=0, sgt_rand=0, sgt_ex=None, sp_pos_plan=0, sp_pos_cheap=0, form=0, rand=0, entry=0, reading=0, cheap=0, plan=0)
    while c['cases'] < count and time.time() - t0 < 100:
        N, n, sups, q, F, ent = gen(r)
        fc = form_classes(N, n, sups, q, F)
        for per_entry in (False, True):
            if per_entry and ent > 7: continue
            for task in ('plan', 'cheap'):
                G = Game(F, sups, q, p, per_entry, task); idx = list(range(len(F)))
                k = r.choice([2, 3])
                parts = [('form', fc), ('rand', [r.randrange(k) for _ in idx])]
                DF = G.D(idx)
                for name, cls in parts:
                    byc = {}
                    for w in idx: byc.setdefault(cls[w], []).append(w)
                    if len(byc) < 2: continue
                    Dpi = G.D(idx, stop=lambda m, cs: len({cls[w] for w in cs}) == 1)
                    DC = {t: G.D(v) for t, v in byc.items()}; mx = max(DC.values())
                    fx = G.fixes(idx, cls)
                    c['cases'] += 1; c[name] += 1; c['entry' if per_entry else 'reading'] += 1; c[task] += 1
                    c['T1'] += mx <= DF; c['ctl_DF_gt_mx'] += DF > mx; c['T2'] += DF <= Dpi + mx; c['maxDF'] = max(c['maxDF'], DF)
                    if fx: c['fix'] += 1; c['T3'] += DF >= Dpi
                    else: c['nofix_DF_lt_Dpi'] += DF < Dpi
                    for t, v in byc.items():
                        sp = G.DFC(idx, v) - DC[t]; s = DF - DC[t]
                        c['classes'] += 1; c['T4lo'] += sp >= 0; c['T4hi'] += sp <= Dpi; c['sp_pos_' + task] += sp > 0
                        c['s_gt_Dpi'] += s > Dpi; c['sp_eq_Dpi'] += sp == Dpi and Dpi > 0
                        if s > Dpi:
                            c['sgt_' + name] += 1
                            if c['sgt_ex'] is None: c['sgt_ex'] = (sups, q, per_entry, task, 'DF', DF, 'DC', DC[t], 'Dpi', Dpi, 'DFC', DC[t] + sp, 'sizes', len(F), len(v))
                        c['max_s_minus_Dpi'] = max(c['max_s_minus_Dpi'], s - Dpi); c['maxs'] = max(c['maxs'], s)
    print(seed, c, 'time', round(time.time() - t0, 1), flush=True)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
