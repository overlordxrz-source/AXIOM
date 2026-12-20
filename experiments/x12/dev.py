"""X12 development on SPENT kinds only (uncounted seeds >= 90). train: python dev.py train SEED MODE STEPS POOL DIR, POOL = p12 (12 kinds), p12e (12 kinds, half of all draws from the endless generator).
test: python dev.py test SEED NINST DIR name=file ... : 4 hidden spent kinds and 4 trained kinds, every arm on the same surfaces."""
import sys, json, time, numpy as np, torch; sys.path[:0] = ['experiments/x12', 'experiments/x11']
def split(seed): K = list(__import__('kinds').KINDS); o = np.random.default_rng([seed, 1299]).permutation(16); return [K[i] for i in o[4:]], [K[i] for i in o[:4]]
if __name__ == '__main__':
    seed = int(sys.argv[2])
    if sys.argv[1] == 'train':
        from x12 import *; mode, steps, pool, d = sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6]; tr, held = split(seed); M = [KINDS[k] for k in tr]; M = M + [endless] * 12 if pool == 'p12e' else M
        net, hd, info = train(seed, mode, M, 'asym', E.rules(seed, E.blind().RULES)[1], steps, log=1000, **json.loads(sys.argv[7] if len(sys.argv) > 7 else '{}')); torch.save((net.state_dict(), hd.state_dict()), f'{d}/{seed}_{mode}_{pool}_{steps}{sys.argv[8] if len(sys.argv) > 8 else ""}.pt'); print(seed, mode, pool, steps, info, flush=True)
    else:
        import os; from evaluate import *; ni, d = int(sys.argv[3]), sys.argv[4]; tr, held = split(seed); ids = E.rules(seed, E.blind().RULES)[0][:10]; rng = np.random.default_rng([seed, 1298]); pop = Pop('asym', rng); bank = Bank([KINDS[k] for k in tr], 'asym', rng); RD = {}; few = os.environ.get('FEW', '1') == '1'; rd = lambda net: Reader(net.eval(), 'asym', np.random.default_rng([seed, 1297]))
        for u in range(3): torch.manual_seed(9000 + seed + 100 * u); RD[f'untrained{u}'] = rd(E.Phi())
        for a in sys.argv[5:]:
            n, f = a.split('='); q = torch.load(f'{d}/{f}.pt'); net = E.Phi(); net.load_state_dict(q[0] if isinstance(q, tuple) else q); RD[n] = rd(net)
            if isinstance(q, tuple) and 'told' in f: hd = torch.nn.Linear(E.M, 3); hd.load_state_dict(q[1]); RD[n + '_direct'] = Direct(net, hd)
        rec = []
        for lab, ks in (('HIDDEN', held), ('trained', tr[:4]))[os.environ.get('ONLY_TRAINED') == '1':]:
            for k in ks:
                for j in range(ni): rec.append(dict(group=lab, kind=k, r={f'{a}|{c}': v for (a, c), v in task(KINDS[k], 'asym', np.random.default_rng([seed, 1296, list(KINDS).index(k), j]), pop, ids, RD, bank, few=few).items()}))
            G = [e for e in rec if e['group'] == lab]; arms = [n[:-2] for n in G[0]['r'] if n.endswith('|0')]; val = lambda n, c, q: np.array([e['r'][f'{n}|{c}'][q] for e in G]); U = [np.mean([val(f'untrained{u}_c', 0, q) for u in range(3)], 0) for q in (0, 1)]; print(f'{lab} {ks}, {len(G)} surfaces\n  arm, accuracy and matching without examples, then the difference from the untrained networks (fitted to the population, mean of 3) with its standard error over surfaces')
            for n in arms: a, m = val(n, 0, 0), val(n, 0, 1); print(f'  {n:22s}{a.mean():6.1f}{m.mean():7.1f}   {(a - U[0]).mean():+5.1f} +- {(a - U[0]).std() / len(a) ** .5:.1f}   {(m - U[1]).mean():+5.1f} +- {(m - U[1]).std() / len(a) ** .5:.1f}', flush=True)
            if few: print('  examples', {c: {n: round(val(n, c, 0).mean(), 1) for n in ('conventional', 'ridge_only', *RD)} for c in KS[1:]})
        json.dump(rec, open(os.environ.get('DEV_OUT', f'{d}/last_test.json'), 'w'))
