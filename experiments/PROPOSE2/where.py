"""Where does the bill go, and what could foresight save? Practice worlds 0-59. Also other uses of the trained network's forecasts."""
from learner import *; import learner; from room import greedy
HOW = ['gain per price', 'chance per price', 'short first, then gain per price', 'short first, then chance', 'half gain']
def one(s):
    w = Clean(s); net = load(); out = {}; rnd = RULES['random within size']
    log = []; w.reset(); have = [0]
    def note(t, g, c): log.append((g, c, SIZE[t]))
    sort_terms(w, rnd(w, np.random.default_rng([5, w.seed])), .95, note); out['random'] = w.bill; L_ = np.array(log); h = L_[:, 0] > 0
    out['  of it: terms that met another'] = L_[h, 1].sum(); out['  of it: terms that met none'] = L_[~h, 1].sum(); out['  of it: looking at known ones'] = w.bill - L_[:, 1].sum(); laws = list(w.laws); out['laws needed'] = len(laws)
    o = [t for t in rnd(w, np.random.default_rng([5, w.seed]))]; good = {t for l in laws for t in l}
    out['told which terms give laws, same order'] = bill(w, [t for t in o if t in good] + [t for t in o if t not in good])
    w.reset(); sort_terms(w, o, .99); laws = w.laws; w.reset(); greedy(w, laws); out['told the best laws'] = next(x for x, k in w.curve if k >= .95 - 1e-9)
    for how in HOW:
        learner.value = lambda net, X, how=how: V2(net, X, how); out['network: ' + how] = bill(w, policy(net))
    return out
SS = SIZE.astype(float)
def V2(net, X, how):
    with torch.no_grad(): o = net(torch.from_numpy(X)).numpy()
    p = 1 / (1 + np.exp(-np.clip(o[:, 0], -30, 30))); lp = np.log(p + 1e-9); c = np.log(p * np.exp(np.clip(o[:, 2], 0, 9)) + (1 - p) * np.exp(np.clip(o[:, 3], 0, 9)))
    return {'gain per price': lp + o[:, 1] - c, 'chance per price': lp - c, 'short first, then gain per price': -30 * SS + lp + o[:, 1] - c, 'short first, then chance': -30 * SS + lp, 'half gain': lp + .5 * o[:, 1] - c}[how]
if __name__ == '__main__':
    with Pool(6) as P: Z = P.map(one, range(60), 2)
    for k in Z[0]: a = np.array([z[k] for z in Z], float); b = np.array([z['random'] for z in Z], float); print(f'{k:<48} sum {a.sum():>10.0f} = {a.sum() / b.sum():.3f} of random; typical {np.exp(np.log(np.maximum(a, 1) / b).mean()):.3f}')
