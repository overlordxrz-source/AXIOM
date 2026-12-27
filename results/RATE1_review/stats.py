"""Own code (nothing imported from the repo): finder measure, ranges by notes and by rules, seeds, writers, rate range, shelf size."""
import json, re, math, collections, itertools, numpy as np, sys
sys.path.insert(0,'/Users/overlord/Projects/AXIOM/results/RATE1_review')
from compare import I, C, J, G, P, blind, mine, bs
A=np.load('/private/tmp/claude-501/s/723110316957/scratchpad/blind1/rate1.npy').astype(np.float64); print('vectors',A.shape,'finite',np.isfinite(A).all())
n=len(I); bl=np.array(blind); iu=np.triu_indices(len(bl),1); pos={b:k for k,b in enumerate(blind)}
unit=lambda X:X/np.linalg.norm(X,axis=1,keepdims=True)
def prep(X,z=True):
    if z: X=(X-X.mean(0))/(X.std(0)+1e-9)
    M=unit(X); M=M@M.T; return M
def center(M):   # background of each note taken off, diagonal left out
    M=M.copy(); m=len(M); off=~np.eye(m,dtype=bool); r=(M*off).sum(1)/(m-1); return M-r[:,None]-r[None]+M[off].mean()
def words(stem):
    T=[re.findall(r"[a-z]+",x['text'].lower()) for x in I]; stop=set("a an the of to in on at by for from with and or but if then than that this these those it its he she they them his her their is are was were be been being as not no so do does did has have had will would may can must only when where which who whom what while into onto over under out up down off again once before after until each every one two three all any both other another same such more most less least very also there here you your i we".split())
    S=[[ (stem(w)) for w in t if w not in stop and len(w)>1] for t in T]; V={w:k for k,w in enumerate(sorted({w for s in S for w in s}))}; X=np.zeros((n,len(V)))
    for i,s in enumerate(S):
        for w,c in collections.Counter(s).items(): X[i,V[w]]=1+math.log(c)
    return X*(np.log((1+n)/(1+(X>0).sum(0)))+1)
def st(w):
    for e in ('ingly','edly','ings','ing','ied','ies','ed','es','ly','s','e'):
        if w.endswith(e) and len(w)-len(e)>=3: return w[:-len(e)]
    return w
S={'step 29':center(prep(A[:,1])),'step 0':center(prep(A[:,0])),'words':center(prep(words(st),False))}
R0={'step 29':prep(A[:,1]-A[:,1].mean(0),False),'step 0':prep(A[:,0]-A[:,0].mean(0),False),'words':prep(words(st),False)}
def share(M,pairs):
    v=M[np.ix_(bl,bl)][iu]; s=np.sort(v); return np.array([np.searchsorted(s,M[p])/(len(s)-1) for p in pairs])
# rules: groups joined through shared notes
def groups(pairs):
    par={}; 
    def f(x):
        par.setdefault(x,x)
        while par[x]!=x: x=par[x]
        return x
    for a,b in pairs: par[f(a)]=f(b)
    g=collections.defaultdict(list)
    for k,p in enumerate(pairs): g[f(p[0])].append(k)
    return list(g.values())
def rng(d,pairs,kind,seed=1,N=10000):
    g=np.random.default_rng(seed); 
    if kind=='notes':
        nn=sorted({i for p in pairs for i in p}); ix={x:k for k,x in enumerate(nn)}; a=np.array([ix[p[0]] for p in pairs]); b=np.array([ix[p[1]] for p in pairs]); w=g.multinomial(len(nn),[1/len(nn)]*len(nn),size=N); q=w[:,a]*w[:,b]
    else:
        gr=groups(pairs); m=g.multinomial(len(gr),[1/len(gr)]*len(gr),size=N); lab=np.zeros(len(pairs),int)
        for k,v in enumerate(gr): lab[v]=k
        q=m[:,lab].astype(float)
        if kind=='rules, one vote each': q=q/np.array([len(gr[l]) for l in lab])
    t=q.sum(1); o=(q@d)[t>0]/t[t>0]; return np.quantile(o,[.025,.975])
