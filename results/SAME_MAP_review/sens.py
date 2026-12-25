"""How much hangs on single examples?  Exact: losing one example lowers N by at most 1 (it can be the own example of one method only), and it lowers N exactly when it is the only own example of some method in EVERY largest set."""
import sys,itertools; sys.path.insert(0,'.'); from ode_count_own import N
R=[l.rstrip('\n').split(' | ') for l in open(sys.argv[1] if len(sys.argv)>1 else '../STOCKS/ode_matrix.txt') if not l.startswith('END')]; E=[frozenset(set(r[2].split(','))-{''}) for r in R]
n,S,M=N(E,True); print('N',n,'sets',len(S),'| different rows',len(set(E)))
need=[]
for s in S:
    s=set(s); need.append({x[0] for m in s for x in [[i for i in range(len(E)) if E[i]&s=={m}]] if len(x)==1})
crit=set.intersection(*need); print('examples whose loss alone lowers N to',n-1,':',[(i,R[i][1],R[i][2],R[i][3][:70]) for i in sorted(crit)])
print('nested in the examples:',[(a,b) for a in M for b in M if a!=b and all(b in e for e in E if a in e)])
s=set(S[0]); print('own examples per method in one largest set',{m:sum((e&s)=={m} for e in E) for m in sorted(s)})
