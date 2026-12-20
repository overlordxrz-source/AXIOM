"""X12. python run.py train SEED MODE STEPS NETDIR      MODE = true none shuf same told, met (true, with the blind families added to training), symtrue (true, symmetric population)
python run.py eval SEED NETDIR                          blind families, trained kinds, 16-answer tasks
python run.py sym SEED NETDIR                           leak check in the symmetric population
Every system of a seed meets the same tasks, because all are scored in one process. Output: results/X12 or $X12_OUT. The blind code is only imported here."""
import os, sys, json, time, numpy as np, torch; sys.path[:0] = ['experiments/x12', 'experiments/x11']
OUT = os.environ.get('X12_OUT', 'results/X12'); NINST = int(os.environ.get('X12_NINST', 8))
SETTING = dict(pw=1., G=24, m=24)          # fixed for every system by X12_TUNING_RESULT.md
ENV = {k: v for k, v in os.environ.items() if k.startswith('X12_')}          # written into every output; a counted run has none
def families():
    if os.environ.get('X12_FAKE') == '1': from x12 import KINDS; return {f'fake_{k}': KINDS[k] for k in list(KINDS)[:3]}          # smoke tests: spent kinds stand in, so nothing about the blind ones is seen
    sys.path.insert(0, 'experiments/x12/blind'); import blind as B; return B.FAMILIES
def rules(seed, E): ids, fam, mid, _ = E.rules(seed, E.blind().RULES); return ids, fam, mid
def ranked(I, nets, keys, rng, E, world):
    """X10's measure: 16 answers about a rule on this surface, then 200 questions, one fixed learner for every representation. No correspondence used"""
    from x12 import WORLD; W = WORLD[world]; out = []
    for key in keys:
        n, c = 64 + E.NQ, 16; a, b = W(rng, n), W(rng, n); y = (key(a) < key(b)).astype(float); F = E.arms(I, nets, I, np.concatenate([a, b])); F.pop('many4_wrongctx', None)
        out.append({m: 100 * float(np.mean(np.where((v := E.fixed(f[:c] - f[n:n + c], f[64:n] - f[n + 64:], y[:c])) == 0, .5, (v > 0) == (y[64:] > .5)))) for m, f in F.items()})
    return {m: float(np.mean([o[m] for o in out])) for m in out[0]}
def main():
    what, seed = sys.argv[1], int(sys.argv[2])
    if what == 'train':
        from x12 import E, KINDS, endless, train; mode, steps, d = sys.argv[3], int(sys.argv[4]), sys.argv[5]; M = [*KINDS.values()]; M = M + ([*families().values()] if mode == 'met' else []); M = M + [endless] * len(M) if os.environ.get('X12_ENDLESS') == '1' else M
        net, hd, info = train(seed, dict(met='true', symtrue='true').get(mode, mode), M, 'sym' if mode == 'symtrue' else 'asym', rules(seed, E)[1], steps, **SETTING); torch.save((net.state_dict(), hd.state_dict()), f'{d}/{seed}_{mode}.pt')
        json.dump(dict(seed=seed, mode=mode, steps=steps, kinds=len(M), setting=SETTING, env=ENV, **info), open(f'{OUT}/train_{seed}_{mode}.json', 'w')); print(seed, mode, info, flush=True); return
    from evaluate import E, KINDS, Pop, Bank, Reader, Direct, Surf, task; d = sys.argv[3]; ids, fam, mid = rules(seed, E); world = 'sym' if what == 'sym' else 'asym'; rng = np.random.default_rng([seed, 1210, what == 'sym']); pop = Pop(world, rng); bank = Bank([*KINDS.values()], world, rng); t = time.time(); nets, RD, rec = {}, {}, []
    torch.manual_seed(seed); nets['untrained'] = E.Phi().eval()          # exactly the start of every network of this seed
    RD['untrained'] = Reader(nets['untrained'], world, np.random.default_rng([seed, 1211]))
    for m in (('symtrue',) if what == 'sym' else ('true', 'none', 'shuf', 'same', 'told', 'met')): 
        a, b = torch.load(f'{d}/{seed}_{m}.pt'); net = E.Phi(); net.load_state_dict(a); nets[m] = net.eval(); RD[m] = Reader(net, world, np.random.default_rng([seed, 1211]))
        if m == 'told': hd = torch.nn.Linear(E.M, 3); hd.load_state_dict(b); RD['told_direct'] = Direct(net, hd)
    S = [('blind', k, f, NINST) for k, f in families().items()] + ([('trained', k, f, 2) for k, f in KINDS.items()] if what == 'eval' else [])
    for s, (grp, k, f, n) in enumerate(S):
        for j in range(n):
            r = np.random.default_rng([seed, 1212, what == 'sym', s, j]); o = task(f, world, r, pop, ids[:10], RD, bank); e = dict(group=grp, family=k, inst=j, acc={f'{a}|{c}': round(v[0], 3) for (a, c), v in o.items()}, match={a: round(v[1], 3) for (a, c), v in o.items() if c == 0}, r2={a: round(v[2], 4) for (a, c), v in o.items() if c == 0}, centre={a: round(v[3], 3) for (a, c), v in o.items() if c == 0})
            if what == 'eval': I = Surf(f, world, r); e['familiar16'] = ranked(I, nets, fam[:6], r, E, world); e['new16'] = ranked(I, nets, mid[:4], r, E, world)
            rec.append(e)
        print(seed, what, k, round(time.time() - t), flush=True)
    json.dump(dict(seed=seed, what=what, ninst=NINST, env=ENV, rec=rec), open(f'{OUT}/{what}_{seed}.json', 'w'))
if __name__ == '__main__': main()