far=[p for p in C if mine[p][1]=='far']; near=[p for p in C if mine[p][1]!='far']; op=[p for p in P if set(p)<=bs and p in G['readers'] and J['opus'][p][0]=='SAME']
print('confirmed',len(C),'rules',len(groups(C)),'| far',len(far),'rules',len(groups(far)),'| near',len(near))
for nm,SS in (('note background off',S),('plain cosine',R0)):
    print('\n##',nm)
    for name,Q in (('confirmed',C),('far',far),('near',near),('SAME by opus',op)):
        E={f:share(M,Q) for f,M in SS.items()}; print(f" {name} n={len(Q)}:",{f:round(e.mean(),3) for f,e in E.items()})
        for g in ('words','step 0'):
            d=E['step 29']-E[g]; gr=groups(Q); by=np.array([d[v].mean() for v in gr]); print(f"   step 29 less {g}: {d.mean():+.3f}", *(f"| {k} [{a:+.3f}, {b:+.3f}]" for k in ('notes','rules','rules, one vote each') for a,b in [rng(d,Q,k)]), f"| by rules mean {by.mean():+.3f}, better in {(by>0).sum()} of {len(by)}")
d=share(S['step 29'],C)-share(S['words'],C); lo=[rng(d,C,'notes',s)[0] for s in range(40)]; print('\nlower end of the note range over 40 seeds: %.4f to %.4f, above 0 in %d'%(min(lo),max(lo),sum(x>0 for x in lo)))
print('\nfirst partner, place among the other blind notes')
for name,Q in (('confirmed',C),('far',far)):
    pa=collections.defaultdict(set); [(pa[a].add(b),pa[b].add(a)) for a,b in Q]; L={}
    for f,M in S.items(): L[f]={i:1+min(sum(M[i,j]>M[i,q] for j in blind if j!=i and j not in pa[i]) for q in pa[i]) for i in pa}; print(f"   {name} {f}: median {np.median(list(L[f].values())):.0f} mean {np.mean(list(L[f].values())):.1f} of {len(pa)} notes")
    gr=[{x for k in v for x in Q[k]} for v in groups(Q)]
    for g in ('words','step 0'):
        h=np.array([np.mean([math.log(L[g][i]/L['step 29'][i]) for i in v]) for v in gr]); k=(h>0).sum(); m=(h!=0).sum(); pv=2*min(.5,sum(math.comb(m,j) for j in range(k,m+1))/2**m)
        b=np.random.default_rng(2).choice(h,(20000,len(h))).mean(1); print(f"     log place, {g} less step 29, by rules: {h.mean():+.2f} [{np.quantile(b,.025):+.2f}, {np.quantile(b,.975):+.2f}] = factor {math.exp(h.mean()):.1f}; step 29 ahead in {k} of {m} rules, sign test p={min(1,pv):.2f}")
print('\nnotes: writer and wording')
w=lambda i:I[i]['writer']; ar=lambda i:I[i]['arm']; cnt=collections.Counter; allp=list(itertools.combinations(blind,2))
for nm,f in (('writer',w),('wording',ar),('same call',lambda i:w(i)+' '+ar(i))):
    key=lambda p:'/'.join(sorted((f(p[0]),f(p[1])))) if nm!='same call' else ('same call' if f(p[0])==f(p[1]) else 'two calls'); a=cnt(map(key,allp)); c=cnt(map(key,C)); r=collections.Counter(key(C[v[0]]) if len({key(C[k]) for k in v})==1 else 'several' for v in groups(C)); print(' ',nm,{k:f"{c[k]} of {a[k]} (1 in {a[k]/c[k]:.0f})" if c[k] else f"0 of {a[k]}" for k in a},'| rules',dict(r))
