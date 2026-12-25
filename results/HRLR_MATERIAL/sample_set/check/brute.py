import re, itertools, collections
def P(s): return [(a,b,int(w)) for a,b,w in re.findall(r'(\w+)-(\w+) ([+-]?\d+)',s)]
prob=(P("A-G 8, A-H 10, B-I 7, B-K 13, C-K 8, C-L 9, D-F 9, D-G 7, F-I 3, H-L 14"),P("A-J 7, B-D 11, C-D 6, E-F 5, E-G 12, E-J 4"),"ABCDEFGHIJKL")
near=(P("A-C 10, A-E 8, B-E 6, B-H 11, C-G 6, D-E 8, D-I 3, G-H 9"),P("A-H 11, B-F 13, D-F 4, F-I 14"),"ABCDEFGHI")
false=(P("A-H 7, B-I 3, C-D 12, D-E 13, E-G 6, E-I 14, F-I 9, H-I 12"),P("A-C 7, B-C 10, B-D 7, B-J 9, E-H 9, G-H 14"),"ABCDEFGHIJ")
J=P("a1-a2 -3, a1-b1 -13, a2-a3 -14, a2-b2 -3, a3-a4 -10, a3-b3 -12, a4-a5 -10, a4-b4 +12, a5-b5 +10, b1-b2 +10, b2-b3 -5, b3-b4 -14, b4-b5 +11")
def two(S,L,V):
    c=collections.Counter(); best=[]
    for m in range(1<<(len(V)-1)):
        x={v:(m>>i)&1 for i,v in enumerate(V)}
        t=sum(w for a,b,w in S if x[a]!=x[b])-sum(w for a,b,w in L if x[a]!=x[b])
        c[t]+=1; best.append((t,''.join(v for v in V if x[v])))
    best.sort(reverse=True); return c,best
def parts(n):   # restricted growth strings
    def rec(i,m,cur):
        if i==n: yield cur; return
        for k in range(m+1):
            cur[i]=k; yield from rec(i+1,max(m,k+1),cur)
    yield from rec(0,0,[0]*n)
def multi(S,L,V,maxk=99):
    b=-10**9;arg=[]
    ix={v:i for i,v in enumerate(V)}
    S=[(ix[a],ix[b],w) for a,b,w in S];L=[(ix[a],ix[b],w) for a,b,w in L]
    for p in parts(len(V)):
        if max(p)+1>maxk: continue
        t=sum(w for a,b,w in S if p[a]!=p[b])-sum(w for a,b,w in L if p[a]!=p[b])
        if t>b:b=t;arg=[p[:]]
        elif t==b:arg.append(p[:])
    return b,arg
for n,(S,L,V) in dict(problem=prob,near=near,false_two_banks=false).items():
    c,b=two(S,L,V); print(n,'pairs',len(S)+len(L),'sumS',sum(w for *_,w in S),'sumL',sum(w for *_,w in L),'top5',b[:5],'n distinct values',len(c))
print('false free banks',multi(*false)); 
V=sorted({x for a,b,_ in J for x in(a,b)}); r=[]
for m in range(1<<9):
    x={v:1 if (m>>i)&1 else -1 for i,v in enumerate(V)}
    r.append((sum(-j*x[a]*x[b] for a,b,j in J),[v for v in V if x[v]==1]))
r.sort(); print('far',r[:4],'sum|J|',sum(abs(j) for *_,j in J))
# far as net-saving
S=[(a,b,-j) for a,b,j in J if j<0];L=[(a,b,j) for a,b,j in J if j>0]
print('far as max net',two(S,L,V)[1][:3])
# claims
def val(x,S,L): return sum(w for a,b,w in S if (a in x)!=(b in x))-sum(w for a,b,w in L if (a in x)!=(b in x))
print('claimed placement BCDH',val('BCDH',*prob[:2]),'near CEH',val('CEH',*near[:2]))
# cycles
def cycles(S,L):
    E={};sg={}
    for a,b,w in S: E.setdefault(a,{})[b]=w;E.setdefault(b,{})[a]=w; sg[frozenset((a,b))]=1
    for a,b,w in L: E.setdefault(a,{})[b]=w;E.setdefault(b,{})[a]=w; sg[frozenset((a,b))]=0
    out=set();res=[]
    def dfs(s,v,path):
        for u in E[v]:
            if u==s and len(path)>2:
                k=frozenset(frozenset((path[i],path[(i+1)%len(path)])) for i in range(len(path)))
                if k not in out: out.add(k); res.append((len(path),'-'.join(path),sum(sg[e] for e in k)))
            elif u not in path and u>s: dfs(s,u,path+[u])
    for s in E: dfs(s,s,[s])
    return sorted(res),{v:len(E[v]) for v in E}
for n,(S0,L0) in dict(problem=prob[:2],near=near[:2],false=false[:2],far=(S,L)).items():
    c,d=cycles(S0,L0); print(n,len(d),'nodes',len(S0)+len(L0),'edges, independent cycles',len(S0)+len(L0)-len(d)+1); print('  ',c); print('   deg',sorted(d.items(),key=lambda t:-t[1]))
# min wrong weights and which sets reach
