# own check of the 60 texts; reads only texts/, notes.json; key.json only at the end for comparison
import re, json, glob, os, collections, sys
root='/Users/overlord/Projects/AXIOM/results/FAR1/'; TD=sys.argv[1] if len(sys.argv)>1 else root+'texts'
P=19; worlds=collections.defaultdict(list); info={}
notes=json.load(open(root+'notes.json'))
for f in sorted(glob.glob(TD+'/*.txt')):
    i=os.path.basename(f)[:-4]; t=open(f).read()
    m=re.search(r'The apparatus now shows a=(\d+), b=(\d+)\. Give a sequence of at most (\d+) presses after which it shows a=(\d+), b=(\d+)\. Such a sequence exists\.',t)
    base,add=t[:m.end()],t[m.end():]
    tabs={}
    for c,body in re.findall(r'Button ([A-D])\n((?:a=\d+: .*\n?)+)',base):
        T={}
        for a,row in re.findall(r'a=(\d+): (.*)',body):
            cells=row.split(' | '); assert len(cells)==P
            for b,x in enumerate(cells): u,v=map(int,x.split(',')); T[int(a),b]=(u,v)
        assert len(T)==P*P; tabs[c]=T
    assert sorted(tabs)==list('ABCD')
    s=(int(m[1]),int(m[2])); g=(int(m[4]),int(m[5])); lim=int(m[3])
    # all projective linear forms u*a+v*b kept by a button: (1,n) for n in 0..18 and (0,1)
    forms=[(1,n) for n in range(P)]+[(0,1)]; kept={}
    for c,T in tabs.items():
        perm=len(set(T.values()))==P*P
        k=[q for q in forms if all((q[0]*x+q[1]*y-q[0]*a-q[1]*b)%P==0 for (a,b),(x,y) in T.items())]
        kept[c]=(perm,k)
    D={s:0}; L=[s]
    while L:
        N=[]
        for z in L:
            for T in tabs.values():
                y=T[z]
                if y not in D: D[y]=D[z]+1; N.append(y)
        L=N
    info[i]=dict(base=base,add=add,kept=kept,s=s,g=g,lim=lim,d=D.get(g),n=len(D),tabs=tabs)
    worlds[base].append(i)
print('files',len(info),'distinct puzzles',len(worlds),'texts each',sorted(collections.Counter(len(v) for v in worlds.values()).items()))
bad=0; mixes=set()
for i,x in info.items():
    ok=all(p and len(k)==1 for p,k in x['kept'].values()); fs={k[0] for p,k in x['kept'].values() if k}
    ok=ok and len(fs)==2 and all(sum(k[0]==f for p,k in x['kept'].values())==2 for f in fs) and not any(f in ((1,1),(1,18),(1,0),(0,1)) for f in fs) and x['d']==9 and x['lim']==12
    if not ok: bad+=1; print('FAULT',i,x['kept'],x['d'],x['lim'])
print('faults',bad,'distances',collections.Counter(x['d'] for x in info.values()),'limits',collections.Counter(x['lim'] for x in info.values()),'reachable',collections.Counter(x['n'] for x in info.values()))
H='\n\nA note from quite another field, which may or may not be of use here: '
src={}
for s in ('unlike','identical'):
    for v,w in enumerate(notes[s]):
        for a,t in w.items(): src[H+t+'\n']=(s,v+1,a)
seen={}
for i,x in info.items():
    if x['add'] in src: seen[i]=src[x['add']]
    elif x['add'].startswith('\n\nOne thing that can happen with tables of this kind'): seen[i]=('own',0,'own')
    else: print('UNKNOWN NOTE',i,x['add'][:80])
print(collections.Counter(seen.values())); print('distinct own texts',len({x['add'] for i,x in info.items() if seen[i][2]=='own'}))
for b,v in worlds.items(): print(sorted((seen[i][2],seen[i][1]) for i in v), {c:k[0][1] for c,(p,k) in info[v[0]]['kept'].items()}, info[v[0]]['s'],info[v[0]]['g'])
K={x['id']:x for x in json.load(open(root+'key.json'))}; f=0
wmap=collections.defaultdict(set)
for i,x in info.items():
    k=K[i]; kp={c:(k['m'] if k['part'][c]=='x' else k['k']) for c in 'ABCD'}
    # x-button changes x=a+kb and keeps a+mb
    if {c:q[0][1] for c,(p,q) in x['kept'].items()}!=kp or k['arm']!=seen[i][2] or k['writer']!=seen[i][1] or tuple(k['start'])!=x['s'] or tuple(k['goal'])!=x['g']: f+=1; print('KEY differs',i)
    wmap[k['world']].add(x['base'])
print('key disagreements',f,'worlds in key with one base each',len(wmap),set(map(len,wmap.values())))
import pickle; pickle.dump((info,seen),open('/Users/overlord/Projects/AXIOM/results/FAR1_review/a/texts.pkl','wb')) if len(sys.argv)<2 else None
words={i:len(x['add'].split()) for i,x in info.items()}
d=collections.defaultdict(list)
for i,w in words.items(): d[seen[i][2]].append(w)
print('words of the added text by arm',{a:(min(v),max(v)) for a,v in d.items()})
