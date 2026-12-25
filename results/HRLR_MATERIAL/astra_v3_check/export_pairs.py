# writes the stored pairs as plain numbers for bound.cpp; argument: g = by group, s = single helpers
import sys
from collections import Counter
P='/Users/overlord/Projects/AXIOM/results/PAIRS1/'
g={int(l.split()[1]):int(l.split()[2]) for l in open(P+'wide_gen.txt') if l[:2]=='G '}
if sys.argv[1]=='s': g={a:a for a in g}
el=sorted(set(g.values())); ix={a:i for i,a in enumerate(el)}; L=[]
for s in '01':
    for ln in open(P+f'recount_{s}.pooled.txt'):
        f=ln.split()
        if f and f[0]=='L' and f[2]=='2':
            L.append(sorted({tuple(sorted((ix[g[int(a)]],ix[g[int(b)]]))) for a,b in (q.split(',') for q in ln.rsplit('|',1)[1].split())}))
print(len(el),len(L)); print(*el)
for ps in L: print(len(ps),*[x for p in ps for x in p])
