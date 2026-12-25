import sys,itertools; sys.path.insert(0,'.'); from ode_count_own import N
E=[frozenset(set(l.split(' | ')[2].split(','))-{''}) for l in open('../STOCKS/ode_matrix.txt') if not l.startswith('END')]
X=dict((l.split(' | ')[0],(frozenset(l.rstrip('\n').split(' | ')[2].split(',')),l.split(' | ')[1])) for l in open('extra_classify.txt'))
E=list(set(E)); print('all extras: N =',N(E+[v[0] for v in X.values()])[0])
for r in (1,2,3):
    best=0; w=None
    for c in itertools.combinations(X,r):
        n=N(E+[X[i][0] for i in c])[0]
        if n>best: best=n; w=c; print(r,'extra equations: N =',n,[(i,X[i][1]) for i in c],flush=True)
    if best>=20: break
