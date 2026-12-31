"""Whole lives again (same seeds) with bill curves; reviewer's arms added. life2.py S0 S1 out arms..."""
from rules import *; from room import book
import rules
G0 = {}
def alone(z):                                              # what a law gives by itself, no world needed
    if z not in G0: G0[z] = T - len(np.unique(close(np.arange(T), instances(*z))))
    return G0[z]
class Big:                                                 # reuse of own finds, repaired: few laws, valued by what they give alone, true rate counted, false price measured
    def __init__(b, K): b.K, b.s, b.think, b.fp, b.fn, b.n = K, {}, 0, 6., 1, 0
    def first(b, w):
        C = []; b.think = len(b.s)
        for z, e in b.s.items(): p = (e[0] + .1) / (e[1] + 1); C.append((p * alone(z) / (p * 2 * w.N + (1 - p) * b.fp / b.fn + 1), p, z))
        for v, p, z in sorted(C, reverse=True)[:b.K]:
            if p < .1: continue
            for i in orbit(*z):
                b.think += 1; b0 = w.bill; x = w.ask(*i)
                if x is False: b.fp += w.bill - b0; b.fn += 1
    def end(b, w):
        for s, t in w.laws:
            z = schema(s, t); b.think += 1
            if alone(z) >= 300: b.s.setdefault(z, [0, 0])
        for z, e in b.s.items(): o = orbit(*z); e[0] += sum(w.cls[a] == w.cls[c] for a, c in o); e[1] += len(o); b.think += len(o)
class Raw(Store): pass
BUD = (5000, 20000, 50000); TGT = float(os.environ.get('TGT', '.95'))       # budgets compare fairly only when all arms run to .99 (TGT=.99)
def measure(w, th):                                        # th: list of (bill, thinking so far); all charged and free
    out = []
    for c in (0, 1):
        x = np.array([b + c * a for (b, _), a in zip(w.curve, th)], float); k = np.array([q for _, q in w.curve])
        out += [next((u for u, q in zip(x, k) if q >= a - 1e-9), x[-1]) for a in (.5, .8, .95)] + [k[x <= B].max() if (x <= B).any() else 0 for B in BUD]
        kk = np.minimum(k, .95); out.append(float((x[1:] * np.diff(kk)).sum() / .95))      # mean bill at which a connection became known (up to 95%)
    return out
def life2(a):
    seed, W, arms = a; r = np.random.default_rng(seed); met = set(); K = {}; out = []; BASE = {'lex': list(range(T)), 'old random': BYSIZE, 'rule': order('len2 many letters@1'), 'frozen': order('frozen'), 'random@1': order('random@1')}
    for i in range(W):
        w = Made(r, met, formula if i < 20 else foreign); row = []
        for name in arms:
            w.reset(); th = [0]; cell = [0]; L0 = w.learn
            def learn(s, t): L0(s, t); th.append(cell[0])
            w.learn = learn
            if name in BASE: sort_terms(w, BASE[name], TGT)
            elif name.startswith('kinds'):                 # 'kinds' as in life.py; 'kinds raw': pay counted in connections, not as share of the hidden total; 'kinds shuffled': members of a kind in random order
                k = K.setdefault(name, Store()); k.think = 0; f = w.goal / 5000 if 'raw' in name else 1.; o = k.order()
                if 'shuffled' in name and k.past: rk = {}; [rk.setdefault(KIND[t], len(rk)) for t in o]; rr_ = np.random.default_rng(1).random(T); o = sorted(range(T), key=lambda t: (rk[KIND[t]], rr_[t]))
                if 'random start' in name and not k.past: o = BYSIZE
                cell[0] = k.think
                def note(t, g, p): k.note(t, g * f, p); cell[0] = k.think
                sort_terms(w, o, .99 if 'as was' in name else .95, note); k.past.append(0); k.known += w.known() * f; k.spent += w.bill
            else:                                          # 'big K base'
                _, n, b_ = name.split(' ', 2); b = K.setdefault(name, Big(int(n))); b.first(w); cell[0] = b.think; th[1:] = [b.think] * (len(th) - 1); sort_terms(w, BASE[b_], .95); b.end(w); cell[0] = b.think
                th[-1] = b.think
            w.learn = L0; row.append(measure(w, th))
        out.append(row)
    return out
if __name__ == '__main__':
    s0, s1, W = map(int, sys.argv[1:4]); arms = sys.argv[5:]; t0 = time.time()
    with Pool(6) as P: Z = np.array(P.map(life2, [(x, W, arms) for x in range(s0, s1)], 1), float)
    np.savez_compressed(sys.argv[4], Z=Z, arms=np.array(arms)); B = np.random.default_rng(0).integers(0, len(Z), (3000, len(Z)))
    print(f'{len(Z)} lives of {W} worlds. All charged | checks only. Ratio to {arms[0]}: geometric mean [lives redrawn], sums; known at a budget of', BUD, '; mean bill per find up to 95%')
    def g(v): v = v.mean(1); m = v[B].mean(1); return f'{np.exp(v.mean()):.2f} [{np.exp(np.quantile(m, .025)):.2f},{np.exp(np.quantile(m, .975)):.2f}]'
    for nm, S in (('1-10', slice(0, 10)), ('11-20', slice(10, 20)), ('1-20', slice(0, 20)), ('other', slice(20, 25))):
        if S.start >= W: continue
        print('worlds', nm)
        for i, a in enumerate(arms):
            t = ''
            for o in (7, 0):
                X = Z[:, S, i, o:o + 7]; Y = Z[:, S, 0, o:o + 7]
                t += ' 80% ' + g(np.log(X[:, :, 1] / Y[:, :, 1])) + f' {X[:, :, 1].sum() / Y[:, :, 1].sum():.2f}; 95% ' + g(np.log(X[:, :, 2] / Y[:, :, 2])) + f' {X[:, :, 2].sum() / Y[:, :, 2].sum():.2f}; budgets ' + ' '.join(f'{X[:, :, 3 + j].mean():.3f}' for j in range(3)) + '; per find ' + g(np.log(X[:, :, 6] / Y[:, :, 6])) + f' {X[:, :, 6].sum() / Y[:, :, 6].sum():.2f} ||'
            print(f'  {a:<26}', t)
    print(f'{time.time() - t0:.0f} s')
