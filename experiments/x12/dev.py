"""X12 development on SPENT kinds only (uncounted seeds >= 90). train: python dev.py train SEED MODE STEPS POOL DIR, POOL = p12 (12 kinds), p12e (12 kinds, half of all draws from the endless generator).
test: python dev.py test SEED NINST DIR name=file ... : 4 hidden spent kinds and 4 trained kinds, every arm on the same surfaces."""
import sys, json, time, numpy as np, torch; sys.path[:0] = ['experiments/x12', 'experiments/x11']
def split(seed): K = list(__import__('kinds').KINDS); o = np.random.default_rng([seed, 1299]).permutation(16); return [K[i] for i in o[4:]], [K[i] for i in o[:4]]
if __name__ == '__main__':
    seed = int(sys.argv[2])
    if sys.argv[1] == 'train':
        from x12 import *; mode, steps, pool, d = sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6]; tr, held = split(seed); M = [KINDS[k] for k in tr]; M = M + [endless] * 12 if pool == 'p12e' else M
        net, hd, info = train(seed, mode, M, 'asym', E.rules(seed, E.blind().RULES)[1], steps, log=1000); torch.save((net.state_dict(), hd.state_dict()), f'{d}/{seed}_{mode}_{pool}_{steps}.pt'); print(seed, mode, pool, steps, info, flush=True)
    else:
        from evaluate import *; ni, d = int(sys.argv[3]), sys.argv[4]; tr, held = split(seed); ids = E.rules(seed, E.blind().RULES)[0][:10]; rng = np.random.default_rng([seed, 1298]); pop = Pop('asym', rng); bank = Bank([KINDS[k] for k in tr], 'asym', rng); RD = {}
        for a in sys.argv[5:]:
            n, f = a.split('='); q = torch.load(f'{d}/{f}.pt'); net = E.Phi(); net.load_state_dict(q[0] if isinstance(q, tuple) else q); RD[n] = Reader(net.eval(), 'asym', np.random.default_rng([seed, 1297]))
            if isinstance(q, tuple) and 'told' in f: hd = torch.nn.Linear(E.M, 3); hd.load_state_dict(q[1]); RD[n + '_direct'] = Direct(net, hd)
        for lab, ks in (('HIDDEN', held), ('trained', tr[:4])):
            T = {k: [task(KINDS[k], 'asym', rng, pop, ids, RD, bank) for _ in range(ni)] for k in ks}; print(lab, ks)
            for k in KS:
                ar = [n for n, kk in T[ks[0]][0] if kk == k]; print('  k', k, {n: [round(float(np.mean([q[n, k][j] for t in T.values() for q in t])), 1) for j in ((0, 1) if k == 0 else (0,))] for n in ar}, flush=True)
            print('  per kind k=0', {kd: {n: round(float(np.mean([q[n, 0][0] for q in t])), 1) for n, kk in t[0] if kk == 0} for kd, t in T.items()})
