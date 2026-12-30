"""What drives it: which connections survive in the homes with a large worth, which objects refute them, and which traits these objects have."""
import sys, collections, numpy as np
from own import *
S = sys.argv[1]
def trait(w, x):
    if w == 'lines': return [n for n, b in dict(lead_space=x[:1].isspace(), tail_space=x[-1:].isspace(), tab='\t' in x, two_spaces='  ' in x.strip(), non_ascii=any(ord(c) > 127 for c in x), upper=any(c.isupper() for c in x), digit=any(c.isdigit() for c in x), percent='%' in x, amp='&' in x, angle_quote=any(c in x for c in '<>"\''), underscore='_' in x).items() if b]
    return [n for n, b in dict(over127=max(x) > 127, zero=0 in x, all_same=len(set(x)) == 1, repeats=len(set(x)) < len(x), max_zero=max(x) == 0).items() if b]
for w in ('lines', 'bytes', 'orders'):
    d, O, inv = load(S, w); kind = d['kind']; ks, I, J, C, n = counts(O, kind); tr = [trait(w, x) for x in d['obj']]; allt = sorted({t for x in tr for t in x}); X = np.array([[t in x for t in allt] for x in tr])
    print('=====', w, 'share of objects with a trait, per kind'); print(' ' * 8, ' '.join(f'{t[:10]:>10}' for t in allt))
    for k in ks: print(f'{k:>8}', ' '.join(f'{v:10.2f}' for v in X[kind == k].mean(0)))
    names = collections.defaultdict(list); [names[c].append(d['names'][i]) for i, c in enumerate(inv)]; short = lambda c: min(names[c], key=len)
    for a, k in enumerate(ks):
        never = np.flatnonzero(C[:, a] == 0); f = C / n; oth = np.delete(f, a, 1).mean(1)
        # one trait that explains a pair: every refuting object has it
        cov = collections.Counter(); part = never if len(never) <= 3000 else np.random.default_rng(1).choice(never, 3000, replace=False)
        for p in part:
            bad = O[I[p]] != O[J[p]]; e = [t for t, s in zip(allt, X[bad].all(0)) if s]; cov['+'.join(e) or 'no single trait'] += 1
        print(f'  home {k}: pairs equal on ALL {n[a]} home objects but refuted elsewhere: {len(never)}, one object of another kind refutes {oth[never].mean() if len(never) else 0:.2f}; all refuting objects share:', dict(cov.most_common(4)))
        if w == 'bytes' and k == '.py':
            g = collections.Counter(np.r_[I[never], J[never]]); print('     classes in most of these pairs:', [(short(c), v) for c, v in g.most_common(8)]); print('     examples', [(short(I[p]), short(J[p])) for p in never[:: max(1, len(never) // 8)]])
            fs = collections.Counter(); 
            for p in never: 
                for u in set(short(I[p]).split(' of ')) ^ set(short(J[p]).split(' of ')): fs[u] += 1
            print('     functions that differ between the two sides', fs.most_common(8))
