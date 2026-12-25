"""Lean core: which abstract shapes, and which declared laws, occur in two or more fields? Input: output of shapes.lean (first argument)."""
import sys,re,collections,random,itertools
FLD=[(r'Init\.Data\.(Nat|Int|Rat|Dyadic|Fin|AC)\b','numbers'),(r'(Init\.Data\.(BitVec|UInt|SInt)|Std\.Tactic\.BVDecide)\b','machine words'),(r'Init\.Data\.(List|Array|Vector|ByteArray|FloatArray|Range|Iterators|Slice)\b|Std\.Data\.Iterators','sequences'),
(r'Std\.Data\.(?!String|Iterators)','maps and sets'),(r'Init\.Data\.(Option|Sum|Prod|Subtype)\b','optional values'),(r'Init\.Data\.(Order|Ord)\b|Std\.Classes\.Ord|Init\.Data\.Ord','order'),(r'Init\.Control|Std\.Do|Std\.WP|Init\.While','program logic'),(r'Init\.(PropLemmas|Core|SimpLemmas|Classical|ByCases|Data\.Bool)|Init\.Data\.Bool','truth values')]
OUT=re.compile(r'\.String\b|\.Char\b|\.Time\b|Grind|Omega|\.Sym\b|Format|Repr|Hash')
AUTO=re.compile(r'(match_\d|\.eq_\d+$|\.eq_def$|congr_simp|congr_eq|injEq|\.inj$|sizeOf|noConfusion|\.rec|below|brecOn|_unary|_proof|_spec|_sunfold|\.induct|fun_cases|\.elim|ctorIdx|\.hcongr|_private|_aux)')
def fld(m):
    if OUT.search(m): return None
    for p,f in FLD:
        if re.match(p,m): return f
T=[];I=collections.defaultdict(lambda:collections.defaultdict(set)); drop=0
for l in open(sys.argv[1]):
    k,m,n,sz,hol,s,tg=l.rstrip('\n').split('\t'); f=fld(m)
    if f is None or AUTO.search(n): drop+=1; continue
    if tg!='-': I[tg][f].add(n)
    if k=='T' and tg=='-': T.append((f,m,n,int(sz),int(hol),s.replace('{}','')))
print('theorems kept',len(T),'dropped (reserved, other or machine-made)',drop,dict(collections.Counter(t[0] for t in T).most_common()))
g=collections.defaultdict(list)
for t in T: g[t[5]].append(t)
MIN=4   # associativity, the simplest natural law, has 4 symbols besides '=' (first tries used 7 and 5; all are printed)
sh={t[2]:t[5] for t in T}; print('control, must be the same shape: Nat.add_assoc and List.append_assoc',sh.get('Nat.add_assoc')==sh.get('List.append_assoc')!=None,'| must differ: Nat.add_assoc and Nat.add_comm',sh.get('Nat.add_assoc')!=sh.get('Nat.add_comm'))
def two(gr): return {k:v for k,v in gr.items() if len({t[0] for t in v})>1}
for mn in (0,4,5,7,9,12):
    h=two({k:v for k,v in g.items() if v[0][3]>=mn}); al=sum(1 for v in g.values() if v[0][3]>=mn)
    print(f'shapes with at least {mn} symbols: {al}, in 2 or more fields {len(h)}, in 3 or more {sum(len({t[0] for t in v})>2 for v in h.values())}')
h=two({k:v for k,v in g.items() if v[0][3]>=MIN})
last=lambda n:n.split('.')[-1]
toks=lambda n:set(x.lower() for x in re.split(r'[_.]|(?<=[a-z])(?=[A-Z])',last(n)) if x)-{'eq','iff','of','self','left','right','of','and','not','ne','if'}
samelast=0; share=0
for v in h.values():
    ps=[(a,b) for a,b in itertools.combinations(v,2) if a[0]!=b[0]]
    samelast+=any(last(a[2])==last(b[2]) for a,b in ps); share+=all(toks(a[2])&toks(b[2]) for a,b in ps)
print(f'of the {len(h)} shapes with at least {MIN} symbols: some cross-field pair carries the very same last name {samelast}, every cross-field pair shares a name word {share}')
fp=collections.Counter(' + '.join(sorted({t[0] for t in v})) for v in h.values()); print('field sets',fp.most_common(8))
R=random.Random(20261225); byf=collections.defaultdict(list)
for t in T:
    if t[3]>=MIN: byf[t[0]].append(t)
A=[];Q=[];free=[]
J=lambda a,b:len(toks(a[2])&toks(b[2]))/max(1,len(toks(a[2])|toks(b[2])))
def draw(v):
    by=collections.defaultdict(list); [by[t[0]].append(t) for t in v]; a,b=R.sample(sorted(by),2); return R.choice(by[a]),R.choice(by[b])
for v in h.values():
    for _ in range(10): a,b=draw(v); A.append(J(a,b)); Q.append(J(R.choice(byf[a[0]]),R.choice(byf[b[0]])))
print('tell-tale by shared name words %.2f; true pairs with no shared name word %.0f%%, random pairs %.0f%%'%(sum((x>y)+.5*(x==y) for x in A for y in Q[::7])/len(A)/len(Q[::7]),100*sum(x==0 for x in A)/len(A),100*sum(x==0 for x in Q)/len(Q)))
one=[t for t in T if t[3]>=MIN]; n=0; sm=R.sample(sorted(h),min(200,len(h)))
for k in sm:
    a,b=draw(h[k]); s=J(a,b); n+=any(t[0]!=a[0] and t[5]!=k and J(a,t)>=s for t in one)
print('contrast: drawn pairs with a false partner (other shape, other field) sharing at least as many name words: %d of %d'%(n,len(sm)))
LAW=re.compile(r'(Associative|Commutative|Identity|Idempotent|Lawful|Refl|Trans$|Antisymm|Asymm|Irrefl|Total|Trichotomous|IsPreorder|IsPartialOrder|IsLinear|Eq(Or|$)|NoNatZeroDivisors)'); lw=[c for c,v in I.items() if len(v)>1 and LAW.search(c) and c!='BEq']
print('\nof the classes below, laws (not mere operations):',len(lw),'; with 3 or more fields',sum(len(I[c])>2 for c in lw),':',' '.join(sorted(lw)))
print('declared laws and structures (classes) with instances in 2 or more fields:',sum(len(v)>1 for v in I.values()),'of',len(I))
for c,v in sorted(I.items(),key=lambda x:-len(x[1])):
    if len(v)>1: print('  %-38s %s'%(c,' '.join(f'{f}:{len(n)}' for f,n in v.items())))
print('\nall shapes in 2 or more fields:')
for k,v in sorted(h.items(),key=lambda x:-len({t[0] for t in x[1]})):
    ex={}; [ex.setdefault(t[0],t[2]) for t in v]; print('  ',k[:90],' | ',' ; '.join(f'{f}: {n}' for f,n in ex.items()))
with open('shapes_eye.txt','w') as o:
    for k in R.sample(sorted(h),min(10,len(h))):
        a,b=draw(h[k]); o.write(f'\n#### {k[:200]}\n   {a[0]}: {a[2]}   ({a[1]})\n   {b[0]}: {b[2]}   ({b[1]})\n')
