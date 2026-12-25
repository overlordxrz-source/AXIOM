# NOT a labelling, no rule. How firm are the lines that carry the outcome, on fresh lists (3 to 60 items, short and long compared with each other)?
# numpy evaluator of my own; compared with own_check.py on a sample before use.
import sys,random,numpy as np,own_check as o
NO=-(1<<62); H=1<<31; r=np.random.default_rng(7)
def word(k,a,b):
    if k=='eq': return (a==b).astype(np.int64)
    na,nb=a==NO,b==NO
    if k in('add','mul'): return np.where(na|nb,NO,a+b if k=='add' else a*b)
    if k=='els': return np.where(na,b,a)
    return np.where(na,b,np.where(nb,a,np.maximum(a,b) if k=='max' else np.minimum(a,b)))
import re
def tree(s):
    m=re.match(r'(add|max|min|els|mul|eq)\((.*)\)$',s)
    if not m: return s
    d=0
    for i,c in enumerate(m[2]):
        d+=(c=='(')-(c==')')
        if c==',' and d==0: return (m[1],tree(m[2][:i]),tree(m[2][i+1:]))
def ev(t,L): return word(t[0],ev(t[1],L),ev(t[2],L)) if isinstance(t,tuple) else L[t]
R=random.Random(20251225); U=[]; seen=set()
for w in o.lists(R,14000)+[[a]*n+[b]*m for a in(-1,0,1,2) for b in(-1,0,1,2) for n in range(0,40,3) for m in(1,2,3,10,21)]+[[c]+[a]*n+[b]*m for c in(-1,0,2) for a in(-1,0,1,2) for b in(-1,0,1,2) for n in(5,20,33) for m in(0,1,2)]:
    if len(w)>=3 and tuple(w) not in seen: seen.add(tuple(w)); U.append(w)
E=[[0,-1,1,-1],[-1,1,1],[2,1,1],[2,2,2],[0,0,0],[1,2,0,1,-1],[-1,-1,-1],[1,1,1]]
N=len(U); n=max(map(len,U)); A=np.zeros((n,N),np.int64); act=np.zeros((n,N),bool)
for j,w in enumerate(U): A[:len(w),j]=w; act[:len(w),j]=True
A9=np.tile(A,(1,9)); act9=np.tile(act,(1,9))
class P:
    def __init__(s,t):
        p=t.split(' | '); st=lambda q:{'0':0,'1':1,'none':NO}[q]; a,b=p[-1].split('; v<-'); s.v0=st(a[2:]); s.ve=tree(b); s.he=None; s.h0=NO
        if len(p)==2: a,b=p[0].split('; h<-'); s.h0=st(a[2:]); s.he=tree(b)
    def step(s,v,h,x):
        L={'v':v,'h':h,'x':x,'0':np.zeros_like(v),'1':np.ones_like(v),'none':np.full_like(v,NO)}; nv=ev(s.ve,L)
        if s.he is not None: nh=ev(s.he,L); h=np.where(nh==NO,NO,np.clip(nh,-H,H))
        s.big=max(s.big,int(np.abs(np.where(nv==NO,0,nv)).max())); return nv,h
    def table(s):
        s.big=0; v=np.full(9*N,s.v0); h=np.full(9*N,s.h0)
        for e,w in enumerate(E):
            a,b=np.array([s.v0]),np.array([s.h0])
            for x in w: a,b=s.step(a,b,np.array([x]))
            v[(e+1)*N:(e+2)*N]=a[0]; h[(e+1)*N:(e+2)*N]=b[0]
        for k in range(n): a,b=s.step(v,h,A9[k]); v=np.where(act9[k],a,v); h=np.where(act9[k],b,h)
        val=v[:N].copy(); rows=[v[(e+1)*N:(e+2)*N] for e in range(8)]
        for w in E:
            a,b=v[:N],h[:N]
            for x in w: a,b=s.step(a,b,np.full(N,x))
            rows.append(a)
        code=np.zeros(N,np.uint64)
        for q in rows: code=(code^q.astype(np.uint64))*np.uint64(0x9E3779B97F4A7C15); code^=code>>np.uint64(29)
        s.val,s.code,s.rows=val,code,rows; return s
