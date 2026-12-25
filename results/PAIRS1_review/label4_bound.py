# Sensitivity bound, NOT a labelling.  The loops with label 4 that pass 10^12 on none of the growth lists: where is their witness, and how much could they add to N2 if label 4 were read more narrowly?
# Contradictions are searched with the registered lists only (all pieces of 3 to 5 items with all further pieces of 3; the first program's 7,500 long pieces with 4 behind and 4 in front).
import sys,itertools as it,numpy as np,own_check as o
from collections import Counter
from stability import tree,ev,NO,H
T=o.pooled(); rd=lambda c:[[int(x) for x in l.split()[1:]] for l in open('../PAIRS1_recount/lists_wide.txt') if l.startswith(c+' ')]
G,LP,LB,LF=rd('G'),rd('P'),rd('B'),rd('F'); SP=[list(w) for n in(3,4,5) for w in it.product((-1,0,1,2),repeat=n)]; X3=[list(w) for w in it.product((-1,0,1,2),repeat=3)]
class Q:
    def __init__(s,t):
        p=t.split(' | '); st=lambda q:{'0':0,'1':1,'none':NO}[q]; a,b=p[-1].split('; v<-'); s.v0=st(a[2:]); s.ve=tree(b); s.he=None; s.h0=NO; s.big=0
        if len(p)==2: a,b=p[0].split('; h<-'); s.h0=st(a[2:]); s.he=tree(b)
    def step(s,v,h,x):
        L={'v':v,'h':h,'x':x,'0':np.zeros_like(v),'1':np.ones_like(v),'none':np.full_like(v,NO)}; nv=ev(s.ve,L)
        if s.he is not None: nh=ev(s.he,L); h=np.where(nh==NO,NO,np.clip(nh,-H,H))
        s.big=max(s.big,int(np.abs(np.where(nv==NO,0,nv)).max())); return nv,h
def pad(U):
    A=np.zeros((max(map(len,U)),len(U)),np.int64); m=np.zeros(A.shape,bool)
    for j,w in enumerate(U): A[:len(w),j]=w; m[:len(w),j]=True
    return A,m
PS,PL=pad(SP),pad(LP)
def table(q,pd,back,front):
    A,m=pd; n=A.shape[1]; f=len(front)+1; v=np.full(f*n,q.v0); h=np.full(f*n,q.h0)
    for e,w in enumerate(front):
        a,b=np.array([q.v0]),np.array([q.h0])
        for x in w: a,b=q.step(a,b,np.array([x]))
        v[(e+1)*n:(e+2)*n]=a[0]; h[(e+1)*n:(e+2)*n]=b[0]
    A9,m9=np.tile(A,(1,f)),np.tile(m,(1,f)); top=np.zeros(n,np.int64); topf=np.zeros(n,np.int64); ab=lambda z:np.abs(np.where(z==NO,0,z))
    for k in range(len(A)):
        a,b=q.step(v,h,A9[k]); v=np.where(m9[k],a,v); h=np.where(m9[k],b,h); top=np.maximum(top,ab(v[:n])); topf=np.maximum(topf,ab(v).reshape(f,n).max(0))
    rows=[v[(e+1)*n:(e+2)*n] for e in range(len(front))]
    for w in back:
        a,b=v[:n],h[:n]
        for x in w: a,b=q.step(a,b,np.full(n,x)); topf=np.maximum(topf,ab(a))
        rows.append(a)
    code=np.zeros(n,np.uint64)
    for r in rows: code=(code^r.astype(np.uint64))*np.uint64(0x9E3779B97F4A7C15); code^=code>>np.uint64(29)
    return v[:n].copy(),code,int(top.max()),int(topf.max())
IDS={}
def exact(t):                 # long pieces with unlimited whole numbers, for answers that leave 2^55
    p=o.prog(t); top=topf=0; val=[]; code=[]; lim=10**60
    def run(s,w,free):
        nonlocal top,topf
        v,h=s
        for x in w:
            v,h=p.f(v,h,x)
            if v is not None:
                topf=max(topf,abs(v))
                if free: top=max(top,abs(v))
            if h is not None and abs(h)>lim: h=lim if h>0 else -lim
        return v,h
    pre=[run(p.s,w,False) for w in LF]; name=lambda x:IDS.setdefault(x,len(IDS))
    for u in LP:
        s=run(p.s,u,True); val.append(name(s[0])); code.append(name(tuple(run(q,u,False)[0] for q in pre)+tuple(run(s,w,False)[0] for w in LB)))
    return np.array(val,np.int64),np.array(code,np.uint64),top,topf
