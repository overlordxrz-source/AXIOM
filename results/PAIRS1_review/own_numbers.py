# The five numbers of PAIRS1 a second time. Written by the reviewer, uses nothing from pairs_read.py.
#   python3 -B own_numbers.py GENFILE EXPLODE COUNTFILE...
# Bounds are checked in exact fractions: scipy only proposes weights, the inequality below is then valid for ANY weights.
import sys,random,json
from fractions import Fraction as Fr
from collections import Counter,defaultdict
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
KEEP=19
gen,expl,files=sys.argv[1],int(sys.argv[2]),sys.argv[3:]
grp={}; comp={}
for l in open(gen):
    if l.startswith('G '): p=l.split(' '); grp[int(p[1])]=int(p[2]); comp[int(p[1])]=l.rstrip('\n').split(' ',5)[5]
lab={}; sol={}; txt={}
for f in files:
    done=False
    for l in open(f):
        if l.startswith('finished'): done=True
        if not l.startswith('L '): continue
        head,tail=l.rstrip('\n').rsplit('|',1); p=head.split(' '); i=int(p[1]); assert i not in lab; lab[i]=int(p[2]); txt[i]=' '.join(p[8:]).strip()
        if lab[i]==2: sol[i]=frozenset(tuple(sorted(map(int,q.split(',')))) for q in tail.split()); assert len(sol[i])==int(p[4])>0
    assert done,f
assert sorted(lab)==list(range(len(lab)))
n=Counter(lab.values()); K=n[2]; nc=len(comp); M=nc*(nc-1)//2
print('loops',len(lab),'labels',dict(sorted(n.items())),'| companions',nc,'pairs',M,'groups',len(set(grp.values())))
C=Fr(sum(map(len,sol.values())),K*M); print('C exact %s/%d = %.6f'%(sum(map(len,sol.values())),K*M,float(C)),'below 1/100:',C<Fr(1,100))
tot=K+n[3]+n[4]+expl; print('D exact %d/%d = %.4f'%(K,tot,K/tot),'| at least 10%:',10*K>=tot,'| at least 200:',K>=200)
# ---- A
def minimal(S):
    r=[]
    for s in sorted(set(S),key=len):
        if not any(t<=s for t in r): r.append(s)
    return r
ms=minimal(sol.values()); R=random.Random(20251225)
def greedy(noise):
    used=set(); c=[]
    for s in sorted(ms,key=lambda s:len(s)*R.uniform(1-noise,1+noise)):
        if used.isdisjoint(s): c.append(s); used|=s
    return c
best=max((greedy(z) for z in [0]+[.3]*400+[.8]*400),key=len)
# local search: one out, as many in as possible
for _ in range(3):
    imp=True
    while imp:
        imp=False
        for k in range(len(best)):
            rest=best[:k]+best[k+1:]; used=set().union(*rest) if rest else set(); add=[]; u=set(used)
            for s in ms:
                if u.isdisjoint(s): add.append(s); u|=s
            if len(add)>1: best=rest+add; imp=True; break
assert all(a.isdisjoint(b) for x,a in enumerate(best) for b in best[:x])
els=sorted(set().union(*ms)); ix={e:i for i,e in enumerate(els)}
row=[];col=[]
for r,s in enumerate(ms):
    for e in s: row.append(r); col.append(ix[e])
z=linprog(np.ones(len(els)),A_ub=-coo_matrix((np.ones(len(row)),(row,col))).tocsr(),b_ub=-np.ones(len(ms)),bounds=(0,1),method='highs')
w=[Fr(int(round(max(0,v)*10**6)),10**6) for v in z.x]; low=min(sum(w[ix[e]] for e in s) for s in ms); assert low>0
ubA=sum(w)/low      # any weights on pairs giving every loop at least 1 bound the number of foreign loops
print('A lower bound (loops checked two by two) %d | upper bound (weights on pairs, exact) %d (%.3f)'%(len(best),int(ubA),float(ubA)))
inv=defaultdict(list)
for i,s in sol.items(): inv[s].append(i)
wit=[min(inv[s]) for s in best]
# ---- N1, N2 on groups
gs=Counter(frozenset(tuple(sorted((grp[a],grp[b]))) for a,b in s) for s in sol.values()); S=list(gs); W=np.array([gs[s] for s in S]); P=sorted(set().union(*S)); pi={p:i for i,p in enumerate(P)}; G=sorted({a for p in P for a in p}); gi={a:i for i,a in enumerate(G)}
inP=[set() for _ in P]
for t,s in enumerate(S):
    for p in s: inP[pi[p]].add(t)
