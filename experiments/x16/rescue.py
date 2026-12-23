"""X16 rescue, research/preregistrations/X16_RESCUE.md.  rescue.py train SEED warm|cont ; rescue.py eval SEED ; rescue.py score"""
import sys, os, json; sys.path.insert(0, 'experiments/x16'); OUT = 'results/X16/rescue'; os.makedirs(OUT, exist_ok=True)
what = sys.argv[1]
if what == 'train':
    import train16 as t; from train16 import *; seed, arm = int(sys.argv[2]), sys.argv[3]; INIT = f'results/X14/net/{seed}_true.pt' if arm == 'warm' else f'results/X16/net/{seed}_spec.pt'; src = t.s
    for a, b in (('net = Named() if label else E.Phi();', f'net = E.Phi(); net.load_state_dict(torch.load({INIT!r}));'), ('lr=1e-3', 'lr=5e-4'), ('OneCycleLR(opt, 1e-3, steps)', 'OneCycleLR(opt, 5e-4, steps)'), ('def train16(', 'def warm16(')): assert src.count(a) == 1, a; src = src.replace(a, b)
    exec(src); M = list(KINDS.values()); keys = E.rules(seed, E.blind().RULES)[1]; PICK = t.PICK; pick = t.pick; PICK[0] = lambda: WORLD[SPEC[seed % 3]]; steps = int(os.environ.get('X16_STEPS', '16000')); f = f'results/X16/net/{seed}_{arm}.pt' if steps == 16000 else os.environ['TRY']; assert not os.path.exists(f)
    net, info = warm16(seed + 100, 'true', M, free(M), 'chosen', keys, steps, log=1000 if steps == 16000 else 50); torch.save(net.state_dict(), f); print(seed, arm, steps, info, flush=True)
    if steps == 16000: json.dump(dict(seed=seed, arm=arm, steps=steps, start=INIT, **info), open(f'{OUT}/train_{seed}_{arm}.json', 'x'))
elif what == 'eval':
    import g2; from g2 import *; seed = int(sys.argv[2]); g2.OUT2 = OUT; get = lambda f: (lambda n: (n.load_state_dict(torch.load(f)), n.eval())[1])(E.Phi())
    g2.load = lambda s: dict(home=get(f'results/X14/net/{s}_true.pt'), spec=get(f'results/X16/net/{s}_spec.pt'), warm=get(f'results/X16/net/{s}_warm.pt'), cont=get(f'results/X16/net/{s}_cont.pt')); g2.main(seed, 66)
else:
    os.environ['X16_OUT'] = 'results/X16/gate2'; import numpy as np, io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): import score_g2 as z
    old = z.R; new = {s: json.load(open(f'{OUT}/eval_{s}.json')) for s in range(6)}; bad = sum(o['r'][a][k] != n['r'][a][k] for s in range(6) for o, n in zip(old[s], new[s]) for a in ('home', 'spec') for k in ('match', 'match1024')); print('code control, home and spec scores that differ from gate 2:', bad); z.R = new
    for grp, nm in (('new', 'UNFAMILIAR FAMILIES'), ('old', 'TRAINED KINDS')):
        lv = lambda m, k: np.mean([np.mean([e['r'][m]['match'] for e in new[s] if e['grp'] == grp and z.kind(e) == k]) for s in range(6)]); print(nm); [print(f'  {k}: ' + '  '.join(f'{m} {lv(m, k):.1f}' for m in ('home', 'spec', 'warm', 'cont'))) for k in ('home', 'own', 'fresh')]
        a = z.diff(z.M('warm', 'home'), grp, 'own'); b = z.diff(z.M('warm', 'cont'), grp, 'own'); c = z.diff(z.M('cont', 'home'), grp, 'own'); share = (lv('warm', 'own') - lv('home', 'own')) / (lv('home', 'home') - lv('home', 'own')); print(f'  warm - home {z.sh(a)}, share of the loss recovered {share:.2f}; warm - cont {z.sh(b)}; cont - home {z.sh(c)}')
        if grp == 'new': print('  1.', 'THE RANDOM START WAS THE MAIN OBSTACLE' if share >= .5 and a[1] > 0 else 'THE NEGATIVE STANDS' if a[0] < 3 else 'A PART'); print('  2. starting point matters:', 'YES' if b[1] > 0 else 'NOT SHOWN')
