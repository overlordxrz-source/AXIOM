"""Independent scorer (reviewer): everything from the puzzle texts, nothing from key or score.py. python3 -B solve.py"""
import re, glob, json, os, sys, itertools
from collections import deque, defaultdict
R='/Users/overlord/Projects/AXIOM/results/'
def parse(f):
    t=open(f).read(); T={}; 
    for c in 'ABCD':
        blk=t.split(f'Button {c}\n')[1].split('\n\n')[0].strip().split('\n'); T[c]={}
        for ln in blk:
            m=re.match(r'a=(\d+): (.*)$',ln); a=int(m[1]); es=m[2].split(' | ')
            for b,e in enumerate(es): T[c][(a,b)]=tuple(map(int,e.split(',')))
    s=re.search(r'now shows a=(\d+), b=(\d+)\. Give a sequence of at most (\d+) presses after which it shows a=(\d+), b=(\d+)',t)
    g=list(map(int,s.groups())); tail=t.split('Such a sequence exists.')[1]
    return dict(T=T,start=(g[0],g[1]),limit=g[2],goal=(g[3],g[4]),tail=tail,p=int(re.search(r'each from 0 to (\d+)',t)[1])+1)
def bfs(P):
    D={P['start']:0};N={P['start']:1};Q=deque([P['start']])
    while Q:
        s=Q.popleft()
        for c in 'ABCD':
            u=P['T'][c][s]
            if u not in D: D[u]=D[s]+1;N[u]=0;Q.append(u)
            if D[u]==D[s]+1: N[u]+=N[s]
    return D,N
def fixed(P,c):
    """all mixtures (u:v), up to a factor, that button c leaves untouched on EVERY entry; written as c with a+cb, 'b' for b alone"""
    p=P['p'];out=[]
    for k in list(range(p))+['b']:
        f=(lambda s:s[1]) if k=='b' else (lambda s,k=k:(s[0]+k*s[1])%p)
        if all(f(P['T'][c][s])==f(s) for s in P['T'][c]): out.append(k)
    return out
def follow(P,seq):
    s=P['start']
    for c in seq: s=P['T'][c][s]
    return s
if __name__=='__main__':
    P={}
    for d in ('PURE1','PURE2'):
        for f in glob.glob(R+d+'/texts/*.txt'): P[(d,os.path.basename(f)[:-4])]=parse(f)
    # group into worlds from tables
    W=defaultdict(list)
    for i,q in P.items(): W[json.dumps([sorted((c,s,u) for c in 'ABCD' for s,u in q['T'][c].items()),q['start'],q['goal'],q['limit']])].append(i)
    print('distinct worlds by text',len(W),[len(v) for v in W.values()])
    key={}
    for d in ('PURE1','PURE2'):
        for x in json.load(open(R+d+'/key.json')): key[(d,x['id'])]=x
    for ws in sorted(W.values(),key=lambda v:key[v[0]]['world']):
        q=P[ws[0]];D,N=bfs(q);p=q['p'];g=q['goal']
        ent=[len(q['T'][c]) for c in 'ABCD'];bij=[len(set(q['T'][c].values())) for c in 'ABCD']
        fx={c:fixed(q,c) for c in 'ABCD'}
        ks=sorted({k for v in fx.values() for k in v},key=str)
        # each moving coordinate depends only on itself
        dec=True
        for c in 'ABCD':
            other=[k for k in ks if k not in fx[c]]
            for o in other:
                m={}
                for s,u in q['T'][c].items():
                    a=(s[0]+o*s[1])%p;b=(u[0]+o*u[1])%p
                    if m.setdefault(a,b)!=b: dec=False
        nfix=sum(q['T'][c][s]==s for c in 'ABCD' for s in q['T'][c])
        # the start and goal in the two mixtures
        co={k:((q['start'][0]+k*q['start'][1])%p,(g[0]+k*g[1])%p) for k in ks}
        # forms with small coefs
        def small(k): return min(((abs(u)+abs(v),u,v) for u in range(-9,10) for v in range(-9,10) if (u%p) and (v-k*u)%p==0),default=None)
        print('world',key[ws[0]]['world'],'entries',ent,'bijective',bij,'start',q['start'],'goal',g,'limit',q['limit'],'dist',D[g],'n shortest',N[g],'reached',len(D),'nearer',sum(v<D[g] for v in D.values()),'mixtures',fx,'decoupled',dec,'keymatch',ks==sorted([key[ws[0]]['k'],key[ws[0]]['m']]),'coords',co,'simplest ua+vb',{k:small(k)[1:] for k in ks})
        nw=0
    tot=defaultdict(list)
    for d in ('PURE1','PURE2'):
        for y in json.load(open(R+d+'/run.json')):
            q=P[(d,y['id'])];raw=y['presses'] or '';seq=raw.strip().strip('"').upper()
            clean=bool(re.fullmatch('[ABCD]+',seq)); ok=clean and len(seq)<=q['limit'] and follow(q,seq)==q['goal']
            tot[(d,y['arm'])].append((key[(d,y['id'])]['world'],ok,ok==y['right'],len(seq) if clean else None,repr(raw[:60]) if raw and not clean else ''))
    for a,v in tot.items(): v.sort(); print(a,'right',sum(x[1] for x in v),'of',len(v),'agree with author',all(x[2] for x in v),v)
    tails=defaultdict(set)
    for i,q in P.items():
        tails[(i[0],key[i]['arm'])].add(re.sub(r'\d+','#',re.sub(r'\b[ABCD]\b','X',q['tail'])))
    for a,v in tails.items(): print(a,len(v)); 
