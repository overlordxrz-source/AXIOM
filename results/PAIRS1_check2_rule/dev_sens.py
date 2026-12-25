"""Development family only.  (a) which labels do the classes get that are only a helper-free loop?  (b) what do the changes since the draft told to the owner do there?  python3 -B dev_sens.py"""
import re,sys,itertools as it,subprocess,os; sys.dont_write_bytecode=True
import numpy as np, pairs_read_copy as P
from collections import Counter
NO=-10**15; D='../../scratch/pairs_v3/'
def w(o,a,b):
    if o in('add','mul'): return NO if a==NO or b==NO else a+b if o=='add' else a*b
    if o=='eq': return int(a==b)
    if o=='els': return b if a==NO else a
    if a==NO: return b
    if b==NO: return a
    return max(a,b) if o=='max' else min(a,b)
def parse(s):
    m=re.match(r'(\w+)\((.*)\)$',s)
    if not m: return s
    d=0
    for k,ch in enumerate(m[2]):
        d+=(ch=='(')-(ch==')')
        if ch==',' and d==0: return (m[1],parse(m[2][:k]),parse(m[2][k+1:]))
def ev(t,L): return w(t[0],ev(t[1],L),ev(t[2],L)) if isinstance(t,tuple) else L[t]
def num(s): return NO if s=='none' else int(s)
def answers(s,top=8):
    h=None
    if ' | ' in s: a,s=s.split(' | '); m=re.match(r'h=(\w+); h<-(.*)$',a); h=(num(m[1]),parse(m[2]))
    m=re.match(r'v=(\w+); v<-(.*)$',s); i,e=num(m[1]),parse(m[2]); st=[(i,h[0] if h else 0)]; out=[i]
    for d in range(1,top+1):
        n=[]
        for v,q in st:
            for x in (0,1):
                L={'v':v,'x':x,'0':0,'1':1,'none':NO,'h':q}; n.append((ev(e,L),ev(h[1],L) if h else 0))
        st=n; out+=[z[0] for z in n]
    return out
def part(b): m={}; return tuple(m.setdefault(x,len(m)) for x in b)
ops=['add','mul','max','eq']; lv=['v','x','0','1','none']; one=['%s(%s,%s)'%(o,a,b) for o in ops for a in lv for b in lv]; ex=lv+one+['%s(%s,%s)'%(o,a,b) for o in ops for a in one for b in lv]+['%s(%s,%s)'%(o,a,b) for o in ops for a in lv for b in one]
raw3=set(); ren=set()
for e in ex:
    for i in ('0','1','none'):
        b=answers('v=%s; v<-%s'%(i,e))
        if max(abs(z) for z in b if z!=NO or 0) if any(z!=NO for z in b) else 0<=10**6: raw3.add(tuple(b[7:])); ren.add(part(b[7:]))
C,G,E,L=P.read(D+'dev_gen.txt',[D+'dev_count.txt']); r3=Counter(); rn=Counter(); keep=[]
for i,x in L.items():
    b=answers(x[2]); a=part(b[7:]) in ren; rn[x[0]]+=a; r3[x[0]]+=tuple(b[7:]) in raw3
    if not a: keep.append(i)
print('dev classes that are a helper-free loop up to renaming, by label',dict(rn),'| the listed member has exactly its answers on 3 to 8 items',dict(r3))
def tell(name,lab,sol,G,E,C):
    r=P.judge(name,len(C),lab,sol,G,E,out=lambda *a:None); print('%-70s loops %5d rescued %4d | A %s C %.4f D %.1f%% N1 %s N2 %s'%(name,len(lab),len(sol),r['A'][0],r['C'],100*r['D'][0]/r['D'][1],r['N1'][0],r['N2'][0]))
tell('as counted',[x[0] for x in L.values()],[set(x[1]) for x in L.values() if x[0]==2],G,E,C)
tell('without the renamed helper-free loops',[L[i][0] for i in keep],[set(L[i][1]) for i in keep if L[i][0]==2],G,E,C)
# growing companions that are neither a sum of something of the items nor a length
def big(s): b=answers(s,14)[-2**14:]; return max(abs(z) for z in b if z!=NO)
gr=[i for i,s in C.items() if big(s)>8]; plain=[i for i in gr if re.search(r'v<-add\((v,(x|1)|.*\(x,[^v]*\),v|add\(v,x\),1)\)$',C[i])]; odd=[i for i in gr if i not in plain]; print('growing companions',len(gr),'of',len(C),'| sum of something of the items or length',[C[i] for i in plain],'| others',[C[i] for i in odd])
lab=[];sol=[]
for x in L.values():
    if x[0]==2:
        s={p for p in x[1] if not set(p)&set(odd)}; lab.append(2 if s else 3); sol+= [s] if s else []
    elif x[0]==1: lab.append(1 if set(x[1])-set(odd) else 3)   # may be a pair of others: lower bound for "rescued"
    else: lab.append(x[0])
tell('pairs with the other growing companions struck out (rescued: at least)',lab,sol,G,E,C)
