"""X16, gate 2. X14's own training function, word for word, except that the population can be chosen per problem (one problem = one surface with its questions, or one pair of surfaces; both surfaces of a pair always share it).
 python train16.py SEED ARM   ARM: spec (one changed population: new0, new2, new3 by seed) | varied (a new population for every problem) | varied_none (the same, pair term switched off) | varied_long (48,000 steps)
 python train16.py check      the changed function with the practised population must reproduce X14's function exactly"""
import sys, inspect, json, os; sys.path.insert(0, 'experiments/x14'); import x14; from x14 import *
OUT, STEPS = os.environ.get('X16_OUT', 'results/X16/gate2'), int(os.environ.get('X16_STEPS', '16000')); SPEC = ('new0', 'new2', 'new3')
def draw(r):
    """X14's generator of new populations WITHOUT its demand to be far from the practised one"""
    P = [(np.exp(r.uniform(-.3, 2.3, (2, 2))), r.uniform(.3, .7) if r.random() < .4 else 1.) for _ in range(3)]
    return lambda rng, n: .05 + .9 * np.stack([np.where(rng.random(n) < w, rng.beta(*a[0], n), rng.beta(*a[1], n)) for a, w in P], 1)
PICK = [None]
def pick(): WORLD['chosen'] = PICK[0](); return WORLD['chosen']
s = inspect.getsource(x14.train); N = (('for _ in range(B): mk =', 'for _ in range(B): W = pick(); mk ='), ('for _ in range(G): x = W(rng, m);', 'for _ in range(G): W = pick(); x = W(rng, m);'), ('W = WORLD[world]', 'W = None'), ('def train(', 'def train16('))
for a, b in N: assert s.count(a) == 1, a; s = s.replace(a, b)
exec(s)
if __name__ == '__main__':
    M = list(KINDS.values())
    if sys.argv[1] == 'check':
        keys = E.rules(0, E.blind().RULES)[1]; PICK[0] = lambda: WORLD['asym']; a = x14.train(0, 'true', M, free(M), 'asym', keys, 12)[0].state_dict(); b = train16(0, 'true', M, free(M), 'chosen', keys, 12)[0].state_dict(); assert all(torch.equal(a[k], b[k]) for k in a); PICK[0] = lambda: WORLD['new0']; c = train16(0, 'true', M, free(M), 'chosen', keys, 12)[0].state_dict(); assert not all(torch.equal(a[k], c[k]) for k in a); print('identical with the practised population, different with another: ok')
    else:
        seed, arm = int(sys.argv[1]), sys.argv[2]; keys = E.rules(seed, E.blind().RULES)[1]; r = np.random.default_rng([1650, seed]); PICK[0] = (lambda: WORLD[SPEC[seed % 3]]) if arm == 'spec' else (lambda: draw(r)); steps = STEPS * (3 if arm == 'varied_long' else 1); f = f'results/X16/net/{seed}_{arm}.pt' if OUT == 'results/X16/gate2' else f'{OUT}/{seed}_{arm}.pt'; assert not os.path.exists(f)
        net, info = train16(seed, 'none' if arm == 'varied_none' else 'true', M, free(M), 'chosen', keys, steps, log=1000); torch.save(net.state_dict(), f); json.dump(dict(seed=seed, arm=arm, steps=steps, **info), open(f'{OUT}/train_{seed}_{arm}.json', 'x')); print(seed, arm, steps, info, flush=True)
