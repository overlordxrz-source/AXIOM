"""Lean core: lemmas cited in the proofs of theorems of 2 or more fields. Arguments: proofs.tsv (from proofs.lean), shapes.tsv is not needed. Rules: MATERIAL.md section 1. Fields and exclusions as in shapes_count.py."""
import sys,re,collections,random,itertools
src=open('shapes_count.py').read(); ns={'re':re}; exec(src[src.index('FLD=['):src.index('def fld')],ns); FLD,OUT,AUTO=ns['FLD'],ns['OUT'],ns['AUTO']
def fld(m):
    if OUT.search(m): return None
    for p,f in FLD:
        if re.match(p,m): return f
AUX=re.compile(r'(_simp_\d|_proof_|_private|\._|\.match_|_aux|congr_simp|congr_eq|\.eq_\d+$|\.eq_def$|_unfolding|\.induct|fun_cases|\.injEq$|\.inj$|noConfusion|sizeOf|\.hcongr|\.elim$|\.rec$)')
D={}
for l in open(sys.argv[1]):
    m,n,k,u=l.rstrip('\n').split('\t'); D[n]=(m,int(k),u.split(' ') if u else [])
def real(n,seen=None):
    o=set(); st=list(D[n][2]); seen={n}
    while st:
        u=st.pop()
        if u in seen: continue
        seen.add(u)
        if u not in D: continue
        if AUX.search(u): st+=D[u][2]
        else: o.add(u)
    return o
U=collections.defaultdict(lambda:collections.defaultdict(list)); users=0; empty=0
for n,(m,k,u) in D.items():
    f=fld(m)
    if f is None or f=='truth values' or AUTO.search(n) or AUX.search(n): continue
    users+=1; r=real(n); empty+=not r
    for x in r: U[x][f].append(n)
def ok(x):
    m,k,_=D[x]; f=fld(m); return f!='truth values' and not OUT.search(m) and not re.match(r'Init\.(Prelude|Core|SimpLemmas|PropLemmas|Classical|ByCases|Ext|Tactics|Meta|WF|Notation|NotationExtra|MetaTypes|Conv|GetElem)',m) and not AUTO.search(x)
print('theorems used as users',users,'without any cited theorem',empty,'| lemmas cited at all',len(U),'| of these kept as links (not logic, not machine-made, not reserved)',sum(ok(x) for x in U))
two={x:v for x,v in U.items() if ok(x) and len(v)>1}
own=lambda x:fld(D[x][0])
for mn in (0,4,7):
    t=[x for x in two if D[x][1]>=mn]; third=[x for x in t if own(x) not in two[x]]
    print(f'lemmas with at least {mn} symbols cited in 2 or more fields: {len(t)}, in 3 or more {sum(len(two[x])>2 for x in t)}; lemma itself from outside both fields {len(third)}')
t=[x for x in two if D[x][1]>=4]
print('home of the lemma',collections.Counter(own(x) or 'elsewhere' for x in t).most_common())
print('field sets',collections.Counter(' + '.join(sorted(two[x])) for x in t).most_common(8))
hub=sorted(t,key=lambda x:-sum(map(len,two[x].values()))); print('most used',[(x,sum(map(len,two[x].values()))) for x in hub[:12]])
print('raw cross-field pairs',sum(len(a)*len(b) for x in t for a,b in itertools.combinations(two[x].values(),2)))
# control: known use
print('control: Nat.add_comm is cited in fields',sorted(U['Nat.add_comm']))
R=random.Random(20261225)
with open('lemma_eye.txt','w') as o:
    for j,x in enumerate(R.sample(sorted(t),30),1):
        a,b=R.sample(sorted(two[x]),2); o.write(f'{j:2} {x} [{own(x)}, {D[x][1]} symbols]\n     {a}: {R.choice(sorted(two[x][a]))}\n     {b}: {R.choice(sorted(two[x][b]))}\n')
toks=lambda n:set(w.lower() for w in re.split(r'[_.]|(?<=[a-z])(?=[A-Z])',n.split('.')[-1]) if w)-{'eq','iff','of','self','left','right','and','not','ne','if'}
J=lambda a,b:len(toks(a)&toks(b))/max(1,len(toks(a)|toks(b)))
byf=collections.defaultdict(list)
for n,(m,k,u) in D.items():
    f=fld(m)
    if f and f!='truth values' and not AUTO.search(n) and not AUX.search(n): byf[f].append(n)
A=[];Q=[]
for x in t:
    for _ in range(5):
        a,b=R.sample(sorted(two[x]),2); A.append(J(R.choice(two[x][a]),R.choice(two[x][b]))); Q.append(J(R.choice(byf[a]),R.choice(byf[b])))
Q2=Q[::max(1,len(Q)//1500)]; print('tell-tale by shared name words %.2f'%(sum((p>q)+.5*(p==q) for p in A for q in Q2)/len(A)/len(Q2)))
