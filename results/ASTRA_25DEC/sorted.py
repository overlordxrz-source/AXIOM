"""Point 6.  Own evaluator of loops and joining rules (program's arithmetic: "none", cap at 10^8, modulus).   python3 sorted.py"""
import re,itertools as I
CAP=10**8
def ap(o,a,b,mod):
    N=a is None or b is None
    if o=='add': z=None if N else a+b
    elif o=='mul': z=None if N else a*b
    elif o=='max': z=b if a is None else a if b is None else max(a,b)
    elif o=='min': z=b if a is None else a if b is None else min(a,b)
    elif o=='els': z=b if a is None else a
    elif o=='eq': return int(a==b)
    if z is None: return None
    return z%mod if mod and o in('add','mul') else z if mod else max(-CAP,min(CAP,z))
def parse(s):
    s=s.replace(' ',''); p=0
    def go():
        nonlocal p; m=re.match(r'[\w-]+',s[p:]); w=m[0]; p+=len(w)
        if p<len(s) and s[p]=='(':
            p+=1; a=go(); p+=1; b=go(); p+=1; return (w,a,b)
        return w
    t=go(); assert p==len(s),s; return t
def ev(t,L,mod):
    if isinstance(t,tuple): return ap(t[0],ev(t[1],L,mod),ev(t[2],L,mod),mod)
    if t in L: return L[t]
    return None if t=='none' else int(t)%mod if mod else int(t)
loops={}
for l in open('../../experiments/lift/loops22.txt'):
    if l[0]=='#' or not l.strip(): continue
    n,m,it,vs=[x.strip() for x in l.split('|')]; V=[]
    for v in vs.split(';'): a,u=v.split(':',1); k,i=a.split('='); V.append((k.strip(),None if i.strip()=='none' else int(i),parse(u.strip())))
    loops[n]=(int(m),[tuple(int(z) for z in x.split(',')) for x in it.split(';')],V)
rules={}
for l in open('../ARRANGE/arm0.txt'):
    if '| FOUND |' not in l: continue
    n=l.split('|')[0].strip(); cs=[(a,None if i=='none' else int(i),parse(e)) for a,i,e in re.findall(r'\[(c\d)=([\w-]+); ([^\]]*)\]',l)]
    rules[n]=(cs,{k:parse(e) for k,e in re.findall(r'(\w+)=(\S+)',re.search(r'\| rule (.*?) \|',l)[1])})
def read(n,xs):
    mod,_,V=loops[n]; st={k:i for k,i,_ in V}; cs=rules[n][0]; co={k:i for k,i,_ in cs}
    for x in xs:
        L=dict(st); L['x']=x[0]; L['y']=x[-1]; nc={k:ev(e,{**L,'v':co[k]},mod) for k,_,e in cs}; st={k:ev(u,L,mod) for k,_,u in V}; co=nc
    return {**st,**co}
def join(n,a,b,R=None):
    L={k+'_L':v for k,v in a.items()}; L.update({k+'_R':v for k,v in b.items()}); return {k:ev(e,L,loops[n][0]) for k,e in (R or rules[n][1]).items()}
def test(n,items,D,R=None):
    bad=tot=0; ex=None; mem={}
    for d in range(1,D+1):
        for w in I.product(items,repeat=d): mem[w]=read(n,w)
    for d in range(2,D+1):
        for w in I.product(items,repeat=d):
            for c in range(1,d):
                tot+=1
                if join(n,mem[w[:c]],mem[w[c:]],R)!=mem[w]: bad+=1; ex=ex or (w[:c],w[c:])
    return bad,tot,ex
one=lambda *z:[(x,) for x in z]
print('== is-sorted: errors of the found rule and of the replacement, every cut of every list')
new=dict(rules['is-sorted'][1]); new['o']=parse('mul(mul(o_L,o_R),eq(min(l_L,c1_R),l_L))')
for al,D in ((one(1,2,3),7),(one(0,1,2,3),6),(one(-1,0,1,2),6),(one(-3,-2,-1),7),(one(-2,-1,1,2),6),(one(-5,1,40000),6),(one(0),7),(one(0,-1),6),(one(5,99999999,10**8),5),(one(5,10**8,2*10**8,3*10**8),4)):
    a,b=test('is-sorted',al,D),test('is-sorted',al,D,new); print([x[0] for x in al],'up to',D,'items, cuts',a[1],'| found rule wrong',a[0],a[2] or '','| replacement wrong',b[0],b[2] or '')
# exact form of the failure, on all pairs of pieces up to 4 items over -2..2
P=[w for d in range(1,5) for w in I.product(one(-2,-1,0,1,2),repeat=d)]; so={w:read('is-sorted',w) for w in P}; k=mis=0
for a in P:
    for b in P:
        u,v=so[a],so[b]; truth=int(u['o'] and v['o'] and u['l']<=v['c1']); got=int(u['l']*u['o']*v['o']==min(u['l'],v['c1'])); pred=(not(u['o'] and v['o'])) and min(u['l'],v['c1'])==0; k+=1; mis+=(got!=truth)!=pred
print('wrong exactly when a piece is unsorted and min(last left, smallest right) = 0: exceptions',mis,'of',k,'pairs of pieces')
print('== all 18 rules: errors on the listed items, and on other whole numbers')
for n in rules:
    mod,it,_=loops[n]; wide=one(0,1,2,9,5000,10006) if mod else [(a,b) for a in(-1,0,2) for b in(-1,0,2)] if len(it[0])>1 else one(-2,-1,0,1,2,3); a=test(n,it,6 if len(it)<4 else 4); b=test(n,wide,4 if len(wide)<7 else 3); print('%-11s listed %s: wrong %d of %d | wider items: wrong %d of %d %s'%(n,[x if len(x)>1 else x[0] for x in it],a[0],a[1],b[0],b[1],b[2] or ''))
