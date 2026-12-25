"""Reads the output of pairs.cpp and applies the rule of PAIRS1.   python3 pairs_read.py FILE [FILE ...]      python3 pairs_read.py selftest
Words: anchor number = the smallest number of companions such that every rescued loop has a valid pair containing at least one of them (exact, by integer programming)."""
import sys,random,itertools as it,numpy as np
from collections import Counter
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import lil_matrix
def smallest(sets):
    """keep only sets that contain no other one"""
    s=sorted({frozenset(x) for x in sets},key=len); r=[]
    for x in s:
        if not any(y<=x for y in r): r.append(x)
    return r
def hit(sets,whole=True,limit=100):
    """least number of elements meeting every set: (certified lower bound, value of the solution found, solution)"""
    sets=smallest(sets); el=sorted(set().union(*sets)); ix={e:i for i,e in enumerate(el)}; A=lil_matrix((len(sets),len(el)))
    for r,x in enumerate(sets):
        for e in x: A[r,ix[e]]=1
    z=milp(np.ones(len(el)),constraints=LinearConstraint(A.tocsr(),lb=1),integrality=np.full(len(el),int(whole)),bounds=Bounds(0,1),options=dict(time_limit=limit)); low=z.mip_dual_bound if whole else z.fun
    return int(np.ceil(low-1e-6)),round(z.fun,3) if z.x is not None else None,[el[i] for i in np.flatnonzero(z.x>.5)] if z.x is not None else []
def packing(sets,tries=300,seed=1):
    """sets that have pairwise nothing in common: as many as a greedy choice with restarts finds (a lower bound)"""
    sets=smallest(sets); R=random.Random(seed); best=[]
    for t in range(tries):
        o=sorted(sets,key=lambda x:len(x)*(1 if t==0 else R.uniform(.6,1.6))); used=set(); c=[]
        for x in o:
            if not used&x: c.append(x); used|=x
        if len(c)>len(best): best=c
    return best
def judge(name,C,lab,sol,out=print):
    """lab: label of every loop (0 nothing, 1 one, 2 pair, 3 no listed pair, 4 answer grows); sol: list of sets of valid pairs for the loops with label 2"""
    M=C*(C-1)//2; n=Counter(lab); K=n[2]; rest=n[2]+n[3]+n[4]; out('%s | companions %d, pairs %d | loops %d: nothing extra %d, one companion %d, a pair %d, no listed pair %d, answer grows %d'%(name,C,M,len(lab),n[0],n[1],K,n[3],n[4]))
    if not K: out('no loop needs a pair: FAIL'); return False
    any_=[frozenset(a for p in s for a in p) for s in sol]; luck=np.mean([len(s)/M for s in sol]); k=np.array([len(s) for s in sol]); pk=packing(sol); lo,hi,cov=hit(any_); strict=packing(any_)
    lp=hit(sol,whole=False)[1]; a1=len(pk)>=20; a2=lo>=20; a3=luck<.01; a4=K>=.1*rest and K>=200
    out('A  foreign loops, no pair works for two of them: at least %d (at most %.1f) | asks 20: %s'%(len(pk),lp,'met' if a1 else 'not met'))
    out('B  anchor number: %s | asks 20: %s'%(lo if lo==hi else 'between %d and %s'%(lo,hi),'met' if a2 else 'not met'+('' if lo==hi or hi<20 else ' (undecided)')))
    out('C  a random pair works for a loop that needs one with chance %.5f | asks below .01: %s'%(luck,'met' if a3 else 'not met'))
    out('D  rescued by a pair %d of %d that nothing smaller solves (%.1f%%) | asks 10%% and 200 loops: %s'%(K,rest,100*K/rest,'met' if a4 else 'not met'))
    ok=a1 and a2 and a3 and a4; out('RULE PAIRS1: %s   (without B, the draft of 05:56: %s)'%('PASS' if ok else 'FAIL','pass' if a1 and a3 and a4 else 'fail'))
    some=Counter(a for x in any_ for a in x); every=Counter(a for s in sol for a in frozenset.intersection(*[frozenset(p) for p in s])); 
    out('beside: loops that share no companion at all, at least %d | tries until the first valid pair, drawn without putting back, mean over loops %.0f; with putting back %.0f; 1/chance %.0f | valid pairs per loop, smallest %d, middle %d, largest %d'%(len(strict),np.mean((M+1)/(k+1)),np.mean(M/k),1/luck,k.min(),np.median(k),k.max()))
    out('beside: the companion that helps most loops takes part in a valid pair of %.0f%% of them and is needed in every valid pair of %.0f%% | loops with one companion needed in every valid pair: %.0f%%'%(100*some.most_common(1)[0][1]/K,100*every[some.most_common(1)[0][0]]/K,100*np.mean([bool(frozenset.intersection(*[frozenset(p) for p in s])) for s in sol])))
    return ok,cov,some,every,pk
def read(files):
    C={};L={}
    for f in files:
        end=False
        for l in open(f):
            if l[:2]=='C ': _,i,s=l.rstrip('\n').split(' ',2); C[int(i)]=s
            elif l[:2]=='L ':
                h,sols=l.rstrip('\n').rsplit(' |',1); w=h.split(' ',8); x=[tuple(map(int,p.split(','))) for p in sols.split()] if w[2]=='2' else [int(p) for p in sols.split()]; L[int(w[1])]=(int(w[2]),x,w[8],int(w[5]),int(w[6]),int(w[7]))
            elif l.startswith('finished'): end=True
        assert end,f+' is not finished'
    assert sorted(L)==list(range(len(L))); return C,L
if __name__=='__main__':
    if sys.argv[1]=='selftest':
        star=[{(0,i)} for i in range(1,21) for _ in range(10)]; r=judge("Astra's table: one helper in every solution",290,[2]*200+[3]*1800,star); assert not r[0] and r[1]==[0]
        far=[{(2*i,2*i+1)} for i in range(25) for _ in range(10)]; r=judge('25 pairs without a common part',290,[2]*250+[3]*1000,far); assert r[0]
        few=[{(i,j)} for i in range(8) for j in range(i+1,8) for _ in range(10)]; r=judge('28 pairs out of 8 companions',290,[2]*280+[3]*1000,few); assert not r[0] and len(r[1])==7
        rnd=random.Random(3)                                          # the anchor number against trying all choices
        for _ in range(40):
            s=[frozenset(rnd.sample(range(9),rnd.randint(1,3))) for _ in range(12)]; b=next(k for k in range(1,10) if any(all(set(c)&x for x in s) for c in it.combinations(range(9),k))); assert hit(s)[:2]==(b,b)
        print('selftest passed'); sys.exit()
    C,L=read(sys.argv[1:]); sol=[set(x[1]) for x in L.values() if x[0]==2]; r=judge(sys.argv[1],len(C),[x[0] for x in L.values()],sol)
    if r:
        print('anchors:'); [print('  %4d loops could use it, %4d cannot do without | %s'%(r[2][a],r[3][a],C[a])) for a in sorted(r[1],key=lambda a:-r[2][a])]
        u=[x for x in L.values() if x[0]==2]; print('pairs that passed the exact test and fell on long lists:',sum(x[4] for x in L.values()),'| fewest repeated value sets among 7,500 long pieces for any accepted loop',min(x[5] for x in u)); print('examples of loops foreign to each other:')
        for p in r[4][:12]: x=next(x for x in u if set(x[1])==set(p)); a,b=x[1][0]; print('  %s   needs   %s   with   %s   (%d valid pairs)'%(x[2],C[a],C[b],len(x[1])))