def stands(Z,idx=None):
    """no two pieces with equal values and different values later"""
    k=np.zeros(N,np.uint64)
    for z in Z: k=(k^z.val.astype(np.uint64))*np.uint64(0xD6E8FEB86659FD93); k^=k>>np.uint64(31)
    s=np.argsort(k,kind='stable'); q=k[s]; same=q[1:]==q[:-1]
    if any((same&(z.code[s][1:]!=z.code[s][:-1])).any() for z in Z): return False
    return True
T=o.pooled(); C={a:P(s).table() for a,s in o.companions().items()}
# evaluator against own_check on 40 random loops, 60 pieces
for i in random.Random(5).sample(sorted(i for i in T if T[i][0]!=4),40):
    p=P(T[i][2]).table(); f=o.prog(T[i][2])
    for j in range(0,N,N//60):
        g=lambda x:None if x==NO else int(x); assert g(p.val[j])==f(U[j]) and g(p.rows[1][j])==f(E[1]+U[j]) and g(p.rows[8+5][j])==f(U[j]+E[5]),(i,j)
print('pieces',N,'evaluator agrees with own_check on 40 loops')
if __name__=='__main__':
    g={int(l.split(' ')[1]):int(l.split(' ')[2]) for l in open(o.root+'wide_gen.txt') if l[:2]=='G '}; keep={0,1,2,3,8,13,15,21,22,23,25,26,27,40,42,43,66,72,121}
    # control: do these lists also refute what the recount struck?
    S=[l.split(' ') for z in(0,1) for l in open(o.root+'recount_%d.struck.txt'%z) if l[0]=='S']; hit=0; prog={}
    for s in S:
        i=int(s[1]); p=prog.setdefault(i,P(T[i][2]).table()); hit+=not stands([p]+[C[int(a)] for a in s[3:5] if int(a)>=0])
    print('control: of',len(S),'known strikes my lists refute',hit)
    wrong=0; R2=random.Random(3)                      # negative control: random unlisted pairs of rescued loops must fall
    resc=sorted(i for i in T if T[i][0]==2)
    for i in R2.sample(resc,150):
        a,b=sorted(R2.sample(range(147),2)); wrong+=('%d,%d'%(a,b) not in T[i][1]) and stands([P(T[i][2]).table(),C[a],C[b]])
    print('control: of 150 random unlisted pairs not refuted',wrong)
    zero=[];one=[];lost=[];allp=fell=0;gone=[]
    for i in sorted(T):
        l,x,t=T[i]
        if l not in(0,1,2): continue
        p=P(t).table(); assert p.big<1<<61
        if l==0:
            if not stands([p]): zero.append(i)
        elif l==1:
            if not any(stands([p,C[int(a)]]) for a in x): one.append(i)
        else:
            q=[tuple(map(int,z.split(','))) for z in x]; ok=[z for z in q if stands([p,C[z[0]],C[z[1]]])]; allp+=len(q); fell+=len(q)-len(ok)
            if not ok: gone.append(i)
            ins=[z for z in q if g[z[0]] in keep and g[z[1]] in keep]
            if ins and not any(z in ins for z in ok): lost.append(i)
    print('label 0 refuted',len(zero),zero[:20]); print('label 1 without any companion left',len(one),one[:20]); print('rescued loops: listed pairs',allp,'refuted',fell,'| loops without any pair left',len(gone),gone[:20])
    print('rescued loops that the best 19 companions serve only by pairs that fall here',len(lost),lost[:30],'| so left out would be at most 53 +',len(lost),'+ newcomers',len(zero)+len(one))
