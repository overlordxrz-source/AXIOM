# second count of formula forms shared by fields, own method (sympy, all renamings tried); fields taken from count_a/formulas_count.py
import re,ast,itertools,collections,sympy as sp
P='research/external/srsd_feynman/feynman.py.txt'; src=open(P).read(); tree=ast.parse(src)
code=open('results/HRLR_MATERIAL/count_a/formulas_count.py').read(); i=code.index('CH={'); ns={'collections':collections}; exec(code[i:code.index('\ninfo={}')],ns); CH=ns['CH']   # only the table of fields
def canon(e):
    v=sorted(e.free_symbols,key=str); ab=sp.symbols('a0:%d'%len(v),positive=True)
    e=e.subs({s:sp.Symbol(s.name,positive=True) for s in v}); v=[sp.Symbol(s.name,positive=True) for s in v]
    def ones(x):   # numbers that multiply become 1, exponents and signs of whole terms are dropped the same way everywhere
        if x.is_Mul: return sp.Mul(*[ones(a) for a in x.args if not a.is_number])
        if x.is_Pow: return sp.Pow(ones(x.base),x.exp) if x.exp.is_number else sp.Pow(sp.Symbol('E') if x.base.is_number else ones(x.base),ones(x.exp))
        if x.is_number: return sp.Integer(1)
        if x.is_Atom: return x
        return x.func(*[ones(a) for a in x.args])
    e=ones(sp.powsimp(sp.expand_power_base(e,force=True)))
    d=e.as_powers_dict(); prod=all(b.is_Symbol for b in d)
    if prod: return 'P',tuple(sorted(str(p) for p in d.values()))
    if len(v)>6: return 'N',('big',str(e))
    return 'N',min(sp.srepr(e.subs(dict(zip(v,p)),simultaneous=True)) for p in itertools.permutations(ab))
F=[];bad=0
for c in tree.body:
    if not isinstance(c,ast.ClassDef): continue
    nm=next(n.value.value for n in c.body if isinstance(n,ast.Assign) and n.targets[0].id=='_eq_name'); doc=ast.get_docstring(c)
    raw=re.search(r'Raw: (.*)',doc).group(1); names=set(re.findall(r'x\[\d+\]: (\w+)',doc)); m=re.match(r'feynman-(i{1,3})\.(\d+)',nm)
    fld=(CH[m[1]].get(int(m[2]),'?') if m[1]!='iii' else 'quantum') if m else 'bonus'
    try: F.append((nm,fld)+canon(sp.sympify(raw,locals={n:sp.Symbol(n) for n in names})))
    except Exception as x: bad+=1; print('failed',nm,raw,repr(x)[:80])
print('formulas',len(F),'failed',bad)
for k,lab in(('P','plain products'),('N','others')):
    g=collections.defaultdict(list)
    for nm,f,kk,c in F:
        if kk==k: g[c].append((nm,f))
    two=[v for v in g.values() if len({f for _,f in v}-{'bonus','?'})>1]
    print(lab,sum(map(len,g.values())),'forms',len(g),'linking two or more fields',len(two)); 
    if k=='N': [print('   ',v) for v in two]
