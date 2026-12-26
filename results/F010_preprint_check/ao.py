# Lower estimates of A°(n,K), K<=2: random adaptive queries + random slot, adversary restricted to a grid (so value <= A°).
import itertools, numpy as np, time
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from formula import U,Us,H
def solve(n,K,N,ts):
    lam=[2.**-(i+2) for i in range(n)]; P=[i/N for i in range(N+1)]; var={}
    g=lambda k:var.setdefault(k,len(var)); z=g('z')
    Er,Ec,Ev,b=[],[],[],[]
    def eq(terms,rhs): 
        r=len(b);b.append(rhs)
        for c,v in terms:Er.append(r);Ec.append(c);Ev.append(v)
    eq([(g(('q',(),i)),1.) for i in range(n)],1.)
    seqs=[]; 
    if K==1: leaf=lambda a:[(('q',(),i),((i,a[i]),)) for i in range(n)]
    else:
        for i in range(n):
            for v in range(N+1): eq([(g(('q',((i,v),),j)),1.) for j in range(n) if j!=i]+[(g(('q',(),i)),-1.)],0.)
        leaf=lambda a:[(('q',((i,a[i]),),j),((i,a[i]),(j,a[j]))) for i in range(n) for j in range(n) if j!=i]
    R,C,V=[],[],[];row=0;done=set()
    for a in itertools.combinations_with_replacement(range(N+1),n):
        L={}
        for k,t in enumerate(ts):
            ls=[sum(lam[i]*max(P[a[i]]-t if i<j else t-P[a[i]],0) for i in range(n)) for j in range(n+1)]
            for par,obs in leaf(a):
                for j in range(n+1):
                    c=g(('s',obs,k,j))
                    if ls[j]:R.append(row);C.append(c);V.append(ls[j])
                if (obs,k) not in done: done.add((obs,k)); eq([(g(('s',obs,k,j)),1.) for j in range(n+1)]+[(g(par),-1.)],0.)
            R.append(row);C.append(z);V.append(-1.);row+=1
    nv=len(var);c=np.zeros(nv);c[z]=1
    r=linprog(c,A_ub=coo_matrix((V,(R,C)),shape=(row,nv)).tocsr(),b_ub=np.zeros(row),A_eq=coo_matrix((Ev,(Er,Ec)),shape=(len(b),nv)).tocsr(),b_eq=b,bounds=(0,None),method="highs",options=dict(time_limit=25))
    return r.fun,[round(r.x[var[('q',(),i)]],3) for i in range(n)]
for n,K,N,ts in [(2,1,10,[.4,.5]),(3,1,6,[1/3,.5]),(3,1,10,[.3,.4,.5]),(3,2,4,[.25,.5]),(3,2,5,[.1,.2,.3,.5,.6]),(3,2,8,[.125,.25,.5])]:
    s=time.time();v,q=solve(n,K,N,ts);D=float(H(n,K,Us));print((n,K),"N",N,"T",len(ts),"grid value %.7f ratio to A* %.4f (bound 1/(K+1)=%.3f) first-query probs"%(v,v/D,1/(K+1)),q,"%.1fs"%(time.time()-s),flush=True)
