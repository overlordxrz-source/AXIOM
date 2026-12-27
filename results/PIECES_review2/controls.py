"""harder controls for the direct finder (own code): worlds with fixed directions but no independent parts, worlds where operations move two parts, real views with a few exceptions. Then: is the claimed view of any use there?  controls.py PRIME WORLDS"""
import sys,random,statistics as S
from collections import deque
import heapq
p,W=int(sys.argv[1]),int(sys.argv[2]); r=random.Random(f'controls {p}'); g=3
def inv(M):
    A=[list(M[i])+[int(i==j) for j in range(g)] for i in range(g)]
    for c in range(g):
        k=next((i for i in range(c,g) if A[i][c]%p),None)
        if k is None: return None
        A[c],A[k]=A[k],A[c]; q=pow(A[c][c],-1,p); A[c]=[x*q%p for x in A[c]]
        for i in range(g):
            if i!=c: q=A[i][c]; A[i]=[(x-q*y)%p for x,y in zip(A[i],A[c])]
    return [row[g:] for row in A]
def lot():
    while True:
        M=[[r.randrange(p) for _ in range(g)] for _ in range(g)]; N=inv(M)
        if N and all(sum(x!=0 for x in row)>=2 for row in M+N): return M,N
perm=lambda: r.sample(range(p),p)
def ops(kind):
    """list of functions on hidden places (tuples)"""
    out=[]
    for i in range(12):
        q=i%3; s=(q+1)%3
        if kind=='mixed': t=perm(); f=lambda u,q=q,t=t: tuple(t[a] if j==q else a for j,a in enumerate(u))
        if kind=='by lot (as in the text)': f=lambda u: tuple(r.randrange(p) for _ in u)
        if kind=='two parts, same amount':   # q moves by its table, s moves by the same amount
            t=perm(); f=lambda u,q=q,s=s,t=t: tuple((a+t[u[q]]-u[q])%p if j in(q,s) else a for j,a in enumerate(u))
        if kind=='amount depends on another part':
            t=[perm() for _ in range(p)]; f=lambda u,q=q,s=s,t=t: tuple(t[u[s]][a] if j==q else a for j,a in enumerate(u))
        if kind=='amount depends on both others':
            seed=r.random(); tab={}
            def f(u,q=q,seed=seed,tab=tab):
                k=tuple(a for j,a in enumerate(u) if j!=q)
                if k not in tab: tab[k]=random.Random(f'{seed}{k}').sample(range(p),p)
                return tuple(tab[k][a] if j==q else a for j,a in enumerate(u))
        if kind=='two parts, own tables':
            t,t2=perm(),perm(); f=lambda u,q=q,s=s,t=t,t2=t2: tuple(t[a] if j==q else t2[a] if j==s else a for j,a in enumerate(u))
        if kind.startswith('1 of 12'):
            t,t2=perm(),perm(); f=(lambda u,q=q,s=s,t=t,t2=t2: tuple(t[a] if j==q else t2[a] if j==s else a for j,a in enumerate(u))) if i==0 else (lambda u,q=q,t=t: tuple(t[a] if j==q else a for j,a in enumerate(u)))
        if kind.startswith('second part at'):
            share=int(kind.split()[3][:-1])/100; t,t2=perm(),perm(); bad={a for a in range(p) if r.random()<share}
            f=lambda u,q=q,s=s,t=t,t2=t2,bad=bad: tuple(t[a] if j==q else t2[a] if j==s and u[q] in bad else a for j,a in enumerate(u))
        out.append(f)
    return out
def direct(F,M,K=3):
    D=set(); per=[]; raw=[]
    for o,f in enumerate(F):
        Sx=set()
        for _ in range(K):
            u=tuple(r.randrange(p) for _ in range(g)); v=f(u); d=[sum(M[i][j]*(v[j]-u[j]) for j in range(g))%p for i in range(g)]; raw.append((o,d))
            c=next((x for x in d if x),None)
            if c is None: continue
            k=pow(c,-1,p); Sx.add(tuple(x*k%p for x in d))
        per.append(Sx); D|=Sx
    V=inv([list(c) for c in zip(*D)]) if len(D)==g else None
    return (V if V and all(len(x)<=1 for x in per) else None),raw
def listview(raw):
    best=[]
    for w in [(1,a,c) for a in range(p) for c in range(p)]+[(0,1,a) for a in range(p)]+[(0,0,1)]:
        mv={o for o,d in raw if (w[0]*d[0]+w[1]*d[1]+w[2]*d[2])%p}
        if mv: best.append((len(mv),w))
    best.sort(); return [w for _,w in best[:g]],[c for c,_ in best[:g]]
def isview(V,N): return all(any(all((a[i]*b[j]-a[j]*b[i])%p==0 for i in range(g) for j in range(g)) for b in N) for a in V)
def search(F,st,goal,score,cap=400000):
    n=c=0; seen={st}; Q=[(0,0,st)]
    while Q:
        x=heapq.heappop(Q)[2]
        for f in F:
            y=f(x); n+=1
            if y==goal: return n
            if y not in seen: seen.add(y); c+=1; heapq.heappush(Q,(score(y),c,y))
        if n>cap: return cap
    return None
def at(F,st,d):
    seen={st}; L=[st]
    for _ in range(d):
        nx=[]
        for x in L:
            for f in F:
                y=f(x)
                if y not in seen: seen.add(y); nx.append(y)
        if not nx: return None
        L=nx
    return r.choice(L)
for kind in ('mixed','by lot (as in the text)','two parts, same amount','amount depends on another part','amount depends on both others','two parts, own tables','1 of 12 operations moves two parts','second part at 10% of places','second part at 30% of places'):
    claim=right=lr=0; mem=[]; vw=[]
    for w in range(W):
        M,N=lot(); F=ops(kind); V,raw=direct(F,M); claim+=V is not None; right+=V is not None and isview(V,N)
        if w<20 and kind!='by lot (as in the text)':
            Vl,_=listview(raw); lr+=isview(Vl,N) and len({tuple(x) for x in Vl})==3
            Vu=V or (Vl if kind!='two parts, own tables' else None)
            if Vu:
                st=tuple(r.randrange(p) for _ in range(g)); goal=at(F,st,5 if p>31 else 6)
                if goal:
                    sh=lambda u:[sum(M[i][j]*u[j] for j in range(g))%p for i in range(g)]; tg=[sum(a*b for a,b in zip(x,sh(goal)))%p for x in Vu]
                    mem.append(search(F,st,goal,lambda y:0)); vw.append(search(F,st,goal,lambda y:-sum(sum(a*b for a,b in zip(x,sh(y)))%p==z for x,z in zip(Vu,tg))))
    print(f'{kind:38s} direct finder claims a view in {claim} of {W}, it is the hidden one in {right} | list finder: hidden view in {lr} of 20'+(f' | goals 6 away: memory median {S.median(mem):.0f}, with the claimed or listed view median {S.median(vw):.0f} ({len(mem)} worlds)' if mem else ''),flush=True)
