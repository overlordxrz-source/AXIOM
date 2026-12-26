"""HARD1: problems of one build in growing size, with exact answers.   Rule: research/preregistrations/HARD1.md
python3 -B hard1.py test | make OUT | read OUT TRIES.json | odds"""
import random,itertools,json,sys,math
import networkx as nx
K=lambda a,b:(min(a,b),max(a,b))
SIZE={'S24':(4,6,4),'S40':(5,8,6),'S60':(6,10,8)}      # rows, columns, number of odd regions (the outside counts)
def grid(r,c,rng):
    """grid with some inner lines taken out; faces = list of edge lists, the last one is the outside"""
    E=[((i,j),(i,j+1)) for i in range(r) for j in range(c-1)]+[((i,j),(i+1,j)) for i in range(r-1) for j in range(c)]
    G=nx.Graph(E); inner=[e for e in E if not (e[0][0]==e[1][0] in(0,r-1) or e[0][1]==e[1][1] in(0,c-1))]; rng.shuffle(inner)
    for e in inner[:len(inner)]:
        if G.number_of_edges()<=len(E)-len(inner)//4: break
        if min(G.degree(e[0]),G.degree(e[1]))>2:
            G.remove_edge(*e)
            if not nx.is_biconnected(G): G.add_edge(*e)
    return G
def faces(G):
    ok,emb=nx.check_planarity(G); assert ok; seen=set(); F=[]
    for u,v in emb.edges():
        if (u,v) not in seen: p=emb.traverse_face(u,v,seen); F.append([K(p[i],p[(i+1)%len(p)]) for i in range(len(p))])
    return F
def waste(F,W):
    """cheapest set of pairs that go wrong = cheapest pairing of the odd regions in the dual picture"""
    odd=[i for i,f in enumerate(F) if sum(W[e]>0 for e in f)%2]; D=nx.Graph(); at={}
    for i,f in enumerate(F):
        for e in f: at.setdefault(e,[]).append(i)
    for e,(a,b) in at.items():
        if a!=b and (not D.has_edge(a,b) or D[a][b]['weight']>abs(W[e])): D.add_edge(a,b,weight=abs(W[e]))
    d={a:nx.single_source_dijkstra_path_length(D,a) for a in odd}; H=nx.Graph()
    for a,b in itertools.combinations(odd,2): H.add_edge(a,b,weight=-d[a][b])
    M=nx.max_weight_matching(H,maxcardinality=True) if odd else []
    return sum(d[a][b] for a,b in M),len(odd)
def sweep(r,c,W):
    """second way, row by row over all states of a row"""
    n=min(r,c); m=max(r,c); g=(lambda i,j:(i,j)) if r<=c else (lambda i,j:(j,i)); best={s:0 for s in range(1<<n)}
    for j in range(m):
        inn={s:sum(W.get(K(g(i,j),g(i+1,j)),0) for i in range(n-1) if (s>>i^s>>i+1)&1) for s in range(1<<n)}
        if j: x=[W.get(K(g(i,j-1),g(i,j)),0) for i in range(n)]; cost=[sum(x[i] for i in range(n) if t>>i&1) for t in range(1<<n)]; best={s:max(best[p]+cost[p^s] for p in best)+inn[s] for s in range(1<<n)}
        else: best=inn
    return max(best.values())
def value(W,s): return sum(w for (a,b),w in W.items() if s[a]!=s[b])
def climb(W,s):
    adj={}
    for (a,b),w in W.items(): adj.setdefault(a,[]).append((b,w)); adj.setdefault(b,[]).append((a,w))
    while 1:
        g={a:sum(w if s[a]==s[b] else -w for b,w in adj[a]) for a in adj}; k=max(sorted(g),key=g.get)
        if g[k]<=0: return value(W,s)
        s[k]^=1
def greedy(W):
    """the plain way: settle the biggest numbers first, then improve one array at a time"""
    G=nx.Graph(); T=nx.Graph()
    for (a,b),w in W.items(): G.add_edge(a,b,weight=abs(w))
    T=nx.maximum_spanning_tree(G); r=min(G); s={r:0}
    for a,b in nx.bfs_edges(T,r): s[b]=s[a]^(W[K(a,b)]>0)
    return climb(W,s)
def one(size,rng):
    r,c,odd=SIZE[size]
    while 1:
        G=grid(r,c,rng); F=faces(G); E=sorted(K(*e) for e in G.edges()); W={e:rng.randint(3,14)*rng.choice((1,-1)) for e in E}; w,k=waste(F,W)
        if k!=odd: continue
        top=sum(x for x in W.values() if x>0); a=top-w; assert a==sweep(r,c,W)
        if greedy(W)==a: continue
        V=sorted({v for e in E for v in e}); hit=sum(climb(W,{v:rng.randrange(2) for v in V})==a for _ in range(100))
        if hit>10: continue
        N=[x+y for x in 'bdfgklmnprst' for y in 'aeiou']; rng.shuffle(N); name=dict(zip(V,N)); P=[(*sorted((name[a],name[b])),x) for (a,b),x in W.items()]; rng.shuffle(P); P.sort(key=lambda p:p[:2])
        return dict(size=size,arrays=len(V),pairs=P,answer=a,top=top,waste=w,greedy=greedy(W),climb_hits=hit)