print('\nreaders among blind pairs'); F={}
for x in json.load(open('/Users/overlord/Projects/AXIOM/results/RATE1/read.json')): F[x['id'].split()[1]]={tuple(sorted(map(int,re.findall(r'\d+',l)[:2]))) for l in x['answer'].splitlines() if re.match(r'\s*\d+ *\| *\d+',l)}
bp=set(allp); Fb={k:v&bp for k,v in F.items()}; cs=set(C); ops=set(op); print({k:len(v) for k,v in Fb.items()},'both',len(Fb['sonnet']&Fb['opus']),'| of the confirmed:',{k:len(v&cs) for k,v in Fb.items()},'both',len(Fb['sonnet']&Fb['opus']&cs),'| of SAME by opus',{k:len(v&ops) for k,v in Fb.items()})
print('  opus judge on what the opus reader brought: SAME',sum(J['opus'][p][0]=='SAME' for p in Fb['opus']),'of',len(Fb['opus']),'| sonnet judge on pairs of the opus reader alone: SAME',sum(J['sonnet'][p][0]=='SAME' for p in Fb['opus']-Fb['sonnet']),'of',len(Fb['opus']-Fb['sonnet']))
print('  blind x planted pairs listed:',{k:sorted(p for p in v if (p[0] in bs)!=(p[1] in bs)) for k,v in F.items()})
a,b,c=len(Fb['sonnet']&cs),len(Fb['opus']&cs),len(Fb['sonnet']&Fb['opus']&cs); print('  two-reader estimate of confirmed pairs (if they missed independently):',round((a+1)*(b+1)/(c+1)-1,1))
s60=set(json.load(open('/Users/overlord/Projects/AXIOM/results/RATE1_review/draw60.json'))); print('  among the 60: readers',{k:sorted(p for p in v if set(p)<=s60) for k,v in Fb.items()},'confirmed',[p for p in C if set(p)<=s60],'my SAME',json.load(open('/Users/overlord/Projects/AXIOM/results/RATE1_review/my60.json'))['SAME'])
print('\nrate: range by drawing the 240 notes again (pairs of a note with its own copy left out)'); g=np.random.default_rng(4); w_=g.multinomial(240,[1/240]*240,size=20000); ia=[pos[p[0]] for p in C]; ib=[pos[p[1]] for p in C]; k=(w_[:,ia]*w_[:,ib]).sum(1); tot=(240*240-(w_**2).sum(1))/2; r=k/tot; print('  confirmed on 28,680 pairs: 95%% range %.0f to %.0f; 1 in %.0f to 1 in %.0f; share of draws with 24 or more %.2f, 5 or fewer %.2f'%(*(np.quantile(r,[.025,.975])*28680),1/np.quantile(r,.975),1/np.quantile(r,.025),(r*28680>=24).mean(),(r*28680<=5.5).mean()))
print('\nshelf for an even chance (coverage carried on from group sizes, Chao and Jost)')
for name,Q in (('confirmed',C),('far',far),('SAME by opus',op)):
    z=[len({x for k in v for x in Q[k]}) for v in groups(Q)]; f1=240-sum(z); f2=sum(x==2 for x in z); q=239*f1/(239*f1+2*f2); m=(math.log(f1/240)-math.log(.5))/-math.log(q); print(f"   {name}: groups {sorted(z,reverse=True)}, alone {f1}; by lot {math.log(2)*28680/len(Q):.0f}; with lumps about {240+m:.0f}")
pl=[tuple(p) for p in sorted(G['planted'])]; print('\nplanted pairs, share behind:',{f:round(share(M,pl).mean(),3) for f,M in S.items()}, '| words of a planted note',round(np.mean([len(I[i]['text'].split()) for p in pl for i in p])),'blind',round(np.mean([len(I[i]['text'].split()) for i in blind])))
