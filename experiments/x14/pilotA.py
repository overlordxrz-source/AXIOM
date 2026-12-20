"""Uncounted pilot: python pilotA.py name=file ... : networks matched directly on pairs of X12's spent families, practised and new population."""
import sys; sys.path.insert(0, 'experiments/x14'); from test14 import *
sys.path.insert(0, 'experiments/x12/blind'); import blind as B; F = B.FAMILIES; K = list(F); nets = {}; torch.manual_seed(90); nets['untrained'] = E.Phi().eval(); ids = E.rules(90, E.blind().RULES)[0][:10]
for a in sys.argv[1:]: n, f = a.split('='); q = torch.load(f); net = E.Phi(); net.load_state_dict(q[0] if isinstance(q, tuple) else q); nets[n] = net.eval()
for w in ('asym', 'new0', 'new1'):
    o = []
    for i in range(12):
        for j in range(i): r = np.random.default_rng([90, 1430, i, j]); o.append(task(Surf(F[K[i]], w, r), Surf(F[K[j]], w, r), w, r, ids, nets))
    print(w, {n: tuple(round(float(np.mean([e[n][q] for e in o])), 1) for q in ('match', 'acc')) for n in ('gw', 'isomap', *nets)}, flush=True)
