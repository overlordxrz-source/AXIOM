"""Development family: labels under other shortest pieces, matched by the loop's text; the probe lines."""
import sys,numpy as np
from collections import Counter
def rd(f):
    L={};X={}
    for l in open(f):
        if l[:2]=='X ': w=l.split(); X[int(w[1])]=dict(nothing=int(w[3]),single=int(w[5]),rs=(int(w[7]),int(w[8])),rl=(int(w[10]),int(w[11])),valid=int(w[13]),steps=float(w[15]),blind=float(w[17]))
        if l[:2]=='L ': h,s=l.rstrip('\n').rsplit(' |',1); w=h.split(' ',8); L[int(w[1])]=(int(w[2]),w[8],frozenset(s.split()),int(w[7]))
    return L,X
N={0:'nothing',1:'one',2:'pair',3:'none listed',4:'grows'}
if __name__=='__main__':
    A={m:rd('dev_m%d.txt'%m)[0] for m in(2,3,4)}
    for m in A: print('shortest piece',m,'loops',len(A[m]),{N[k]:v for k,v in sorted(Counter(x[0] for x in A[m].values()).items())})
    B={m:{x[1]:x[0] for x in A[m].values()} for m in A}
    for p,q in((2,3),(3,4)): c=set(B[p])&set(B[q]); print('same loop text in %d and %d: %d;'%(p,q,len(c)),{N[a]+' -> '+N[b]:v for (a,b),v in sorted(Counter((B[p][t],B[q][t]) for t in c).items()) if a!=b or a==2})
    L,X=rd('probe.txt'); K=len(X); print('\nprobe: loops that need a pair',K)
    print('  on long pieces (8 to 40 items) alone, joined with pieces of 3 to 5: nothing extra is enough for %d, a single companion for %d'%(sum(x['nothing'] for x in X.values()),sum(x['single']>0 and not x['nothing'] for x in X.values())))
    for k,n in(('rs',504),('rl',7500)): v=np.array([x[k][0] for x in X.values()]); print('  repeats among %d pieces, for the accepted pair with fewest: smallest %d, 10%% point %d, middle %d; loops with an accepted pair below 50 repeats: %d'%(n,v.min(),np.percentile(v,10),np.median(v),(v<50).sum()))
    s=np.array([x['steps'] for x in X.values()]); b=np.array([x['blind'] for x in X.values()]); print('  pairs tested until a valid one: blind %.1f (mean), finder that uses every contradiction to strike out pairs %.1f; middle %.1f against %.1f; pairs in all 528'%(b.mean(),s.mean(),np.median(b),np.median(s)))
    try:
        L2,_=rd('dev_long.txt'); d=[(i,L[i][0],L2[i][0]) for i in L if i in L2 and L[i][0]!=L2[i][0]]; f=[i for i in L if L[i][0]==2 and i in L2 and L[i][2]!=L2[i][2]]; print('\nother random long lists, 45,000 instead of 7,500: labels that differ %d of %d'%(len(d),len(L2)),Counter((N[a],N[b]) for _,a,b in d),'| pair loops whose list of valid pairs differs %d; accepted before and refused now %d'%(len(f),sum(len(L[i][2]-L2[i][2]) for i in f)))
        for i,a,b in d[:8]: print('   ',L[i][1],N[a],'->',N[b],'repeats',L[i][3])
    except FileNotFoundError: pass
