"""Reads decomp.cpp output: mean solved per arm, paired differences with 95% intervals."""
import sys, numpy as np
A = ['plain', 'order', 'rich', 'helper', 'cached', 'uncached', 'part', 'foreign']
for f in sys.argv[1:]:
    D, L, U, wr, hz = {}, {}, {}, {}, 0
    for l in open(f):
        s = l.split(); D.setdefault(s[2], {})[int(s[1])] = int(s[4]); L.setdefault(s[2], {})[int(s[1])] = int(s[6]); hz = int(s[8]); U.setdefault(s[2], []).append(int(s[10])); wr.setdefault(s[2], []).append(int(s[16]))
    F = sorted(set.intersection(*(set(D[a]) for a in D))); v = {a: np.array([D[a][i] for i in F]) for a in D}; n = len(F)
    ci = lambda a, b: (lambda x: f'{x.mean():+.2f} [{x.mean()-1.96*x.std(ddof=1)/n**.5:+.2f}, {x.mean()+1.96*x.std(ddof=1)/n**.5:+.2f}]')(v[a] - v[b]) if a in v and b in v else ''
    print(f"{f.split('/')[-1]}  fields {n}, of {hz}"); print('   solved ', ' '.join(f'{a} {v[a].mean():.2f}({np.mean([L[a][i] for i in F]):.1f})' for a in A if a in v), '| (listed) | wrong proposals per field', f"{np.mean(wr['helper']):.2f}")
    print('   helper-order', ci('helper', 'order'), '| price: helper-cached', ci('helper', 'cached'), '| order: cached-order', ci('cached', 'order'), '\n   helper-plain', ci('helper', 'plain'), '| helper-rich', ci('helper', 'rich'), '| rich-order', ci('rich', 'order'), '| helper-foreign', ci('helper', 'foreign'), '| cached-uncached', ci('cached', 'uncached'))
