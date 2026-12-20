"""python run14.py trainA SEED {true,none,same,met} STEPS DIR | trainB SEED {chain,cut,direct} STEPS DIR | evalB SEED DIR ARM... ; output json beside the networks or in $X14_OUT"""
import os, sys, json, time; sys.path.insert(0, 'experiments/x14'); from x14 import *
OUT = os.environ.get('X14_OUT', 'results/X14')
def compose(nets, seed, n, world='asym', tw=None):
    """part B: new instances of trained kinds, every pair of kinds across the halves. Two possible partners of item x on J: J(twist(x)), which follows from the bridge, and J(x), the natural one.
    prefer: how often the bridge's partner is the nearer of the two; bridge / natural: percentile of each among its own 64 candidates"""
    from test14 import pct, unit, comps; G = groups(seed); tw = tw or twist(seed); W = WORLD[world]; rec = []; ph = lambda net, r, U: net(torch.tensor(np.asarray(r, np.float32))[None], torch.tensor(U[:NS])[None])[0].numpy().astype(float)
    for a in (0, 1):
        for b in (2, 3):
            for p in range(4):
                for q in range(4):
                    for k in range(n):
                        r = np.random.default_rng([seed, 1411, a, b, p, q, k]); I, J = Surf(KINDS[G[a][p]], world, r), Surf(KINDS[G[b][q]], world, r); x = W(r, 64); e = dict(gap=b - a, link=[a, b], kinds=[G[a][p], G[b][q]], r={})
                        for m, net in nets.items():
                            with torch.no_grad(): A, Z = ph(net, I(x), I.U), ph(net, np.concatenate([J(tw(x)), J(x)]), J.U)
                            c, o = Z[:64], Z[64:]; dc, do = ((A - c) ** 2).sum(1), ((A - o) ** 2).sum(1); e['r'][m] = dict(prefer=100 * float(np.where(dc == do, .5, dc < do).mean()), bridge=pct(A, c), natural=pct(A, o))
                        rec.append(e)
    return rec
if __name__ == '__main__':
    what, seed = sys.argv[1], int(sys.argv[2]); t = time.time()
    if what[:5] == 'train':
        arm, steps, d = sys.argv[3], int(sys.argv[4]), sys.argv[5]; M = list(KINDS.values()); keys = E.rules(seed, E.blind().RULES)[1]
        if arm == 'met': sys.path.insert(0, 'experiments/x14/blind'); import blind; M = M + list(blind.FAMILIES.values())
        net, info = train(seed, 'true' if what == 'trainB' or arm == 'met' else arm, M, graph(seed, arm) if what == 'trainB' else free(M), 'asym', keys, steps, log=500); torch.save(net.state_dict(), f'{d}/{seed}_{arm}.pt'); print(seed, arm, steps, info, flush=True)
    else:
        d, arms = sys.argv[3], sys.argv[4:]; torch.manual_seed(seed); nets = {'untrained': E.Phi().eval()}
        for m in arms: net = E.Phi(); net.load_state_dict(torch.load(f'{d}/{seed}_{m}.pt')); nets[m] = net.eval()
        rec = compose(nets, seed, 2); tw = twist(seed); print('twist', tw.p, tw.s, round(time.time() - t), 's')
        for L in ([1, 2], [0, 2], [1, 3], [0, 3]): print('link', L, {1: 'bridged in chain', 2: 'two steps', 3: 'three steps'}[L[1] - L[0]], {m: [round(float(np.mean([e['r'][m][q] for e in rec if e['link'] == L])), 1) for q in ('prefer', 'bridge', 'natural')] for m in nets})
