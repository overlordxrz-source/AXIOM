"""Invented tables put through the rule program pairs_read.py (imported, unchanged), plus my own exact numbers:
 s = most loops that share no companion at all; a = requirement A (exact, own integer program); tau = anchor number;
 E = fewest pairs serving all loops; W = smallest set of companions containing a full valid pair for every loop;
 share versions: the same when only 90% of the loops must be served.   python3 -B tables.py"""
import sys,itertools as it,random,numpy as np
sys.dont_write_bytecode=True; sys.path.insert(0,'../../experiments/pairs')
import pairs_read as P
from collections import Counter
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import lil_matrix
def ilp(c,rows,lo,hi,n,limit=60):
    A=lil_matrix((len(rows),n))
    for r,x in enumerate(rows):
        for j,v in x.items(): A[r,j]=v
    z=milp(np.array(c,float),constraints=LinearConstraint(A.tocsr(),lo,hi),integrality=np.ones(n),bounds=Bounds(0,1),options=dict(time_limit=limit)); return z
def packing(sets):                       # exact: most sets with nothing in common
    sets=P.smallest(sets); use={}
    for i,s in enumerate(sets):
        for e in s: use.setdefault(e,{})[i]=1
    z=ilp([-1]*len(sets),list(use.values()),0,1,len(sets)); return round(-z.fun),int(np.floor(-z.mip_dual_bound+1e-6))
def cover(sol,kind,share=1.0):
    """kind 'touch' (anchor number), 'pair' (fewest pairs), 'parts' (companions containing a full pair); returns (found, certified lower bound)"""
    w=Counter(frozenset(frozenset(p) for p in s) for s in sol); T=list(w); K=sum(w.values())
    C=sorted({a for s in T for p in s for a in p}); ps=sorted({tuple(sorted(p)) for s in T for p in s}); nc,np_=len(C),len(ps); ci={a:i for i,a in enumerate(C)}; pi={p:i for i,p in enumerate(ps)}
    nz=len(T); n=nc+np_+nz; rows=[];lo=[];hi=[]
    for t,s in enumerate(T):
        r={nc+np_+t:-1}
        if kind=='touch':
            for a in {a for p in s for a in p}: r[ci[a]]=1
        else:
            for p in s: r[nc+pi[tuple(sorted(p))]]=1
        rows.append(r);lo.append(0);hi.append(np.inf)
    if kind=='parts':
        for p,i in pi.items():
            for a in p: rows.append({ci[a]:1,nc+i:-1});lo.append(0);hi.append(np.inf)
    rows.append({nc+np_+t:w[s] for t,s in enumerate(T)});lo.append(int(np.ceil(share*K-1e-9)));hi.append(np.inf)
    c=[1 if kind!='pair' else 0]*nc+[1 if kind=='pair' else 0]*np_+[0]*nz; z=ilp(c,rows,lo,hi,n); return round(z.fun),int(np.ceil(z.mip_dual_bound-1e-6))
def tab(name,C,sol,other=0,full=True):
    print('\n###',name); lab=[2]*len(sol)+[3]*other; r=P.judge(name,C,lab,sol); ok=bool(r and r[0])
    U=[frozenset(a for p in s for a in p) for s in sol]; f=lambda t:'%d'%t[0] if t[0]==t[1] else '%d..%d'%(min(t),max(t))
    if full: print('   mine: s %s | a %s | tau %s | E %s | W %s || for 90%% of the loops: tau %s | E %s | W %s'%(f(packing(U)),f(packing([frozenset(frozenset(p) for p in s) for s in sol])),f(cover(sol,'touch')),f(cover(sol,'pair')),f(cover(sol,'parts')),f(cover(sol,'touch',.9)),f(cover(sol,'pair',.9)),f(cover(sol,'parts',.9))))
    k=np.array([len(s) for s in sol]); one=Counter(p for s in sol for p in s).most_common(1)[0]; print('   mine: the most useful pair serves %.1f%% of the loops, the most useful companion takes part in %.1f%%'%(100*one[1]/len(sol),100*Counter(a for u in U for a in u).most_common(1)[0][1]/len(sol))); return ok
if __name__=='__main__':
    C=167; s1=lambda a,b:{(min(a,b),max(a,b))}
    # ---- question 1: tables that pass although the field is poor
    tab('T1 one pair serves 181 loops, 19 further loops with a pair of their own',C,[s1(0,1)]*181+[s1(2*i,2*i+1) for i in range(1,20)],1700)
    tab('T2 one pair serves 4,981 loops, 19 further loops',C,[s1(0,1)]*4981+[s1(2*i,2*i+1) for i in range(1,20)],2000)
    tab('T3 one hub in 1,000 loops with 50 partners, 19 further loops without it',C,[s1(0,1+i%50) for i in range(1000)]+[s1(60+2*i,61+2*i) for i in range(19)],1000)
    tab('T4 8 companions serve 280 loops, 13 further loops',C,[s1(i,j) for i in range(8) for j in range(i+1,8) for _ in range(10)]+[s1(20+2*i,21+2*i) for i in range(13)],1000)
    # ---- question 2: relations and good fields that fail
    tab('T5 star: one hub, 20 partners, 10 loops each',C,[s1(0,i) for i in range(1,21) for _ in range(10)],1000)
    tab('T6 star: one hub, 150 partners, 2 loops each',C,[s1(0,i) for i in range(1,151) for _ in range(2)],1000)
    tab('T7 all 105 pairs of 15 companions, 2 loops each',C,[s1(i,j) for i in range(15) for j in range(i+1,15) for _ in range(2)],1000)
    tab('T8 all 210 pairs of 21 companions, 1 loop each',C,[s1(i,j) for i in range(21) for j in range(i+1,21)],1000)
    tab('T9 10 triangles of companions, 7 loops per pair',C,[s1(3*t+i,3*t+j) for t in range(10) for i,j in((0,1),(0,2),(1,2)) for _ in range(7)],1000)
    b=[]
    for t in range(10):
        p=[(6*t+2*q,6*t+2*q+1) for q in range(3)]; b+=[{p[0],p[1]},{p[0],p[2]},{p[1],p[2]}]*7
    tab('T10 10 blocks of 3 loops that share pairs crosswise',C,b,1000)
    tab('T11 own positive control: 25 separate pairs, 10 loops each',C,[s1(2*i,2*i+1) for i in range(25) for _ in range(10)],1000)
    # greedy search for A misses 20 that exist: 20 loops with 6 pairs of their own, 190 short decoys, each made of one pair of two of them
    own=[[tuple(4*i+x for x in p) for p in it.combinations(range(4),2)] for i in range(20)]; tab('T12 20 foreign loops hidden behind 190 decoys',C,[set(o) for o in own]+[{own[i][0],own[j][0]} for i in range(20) for j in range(i+1,20)],1000)
    # C: easy loops spoil a good field
    R=random.Random(1); allp=list(it.combinations(range(100,167),2)); tab('T13 25 separate pairs x 20 loops, and 250 easy loops (4% of all pairs fit)',C,[s1(2*i,2*i+1) for i in range(25) for _ in range(20)]+[set(R.sample(allp,554)) for _ in range(250)],1000,full=False)
    tab('T14 the 25 separate pairs x 20 loops alone',C,[s1(2*i,2*i+1) for i in range(25) for _ in range(20)],1000,full=False)
    tab('T15 D: 25 separate pairs x 20 loops among 5,000 loops without a listed pair',C,[s1(2*i,2*i+1) for i in range(25) for _ in range(20)],5000,full=False)
