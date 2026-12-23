"""X16 rescue, the two figures declared in the amendment (no verdict). After the reviewer's turn.py and loss.py (REVIEW_X16_G2, findings 1 and 2).
rescue_extra.py turn|loss SEEDS...   writes results/X16/rescue/extra_{turn|loss}_SEEDS.txt"""
import sys, os, glob, inspect; sys.path.insert(0, 'experiments/x16'); import numpy as np, torch; torch.set_num_threads(2)
from g2 import *; import x14
what, seeds = sys.argv[1], [int(s) for s in sys.argv[2:]]; TRY = os.environ.get('TRY'); out = []
def say(s): out.append(s); print(s, flush=True)
def get(f): n = E.Phi(); n.load_state_dict(torch.load(f)); return n
F = {'home': 'results/X14/net/{}_true.pt', 'spec': 'results/X16/net/{}_spec.pt', 'warm': 'results/X16/net/{}_warm.pt', 'cont': 'results/X16/net/{}_cont.pt'}
if TRY: F.pop('warm'); F.pop('cont')
def logt(a, s):   # the learned temperature: last number of the last training line
    f = sorted(glob.glob(f'results/X16/gate2/log_{s}_spec*.txt')) if a == 'spec' else [f'results/X16/rescue/log_{s}_{a}.txt']; l = [x for x in open(f[0]) if x.startswith('true 16000')]; assert len(f) == 1 and len(l) == 1, (f, l); return float(l[0].split(']')[0].split()[-1])
if what == 'turn':
    wrong = [h for h in range(48) if h != HID]; acc = {}
    for s in seeds:
        nets = {a: get(f.format(s)).eval() for a, f in F.items()}
        for tag, w in (('home', 'asym'), ('own', SPEC[s % 3])):
            r = np.random.default_rng([9002, s]); W = WORLD[w]
            for a, b in pairs(KINDS, 4 if TRY else 40, r):
                I, J = Face(KINDS[a], r), Face(KINDS[b], r); u, v, x = W(r, 128), W(r, 128), W(r, 64); sI, sJ = I.stat(u), J.stat(v); T = np.concatenate([q(x) for q in Tw[w]])
                for m, net in nets.items():
                    A = phi(net, I.z(x, sI), I.z(u[:64], sI)); C = phi(net, J.z(T, sJ), J.z(v[:64], sJ)); S = np.array([ranks(A, C[64 * h:64 * h + 64]).mean() for h in range(48)]); acc.setdefault((tag, m, s), []).append([S[HID], S[wrong].mean()])
    for (tag, m, s), v in acc.items(): q = np.mean(v, 0); say(f'{tag} {m} seed {s}: true partner {q[0]:.1f}, in a wrong turn {q[1]:.1f}, share kept above chance {(q[1] - 50) / (q[0] - 50):.2f}')
else:
    s_ = inspect.getsource(x14.train)
    for a, b in (("net = Named() if label else E.Phi()", "net = INIT[0]"), ("lt = torch.nn.Parameter(torch.tensor(0.))", "lt = torch.nn.Parameter(torch.tensor(INIT[1]))"), ("lr=1e-3", "lr=0."), ("OneCycleLR(opt, 1e-3, steps)", "OneCycleLR(opt, 0., steps, pct_start=.1)"), ("1404]", "1404, 77]"), ("def train(", "def warmtrain("), ('T.append([float((z > 0).float().mean()), ', 'T.append([float(ans.detach()), float(en.detach()), float(pair.detach()), float(loss.detach()), float((z > 0).float().mean()), ')): assert s_.count(a) >= 1, a; s_ = s_.replace(a, b)
    g = vars(x14).copy(); INIT = [None, 0.]; g['INIT'] = INIT; exec(s_, g); M = list(KINDS.values()); say('no updates, 150 steps, same batches for every network of a seed: answer loss, energy, pair loss, TOTAL')
    for s in seeds:
        keys = E.rules(s, E.blind().RULES)[1]
        for a in [x for x in F if x != 'home']:
            INIT[0], INIT[1] = get(F[a].format(s)), logt(a, s); ref = {k: v.clone() for k, v in INIT[0].state_dict().items()}; net, info = g['warmtrain'](s, 'true', M, free(M), SPEC[s % 3], keys, 20 if TRY else 150); assert all(torch.equal(ref[k], v) for k, v in net.state_dict().items()); say(f'{a} seed {s}: ' + ' '.join(f'{x:.3f}' for x in np.array(info['train'])[:4]))
if not TRY: open(f'results/X16/rescue/extra_{what}_{"".join(map(str, seeds))}.txt', 'x').write('\n'.join(out) + '\n')
