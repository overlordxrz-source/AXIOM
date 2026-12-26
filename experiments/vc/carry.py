"""CARRY1: change one ingredient of a small reading problem at a time and see what happens to the best method. Exact fractions.
usage: python3 carry.py            (rule and forecasts: research/preregistrations/CARRY1.md)"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement as cwr
half=lambda n:[F(1,2**(i+1)) for i in range(1,n+1)]
def runs(known):
    out=[];n=len(known);i=0
    while i<n:
        if known[i] is None:
            j=i
            while j<n and known[j] is None: j+=1
            out.append((i,j,known[i-1] if i else F(0),known[j] if j<n else F(1))); i=j
        else: i+=1
    return out
def insertion(lam,tau=None,mixed=False):
    def leaf(known):
        best=F(0)
        for i,j,lo,hi in runs(known):
            w=lam[i:j]; tot=sum(w)
            if tau is None:
                if hi==lo: continue
                # worst threshold, exactly: slot after q items costs max(P_q*(hi-t), (tot-P_q)*(t-lo)); sup over t of the min over q
                P=[sum(w[:q]) for q in range(len(w)+1)]
                if mixed:
                    assert all(w[a+1]*2<=w[a] for a in range(len(w)-1)); v=tot/4 if False else mixed_run(w)
                else:
                    f=lambda t:min(max(p*(1-t),(tot-p)*t) for p in P)
                    cand={(tot-q)/(tot-q+p) if False else None for p in P for q in P}; cand={p/(p+tot-q) for p in P for q in P if p+tot-q>0}
                    v=max(f(t) for t in cand if 0<=t<=1)
                best=max(best,v*(hi-lo))
            elif lo<tau<hi:
                P=[sum(w[:q]) for q in range(len(w)+1)]; best=max(best,min(max(p*(hi-tau),(tot-p)*(tau-lo)) for p in P))
        return best
    return leaf
def mixed_run(w):
    # slot at random between the two ends of the run: q*tot*(1-t) against (1-q)*tot*t, worst t=1/2; exact for this family (F010, Theorem 1.1)
    return sum(w)/4
def reconstruct(lam): return lambda known:max([max(lam[i:j])*(hi-lo)/2 for i,j,lo,hi in runs(known)]+[F(0)])
def total(lam): return lambda known:sum((sum(lam[i:j])*(hi-lo)/2 for i,j,lo,hi in runs(known)),F(0))
class Game:
    def __init__(s,n,K,G,leaf,avg=False):
        s.n,s.K,s.G,s.avg=n,K,sorted(G),avg; s.leaf=lru_cache(None)(leaf); s.V=lru_cache(None)(s._V)
        if avg: s.lists=list(cwr(s.G,n)); s.cnt=lru_cache(None)(lambda known:sum(all(k is None or k==x for k,x in zip(known,a)) for a in s.lists))
    def answers(s,known,i):
        lo=max([k for k in known[:i] if k is not None],default=F(0)); hi=min([k for k in known[i+1:] if k is not None],default=F(1))
        return [known[:i]+(v,)+known[i+1:] for v in s.G if lo<=v<=hi]
    def join(s,known,vals):  # vals: list of (next state, value)
        if not s.avg: return max(v for _,v in vals)
        return sum(s.cnt(k)*v for k,v in vals)/s.cnt(known)
    def moves(s,known): return [i for i in range(s.n) if known[i] is None]
    def Q(s,known,k,i): return s.join(known,[(x,s.V(x,k-1)) for x in s.answers(known,i)])
    def _V(s,known,k): return s.leaf(known) if k==0 else min(s.Q(known,k,i) for i in s.moves(known))
    def start(s): return (None,)*s.n
    def value(s): return s.V(s.start(),s.K)
    def openings(s): v=s.value(); return [i+1 for i in s.moves(s.start()) if s.Q(s.start(),s.K,i)==v]
def carry(old,new):
    """opening loss (least, greatest), copying loss (least, greatest). An old best method = any whose loss in the old worst case is the old best."""
    v0=old.value(); st=old.start(); v1=new.value(); r=lambda x:x/v1 if v1 else (F(1) if x==0 else None)
    ok=lambda known,k:[i for i in old.moves(known) if old.Q(known,k,i)<=v0]
    op=[new.Q(st,new.K,i) for i in ok(st,old.K)]
    @lru_cache(None)
    def C(known,k,pick):
        if k==0: return new.V(known,new.K-old.K)
        return pick(new.join(known,[(x,C(x,k-1,pick)) for x in new.answers(known,i)]) for i in ok(known,k))
    return r(min(op)),r(max(op)),r(C(st,old.K,min)),r(C(st,old.K,max))
f=lambda x:'%.3f'%float(x)
def avg_leaf(n,G,lam):
    lists=list(cwr(sorted(G),n)); m=len(G)-1; T=[F(2*q+1,2*m) for q in range(m)]
    cost={(a,t):[sum(l*max(F(0),(x-t) if i<=j else (t-x)) for i,(l,x) in enumerate(zip(lam,a),1)) for j in range(n+1)] for a in lists for t in T}
    def leaf(known):
        A=[a for a in lists if all(k is None or k==x for k,x in zip(known,a))]
        return sum(min(sum(cost[a,t][j] for a in A) for j in range(n+1)) for t in T)/len(A)/len(T)
    return leaf
def main():
    n,K=4,2; lam=half(n); G=[F(i,20) for i in range(21)]+[F(3,13),F(11,50),F(3,14)]; new=lambda leaf,K=K,**k:Game(n,K,G,leaf,**k)
    old=new(insertion(lam)); print('base: insertion, n=4, K=2: best',old.value(),' continuous game 3/104 =',f(F(3,104)),' first queries',old.openings())
    third=[F(1,4)/3**i for i in range(n)]; flat=[F(1,8)]*n
    T=[('CONTROL loss times 3',new(lambda k,l=insertion(lam):3*l(k))),('objective: reconstruction',new(reconstruct(lam))),('objective: weighted sum',new(total(lam))),('slot drawn at random',new(insertion(lam,mixed=True))),
       ('budget 3 instead of 2',new(insertion(lam),3)),('budget 1 instead of 2',new(insertion(lam),1)),('weights shrink by 1/3',new(insertion(third))),('weights equal',new(insertion(flat))),('CONTROL weights reversed',new(insertion(lam[::-1])))]
    print('%-32s %-12s %-10s %-16s %s'%('changed ingredient','first query','best','opening loss','copying loss (least, greatest)'))
    for name,g in T:
        c=carry(old,g) if g.K>=old.K else (g.Q(g.start(),1,old.openings()[0]-1)/g.value(),)*2+(None,None)
        print('%-32s %-12s %-10s %s to %s   %s'%(name,g.openings(),f(g.value()),f(c[0]),f(c[1]),'-' if c[2] is None else f(c[2])+' to '+f(c[3])))
    print('threshold known before reading:')
    for q in range(1,10):
        tau=F(q,10); g=new(insertion(lam,tau)); c=carry(old,g); print('   t=%.1f first query %-14s best %s opening loss %s copying loss %s to %s'%(tau,g.openings(),f(g.value()),f(c[1]),f(c[2]),f(c[3])))
    G8=[F(i,8) for i in range(9)]; o8=Game(n,K,G8,insertion(lam)); a8=Game(n,K,G8,avg_leaf(n,G8,lam),avg=True); c=carry(o8,a8)
    print('grid of 9 values: base',f(o8.value()),o8.openings(),'| average over lists and thresholds: first query',a8.openings(),'best',f(a8.value()),'by first query',[f(a8.Q(a8.start(),K,i)/a8.value()) for i in range(n)],'opening loss',f(c[1]),'copying loss',f(c[2]),'to',f(c[3]))
    # control across objectives: one value unread
    G2=G8; b=Game(3,2,G2,insertion(half(3)))
    for nm,l in (('reconstruction',reconstruct(half(3))),('weighted sum',total(half(3)))): print('CONTROL n=3, K=2, insertion to',nm,[f(x) for x in carry(b,Game(3,2,G2,l))])
if __name__=='__main__': main()