def both(t):
    q=Q(t); r=table(q,PS,X3,X3); assert q.big<1<<55; l=table(q,PL,LB,LF); return [r,l if q.big<1<<55 else exact(t)]
# control: the two ways agree on what falls and what stands
def same_way(t): q=Q(t); l=table(q,PL,LB,LF); e=exact(t); f=lambda z:np.unique(z[0],return_inverse=True)[1]; m=lambda z:len(set(zip(z[0].tolist(),z[1].tolist()))); return l[2:]==e[2:] and m(l)==m(e) and len(set(zip(l[0].tolist(),e[0].tolist())))==len(set(l[0].tolist()))==len(set(e[0].tolist())) and len(set(zip(l[1].tolist(),e[1].tolist())))==len(set(l[1].tolist()))==len(set(e[1].tolist()))
def stands(Z):
    for part in(0,1):
        k=np.zeros(len(Z[0][part][0]),np.uint64)
        for z in Z: k=(k^z[part][0].astype(np.uint64))*np.uint64(0xD6E8FEB86659FD93); k^=k>>np.uint64(31)
        s=np.argsort(k,kind='stable'); same=k[s][1:]==k[s][:-1]
        if any((same&(z[part][1][s][1:]!=z[part][1][s][:-1])).any() for z in Z): return False
    return True
C={a:both(t) for a,t in o.companions().items()}; g={int(l.split(' ')[1]):int(l.split(' ')[2]) for l in open(o.root+'wide_gen.txt') if l[:2]=='G '}
# control: this tester against the table itself, 60 loops of label 0 to 3: label, all single companions, 300 pairs each and all listed ones
import random; print('control: both ways equal on',sum(same_way(T[i][2]) for i in random.Random(8).sample(sorted(i for i in T if T[i][0]<4),12)),'of 12 loops',flush=True)
R=random.Random(4); bad=n=0; same={**o.table([o.root+'recount_0.same.txt',o.root+'recount_1.same.txt'])}
for l in(0,1,2,3):
    for i in R.sample(sorted(i for i in same if same[i][0]==l),15):
        p=both(same[i][2]); n0=stands([p]); one=[a for a in C if stands([p,C[a]])]; bad+=n0!=(l==0); n+=1
        if l==1: bad+=[str(a) for a in one]!=same[i][1]
        if l>1:
            bad+=bool(one); L=set(same[i][1]) if l==2 else set()
            for a,b in [tuple(map(int,z.split(','))) for z in L]+[tuple(sorted(R.sample(range(147),2))) for _ in range(300)]: n+=1; bad+=stands([p,C[a],C[b]])!=('%d,%d'%(a,b) in L)
print('control against the table: compared',n,'different',bad,flush=True)
def passes(t):
    p=o.prog(t)
    for w in G:
        v,h=p.s
        for x in w:
            v,h=p.f(v,h,x)
            if v is not None and abs(v)>10**12: return True
            if h is not None and abs(h)>10**60: h=10**60 if h>0 else -10**60
    return False
rest=[i for i in sorted(T) if T[i][0]==4 and not passes(T[i][2])]; print('label 4, no witness on a growth list',len(rest),flush=True)
X8=pad([list(w) for w in it.product((-1,0,1,2),repeat=8)]); kind=Counter(); where={}
keep={0,1,2,3,8,13,15,21,22,25,26,27,38,39,40,42,43,66,72}; inside=[(a,b) for a in range(147) for b in range(a+1,147) if g[a] in keep and g[b] in keep]; fate=Counter(); cand=[]
for i in rest:
    t=T[i][2]; q8=table(Q(t),X8,[],[]); p=both(t); w='long piece or list of up to 8 alone' if max(q8[2],p[1][2])>10**12 else 'only together with a further piece' if p[1][3]>10**12 else 'no witness'; kind[w]+=1
    f='nothing needed' if stands([p]) else 'one companion' if any(stands([p,C[a]]) for a in C) else 'a pair inside the 19' if any(stands([p,C[a],C[b]]) for a,b in inside) else 'none inside the 19'
    if f=='none inside the 19': f='a pair, but none inside the 19' if any(stands([p,C[a],C[b]]) for a in range(147) for b in range(a+1,147)) else 'no listed pair'
    fate[w,f]+=1
    if f.startswith('a pair, but'): cand.append((i,t,w))
    print('  loop',i,t,'|',w,'|',f,flush=True)
print('where the witness is',dict(kind)); [print('  ',k,n) for k,n in sorted(fate.items())]; print('could be added to the 52 left over by the best 19:',len(cand),cand[:10])