def served1(ch): u=set().union(*[inP[c] for c in ch]) if ch else set(); return sum(int(W[t]) for t in u)
def served2(ch): q=set(ch); return served1([pi[p] for p in P if p[0] in q and p[1] in q])
def anneal(univ,served,starts,steps,seed):
    r=random.Random(seed); top=(-1,None)
    for s in range(starts):
        ch=[]
        if s==0:
            while len(ch)<KEEP:
                b=max((e for e in univ if e not in ch),key=lambda e:(served(ch+[e]),r.random())); ch.append(b)
        else: ch=r.sample(univ,KEEP)
        now=served(ch); T=max(3.,.02*K); cur=ch[:]; loc=(now,ch[:])
        for k in range(steps):
            i=r.randrange(KEEP); e=r.choice(univ)
            if e in cur: continue
            c2=cur[:]; c2[i]=e; v=served(c2); t=T*(1-k/steps)+1e-9
            if v>=now or r.random()<np.exp((v-now)/t): cur,now=c2,v
            if now>loc[0]: loc=(now,cur[:])
        now,cur=loc; imp=True
        while imp:
            imp=False
            for i in range(KEEP):
                for e in univ:
                    if e in cur: continue
                    c2=cur[:]; c2[i]=e; v=served(c2)
                    if v>now: cur,now=c2,v; imp=True
        if now>top[0]: top=(now,cur)
    return top
def bound1():
    if len(P)<=KEEP: return 0
    # served <= sum u_i w_i + the 19 largest of sum over loops of a pair of (1-u_i) w_i
    nS,nP=len(S),len(P); r=[];c=[];v=[]
    for p in range(nP):                       # q_p + t >= sum (1-u_i) w_i
        for t in inP[p]: r.append(p);c.append(t);v.append(-float(W[t]))
        r+= [p,p]; c+=[nS+p,nS+nP]; v+=[-1.,-1.]
    b=[-float(sum(W[t] for t in inP[p])) for p in range(nP)]
    z=linprog(np.r_[W.astype(float),np.ones(nP),KEEP],A_ub=coo_matrix((v,(r,c)),shape=(nP,nS+nP+1)).tocsr(),b_ub=b,bounds=[(0,1)]*nS+[(0,None)]*(nP+1),method='highs')
    u=[min(Fr(1),max(Fr(0),Fr(int(round(x*10**6)),10**6))) for x in z.x[:nS]]
    s=sorted((sum((1-u[t])*int(W[t]) for t in inP[p]) for p in range(nP)),reverse=True)[:KEEP]; top=sum(u[t]*int(W[t]) for t in range(nS))+sum(s); return max(0,K-int(top))
def bound2():
    if len(G)<=KEEP: return 0
    nS,nP,nG=len(S),len(P),len(G); r=[];c=[];v=[];b=[]; k=0      # variables u_i, share s_p (part of pair p put on its first companion, rest on the second), q_a, t
    N=nS+2*nP+nG+1
    for p in range(nP):                        # s1+s2 >= sum (1-u) w
        for t in inP[p]: r.append(k);c.append(t);v.append(-float(W[t]))
        r+=[k,k]; c+=[nS+2*p,nS+2*p+1]; v+=[-1.,-1.]; b.append(-float(sum(W[t] for t in inP[p]))); k+=1
    for a in range(nG):                        # sum of shares <= q_a + t
        for p,(x,y) in enumerate(P):
            if gi[x]==a: r.append(k);c.append(nS+2*p);v.append(1.)
            if gi[y]==a: r.append(k);c.append(nS+2*p+1);v.append(1.)
        r+=[k,k]; c+=[nS+2*nP+a,N-1]; v+=[-1.,-1.]; b.append(0.); k+=1
    z=linprog(np.r_[W.astype(float),np.zeros(2*nP),np.ones(nG),KEEP],A_ub=coo_matrix((v,(r,c)),shape=(k,N)).tocsr(),b_ub=b,bounds=[(0,1)]*nS+[(0,None)]*(2*nP+nG+1),method='highs')
    u=[min(Fr(1),max(Fr(0),Fr(int(round(x*10**6)),10**6))) for x in z.x[:nS]]; load=[Fr(0)]*nG
    for p,(x,y) in enumerate(P):
        need=sum((1-u[t])*int(W[t]) for t in inP[p]); s1=min(need,max(Fr(0),Fr(int(round(z.x[nS+2*p]*10**6)),10**6))); load[gi[x]]+=s1; load[gi[y]]+=need-s1
    top=sum(u[t]*int(W[t]) for t in range(nS))+sum(sorted(load,reverse=True)[:KEEP]); return max(0,K-int(top))
u1=anneal(range(len(P)),served1,3,6000,1) if len(P)>KEEP else (K,list(range(len(P))))
u2=anneal(G,served2,4,6000,2) if len(G)>KEEP else (K,G)
print('N1 lower bound %d (weights, exact) | upper bound %d (own choice of 19 pairs) | pairs of groups in use %d'%(bound1(),K-u1[0],len(P)))
print('N2 lower bound %d (weights, exact) | upper bound %d (own choice of 19 companions) | groups in use %d'%(bound2(),K-u2[0],len(G)))
print('choice N1',[P[c] for c in u1[1]]); print('choice N2',sorted(u2[1])); print('foreign loops found',sorted(wit))