def question(p):
    f=lambda s:', '.join(f'{a}-{b} {abs(x)}' for a,b,x in p['pairs'] if (x>0)==s)
    return f"""A signal processor has two memory banks. Each of {p['arrays']} data arrays must be stored whole in one of the two banks; any number of arrays fits into a bank. The arrays have two-letter names. Only certain pairs of arrays matter. Some pairs are read in the same instruction: if the two arrays lie in different banks, this happens at once and cycles are saved; if they lie in the same bank, nothing is saved. Other pairs are read through one shared address counter: if the two arrays lie in different banks, the counter must be reloaded and cycles are lost; if they lie in the same bank, nothing is lost.
Cycles saved if in different banks: {f(True)}.
Cycles lost if in different banks: {f(False)}.
What is the largest net saving (all savings minus all losses) that a placement can reach? Give one whole number."""
METHOD="""

A method that gives the exact answer here: Start from the sum of all savings and subtract the smallest possible waste. Waste is a saving missed or a loss paid; call such a pair wrong. Draw the arrays as points and the listed pairs as lines so that no two lines cross; this can be done here. The lines divide the paper into regions, and the outside counts as a region, too. Walking once round a region you change bank an even number of times. So a region with an odd number of saving pairs on its border has an odd number of wrong pairs there, every other region an even number. Mark the odd regions. The wrong pairs then form routes that step from region to region across a pair and join the marked regions two by two. Find the way to join all marked regions two by two for which the crossed pairs add up to the fewest cycles. That sum is the smallest waste."""
END='\n\nWork this out by thinking alone. Do not use any tool: no code, no files, no search. Show the main steps briefly. The last line of your reply must be exactly "ANSWER: " followed by your number.'
RECALL='\n\nDo not solve this. Do not use any tool. Name up to three problems from fields outside computing that have exactly the same mathematical form, the closest first, each in one line: the field, and what the arrays, the banks and the two sorts of pairs become there.'
def rule1(R):
    """R[size]=(bare right, told right) of 4 -> size for stage 2, or a word"""
    C=[s for s in R if R[s][0]<=2 and R[s][1]>=3]
    if C: return max(C,key=lambda s:(R[s][0],-int(s[1:])))
    if all(b>=3 for b,_ in R.values()): return 'BIGGER'
    return 'WRONG KNOB'
def rule2(b,t,n=12): return b<=8 and t-b>=5
if __name__=='__main__':
    w=sys.argv[1]
    if w=='test':
        rng=random.Random(5)
        for _ in range(60):
            r,c=rng.choice([(3,3),(3,4),(4,4)]); G=grid(r,c,rng); W={K(*e):rng.randint(3,14)*rng.choice((1,-1)) for e in G.edges()}; V=sorted(G); top=sum(x for x in W.values() if x>0)
            br=max(value(W,dict(zip(V,((m>>i)&1 for i in range(len(V)))))) for m in range(1<<len(V)-1)); x=top-waste(faces(G),W)[0]; assert br==x==sweep(r,c,W),(br,x,sweep(r,c,W))
        F=faces(G); bad=dict(W); e=next(iter(bad)); bad[e]=-bad[e]; print('60 small cases: brute force, pairing and sweep agree; one sign turned changes the pairing answer:',sum(x for x in bad.values() if x>0)-waste(F,bad)[0]!=br)
    if w=='make':
        O=sys.argv[2]; rng=random.Random(20261226); P=[]
        for st,n in(('stage1',4),('stage2',12)):
            for s in SIZE:
                for i in range(n): p=one(s,rng); p.update(id=f'{st}_{s}_{i+1}',stage=st); P.append(p)
        json.dump(P,open(O+'/problems.json','w'),indent=0)
        for s in SIZE: q=[p for p in P if p['size']==s]; print(s,'arrays',q[0]['arrays'],'pairs',min(len(p['pairs']) for p in q),'to',max(len(p['pairs']) for p in q),'| waste',sorted(p['waste'] for p in q),'| plain way misses by',sorted(p['answer']-p['greedy'] for p in q),'| best of single climbs right',sum(p['climb_hits'] for p in q)/len(q),'%')
        assert len({p['id'] for p in P})==len(P)
    if w=='odds':
        B=lambda n,p:[math.comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
        for b,t in((.45,.45),(.8,.8),(.1,.1),(.45,.9),(.3,.8),(.1,.8),(.45,.7),(0,.6)): x,y=B(12,b),B(12,t); u,v=B(4,b),B(4,t); print(f'bare {b} told {t}: stage 1 picks it {sum(u[:3])*sum(v[3:]):.2f}, stage 2 passes {sum(x[i]*y[j] for i in range(13) for j in range(13) if rule2(i,j)):.3f}')
