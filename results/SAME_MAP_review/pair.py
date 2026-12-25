import sys; sys.path.insert(0,'.'); from ode_count_own import N
E=[frozenset(set(l.split(' | ')[2].split(','))-{''}) for l in open('../STOCKS/ode_matrix.txt') if not l.startswith('END')]
X={l.split(' | ')[0]:(l.split(' | ')[1],frozenset(l.rstrip('\n').split(' | ')[2].split(','))) for l in open('extra_classify.txt')}
for c in (['lin coeff 1'],['Riccati s 1'],['lin coeff 1','Riccati s 1']): print([X[i][0] for i in c],'N =',N(list(set(E))+[X[i][1] for i in c])[0])
