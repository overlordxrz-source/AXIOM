"""Law forms that coincide up to renaming, in the 120 formulas of the SRSD list (made from the Feynman Lectures by others). Normal forms: experiments/x17/formulas.py (reviewed on 23 December).
Field = topic of the chapter (table of contents of the Lectures, written down here before any form was compared)."""
import sys,re,ast,collections,itertools,random
import numpy as np
sys.path.insert(0,'experiments/x17'); import formulas as X
src=open(X.PATH).read(); tree=ast.parse(src)
CH={'i':{6:'probability',8:'mechanics',9:'gravitation',10:'relativity',11:'mechanics',12:'mechanics',13:'mechanics',14:'mechanics',15:'relativity',16:'relativity',18:'mechanics',24:'oscillation',25:'electricity',26:'optics',27:'optics',29:'waves',30:'optics',32:'radiation',34:'radiation',37:'waves',38:'quantum',39:'gases and heat',40:'gases and heat',41:'gases and heat',43:'gases and heat',44:'gases and heat',47:'sound',48:'relativity',50:'oscillation'},
'ii':{2:'gases and heat',3:'gases and heat',4:'electricity',6:'electricity',8:'electricity',10:'electricity',11:'electricity',13:'electricity',15:'electricity',21:'electricity',24:'electricity',27:'electricity',34:'magnetism',35:'magnetism',36:'magnetism',37:'magnetism',38:'elasticity'},'iii':collections.defaultdict(lambda:'quantum')}
info={}
for c in tree.body:
    if isinstance(c,ast.ClassDef):
        nm=next(n.value.value for n in c.body if isinstance(n,ast.Assign) and n.targets[0].id=='_eq_name'); d=ast.get_docstring(c)
        info[nm]=(re.search(r'Raw: (.*)',d).group(1),re.findall(r'x\[\d+\]: (\w+)',d))
C={}; r=np.random.default_rng(0)
for n in tree.body:
    if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','').isupper() and isinstance(n.value,ast.Constant): C[n.targets[0].id]=float(r.uniform(.5,1.5))
F=[]; bad=[]
for c in tree.body:
    if not isinstance(c,ast.ClassDef): continue
    nm=next(n.value.value for n in c.body if isinstance(n,ast.Assign) and n.targets[0].id=='_eq_name')
    e=[n.value for n in ast.walk(c) if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Attribute) and n.targets[0].attr=='sympy_eq']
    m=re.match(r'feynman-(i{1,3})\.(\d+)',nm); fld=CH[m.group(1)].get(int(m.group(2)),'?') if m and m.group(1)!='iii' else ('quantum' if m else 'bonus')
    try: t=X.conv(e[0],C); F.append((nm,fld,t))
    except Exception as x: bad.append((nm,repr(x)[:80]))
print('formulas read',len(F),'failed',len(bad),bad[:5]); print('fields',dict(collections.Counter(f for _,f,_ in F)))
def plain(t): return all(a[0]=='v' for a,_ in t[2])
def merge(forms,label):
    g=collections.defaultdict(list)
    for (nm,fl,t),k in forms: g[k].append((nm,fl))
    two={k:v for k,v in g.items() if len({f for _,f in v}-{'bonus','?'})>1 }
    print(f'\n{label}: {len(g)} forms, linking 2 or more fields {len(two)}, cross-field pairs {sum(a[1]!=b[1] for v in two.values() for a,b in itertools.combinations(v,2))}'); return two
PL=[f for f in F if plain(f[2])]; NP=[f for f in F if not plain(f[2])]
print('plain products',len(PL),'others',len(NP))
a=merge([(f,X.rename(X.strip(f[2]))) for f in PL],'plain products, same powers up to renaming')
b=merge([(f,X.rename(X.strip(f[2]))) for f in NP],'other formulas, exactly the same form up to renaming (constants ignored)')
rr=np.random.default_rng(1)
c=merge([(f,X.rename(X.strip(X.reduce(f[2],rr)))) for f in NP],'other formulas, same form after the standard tests (power laws, rescalings and x+-y taken out)')
fam=merge([(f,repr(X.core(X.strip(f[2])))) for f in NP],'other formulas, same outer form when every product of variables is one hole')
for nm,two in (('EXACT',b),('REDUCED',c),('HOLES',fam),('PRODUCTS',a)):
    print('\n---',nm)
    for k,v in two.items():
        print(' *',X.show(ast.literal_eval(k)) if nm!='x' else k)
        for n,f in v: print('      %-16s %-15s %-60s %s'%(n,f,info[n][0][:60],' '.join(info[n][1])))
lets=lambda n:set(info[n][1]); R=random.Random(20261225); T=[];Q=[]
allp=[(x[0],y[0]) for x,y in itertools.combinations(F,2) if x[1]!=y[1]]
for two in (b,fam):
    T=[len(lets(x[0])&lets(y[0]))/len(lets(x[0])|lets(y[0])) for v in two.values() for x,y in itertools.combinations(v,2) if x[1]!=y[1]]; Q=[len(lets(x)&lets(y))/len(lets(x)|lets(y)) for x,y in allp]
    print('shared letters, tell-tale %.2f (true pairs %d, all cross-field pairs %d)'%(sum((t>q)+.5*(t==q) for t in T for q in Q)/len(T)/len(Q) if T else -1,len(T),len(Q)))
