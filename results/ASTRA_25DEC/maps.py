"""Point 5, exact (fractions).  Winner maps over prices (work, memory, waiting) >= 0.   python3 maps.py [pairs]"""
import sys,itertools as I,random; from fractions import Fraction as Q
F1=[(0,4,4),(1,2,3),(5,0,5)]; F2=[(0,8,8),(3,2,5),(7,0,7)]
sub=lambda a,b:tuple(Q(x)-Q(y) for x,y in zip(a,b)); dot=lambda a,b:sum(x*y for x,y in zip(a,b)); TRI=[(Q(1),Q(0),Q(0)),(Q(0),Q(1),Q(0)),(Q(0),Q(0),Q(1))]
def clip(P,d):           # keep d.p >= 0
    R=[]
    for i,A in enumerate(P):
        B=P[(i+1)%len(P)]; x,y=dot(A,d),dot(B,d)
        if x>=0: R.append(A)
        if x*y<0: t=x/(x-y); R.append(tuple(a+t*(b-a) for a,b in zip(A,B)))
    return R
def area(P): return abs(sum((P[i][0]-P[0][0])*(P[i+1][1]-P[0][1])-(P[i+1][0]-P[0][0])*(P[i][1]-P[0][1]) for i in range(1,len(P)-1))) if len(P)>2 else Q(0)   # whole triangle = 1
def region(T,i):
    P=TRI
    for j in range(len(T)):
        if j!=i and P: P=clip(P,sub(T[j],T[i]))
    return P
def borders(T):          # pairs of methods whose regions share an edge, with the cost difference
    B={}; R=[region(T,i) for i in range(len(T))]
    for i,j in I.combinations(range(len(T)),2):
        d=sub(T[i],T[j]); E={p for p in R[i] if dot(p,d)==0}&{p for p in R[j] if dot(p,d)==0}
        if len(E)>1: B[i,j]=d
    return B
def differ(S,T):         # share of the price triangle with another winner, same units, methods and resources renamed freely
    best=Q(2)
    for s in I.permutations(range(3)):
        U=[tuple(r[k] for k in s) for r in T]; A=[[Q(0)]*len(T) for _ in S]
        for i in range(len(S)):
            for j in range(len(T)):
                P=region(S,i)
                for k in range(len(T)):
                    if k!=j and P: P=clip(P,sub(U[k],U[j]))
                A[i][j]=area(P)
        for p in I.permutations(range(len(T))): best=min(best,1-sum(A[i][p[i]] for i in range(len(S))))
    return best
def parallel(BS,BT,p,s,units):
    """borders of T = borders of S, each times its own positive factor (and each resource times its own positive unit, if units)"""
    if {tuple(sorted((p[i],p[j]))) for i,j in BS}!=set(BT): return False
    rat=[]
    for (i,j),d in BS.items():
        a,b=p[i],p[j]; e=BT[min(a,b),max(a,b)]; e=tuple(x if a<b else -x for x in e); e=tuple(e[k] for k in s)
        if any((x>0)-(x<0)!=(y>0)-(y<0) for x,y in zip(d,e)): return False
        rat.append([y/x if x else None for x,y in zip(d,e)])
    lam=[None]*3 if units else [Q(1)]*3; mu=[None]*len(rat)     # rat[b][r] = mu[b]*lam[r]
    while True:
        ch=False
        for b,row in enumerate(rat):
            for r,v in enumerate(row):
                if v is None: continue
                if mu[b] is None and lam[r] is not None: mu[b]=v/lam[r]; ch=True
                elif mu[b] is not None and lam[r] is None: lam[r]=v/mu[b]; ch=True
                elif mu[b] is not None and mu[b]*lam[r]!=v: return False
        if not ch:
            f=[b for b in range(len(rat)) if mu[b] is None]
            if not f: return True
            mu[f[0]]=Q(1)
def same(S,T,units):
    BS,BT=borders(S),borders(T); return any(parallel(BS,BT,p,s,units) for p in I.permutations(range(len(S))) for s in I.permutations(range(3)))
def places(T): c=list(zip(*T)); return [tuple(Q(x-min(k),max(k)-min(k)) for x,k in zip(r,c)) for r in T]
def table_gap(S,T): A,B=places(S),places(T); return min(max(abs(A[i][r]-B[p[i]][s[r]]) for i in range(len(S)) for r in range(3)) for p in I.permutations(range(len(T))) for s in I.permutations(range(3)))
if __name__=='__main__':
    f=lambda v:'%s = %.4f'%(v,v); print('field I  borders',{k:tuple(map(int,v)) for k,v in borders(F1).items()}); print('field II borders',{k:tuple(map(int,v)) for k,v in borders(F2).items()})
    print('field II = field I with A moved to B + 3(A - B), plus (2,0,2) for all:',[tuple(b+3*(a-b)+c for a,b,c in zip(F1[0],F1[1],(2,0,2)))]+[tuple(x+c for x,c in zip(r,(2,0,2))) for r in F1[1:]]==F2)
    win=lambda T,p:{i for i in range(3) if dot(T[i],p)==min(dot(r,p) for r in T)}; print('all whole prices 0 to 12: different winner sets at',sum(win(F1,p)!=win(F2,p) for p in I.product(range(13),repeat=3)),'of',13**3)
    print('places I ',[tuple(map(str,r)) for r in places(F1)]); print('places II',[tuple(map(str,r)) for r in places(F2)])
    print('table rule: largest gap of places, names free',f(table_gap(F1,F2)),'-> passes .05:',table_gap(F1,F2)<=Q(1,20))
    rep=lambda n,S,T:print('%-46s borders alike, units fixed %-5s units free %-5s | other winner on %s | table gap %.3f'%(n,same(S,T,0),same(S,T,1),f(differ(S,T)),table_gap(S,T)))
    rep("Astra's pair",F1,F2); units=[tuple(x*k+c for x,k,c in zip(F1[i],(2,7,3),(1,5,2))) for i in(2,0,1)]
    rep('control: I, other units, common costs, renamed',F1,units); rep('control: I with B waiting 3.2 instead of 3',F1,[F1[0],(1,2,Q(16,5)),F1[2]]); rep('control: II with C work 7.5',F1,[F2[0],F2[1],(Q(15,2),0,7)])
    rep("trap: Astra's pair, each column scaled to 0..1",places(F1),places(F2))
    r=random.Random(5); n=int(sys.argv[1]) if len(sys.argv)>1 else 0
    def draw(m):
        while True:
            T=[tuple(r.randint(1,1000) if m=='even' else round(1000*2.718281828**r.gauss(0,1))+1 for _ in range(3)) for _ in range(3)]
            if all(area(region(T,i))>0 for i in range(3)): return T
    for m in ('even','spread'):
        v=sorted(float(differ(draw(m),draw(m))) for _ in range(n)); ex=0
        if n: print('unrelated tables, costs',m,'pairs',n,'| other winner on at most .05: %.1f%%, at most .02: %.1f%%, at most .01: %.1f%% | median %.2f'%(*(100*sum(x<=c for x in v)/n for c in(.05,.02,.01)),v[n//2]))
