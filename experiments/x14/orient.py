"""Uncounted diagnosis: do networks trained on natural pairs know which attribute is which? Same item on two surfaces; is the natural partner nearer than one whose attributes are turned (rank order reversed or exchanged)? 50 = only features that no turn changes.
python orient.py name=file ..."""
import sys; sys.path.insert(0, 'experiments/x14'); from test14 import *
nets = {}
for a in sys.argv[1:]: n, f = a.split('='); q = torch.load(f); net = E.Phi(); net.load_state_dict(q[0] if isinstance(q, tuple) else q); nets[n] = net.eval()
K = list(KINDS.values()); T = dict(flip=Twist((0, 1, 2), (-1, -1, 1)), flip1=Twist((0, 1, 2), (-1, 1, 1)), cycle=Twist((1, 2, 0), (1, 1, 1))); W = WORLD['asym']; o = {n: {t: [] for t in T} for n in nets}; m = {n: [] for n in nets}
for k in range(120):
    r = np.random.default_rng([1440, k]); I, J = Surf(K[r.integers(16)], 'asym', r), Surf(K[r.integers(16)], 'asym', r); x = W(r, 64)
    for n, net in nets.items():
        with torch.no_grad(): ph = lambda S_, v: net(torch.tensor(S_(v))[None], torch.tensor(S_.U[:NS])[None])[0].numpy().astype(float)
        with torch.no_grad(): a, b = ph(I, x), ph(J, x); m[n].append(pct(a, b)); d = ((a - b) ** 2).sum(1); [o[n][t].append(100 * float((d < ((a - ph(J, f(x))) ** 2).sum(1)).mean())) for t, f in T.items()]
for n in nets: print(f'{n:10s} matching {np.mean(m[n]):.1f}   natural partner nearer than:', {t: f'{np.mean(v):.1f} +- {1.96 * np.std(v) / len(v) ** .5:.1f}' for t, v in o[n].items()})
