import sys; sys.path.insert(0,sys.argv[1]); from own import *; from ownB import setup,Named
sys.path.insert(0,'experiments/x14'); from test14 import lift,learn,unit; from x14 import graph,nodes,groups
RU=np.load(sys.argv[1]+'/rules.npz')
def inv(t): q=np.argsort(t[0]); return tuple(q),[t[1][i] for i in q]
O={}
for s in range(6):
    g,N,Tw=setup(s); V=lambda x:np.c_[E.kmany(torch.tensor(RU[f'new{s}']),x),E.kmany(torch.tensor(RU[f'far{s}']),x)]
    # own count of the couples actually drawn for training
    nm={v:k for k,v in nodes(s).items()}; gi={k:a for a in range(4) for k in g[a]}; assert groups(s)==g
    for arm in('chain1','chain2','mid1','cut'):
        f=graph(s,arm); r=np.random.default_rng(s); c={}
        for _ in range(20000): a,t,b,u=f(r); e=tuple(sorted((gi[nm[a]],gi[nm[b]]))); c[e]=c.get(e,0)+1; assert (t is not None)==(e==(1,2) and gi[nm[a]]>1) and (u is not None)==(e==(1,2) and gi[nm[b]]>1)
        if s==0: print(arm,c)
    nets={m:load(f'results/X14/net/{s}_{m}.pt',Named) for m in('chain1','chain2','mid1','mid2')}
    for p in range(4):
        for q in range(4):
            r=np.random.default_rng([560,s,p,q]); ka,kb=g[0][p],g[3][q]; I,J=Sur(N[ka],r),Sur(N[kb],r); xa,z=pop(r,128),pop(r,400); va=V(xa); Y=np.where(va[:64]<va[64:],1.,-1.); ans=[(lambda v:v[:200]<v[200:])(V(tw(z,*inv(t)))) for t in Tw]
            for m,n in nets.items():
                a,b=unit(phi(n,I(xa),I.U,NAMES.index(ka)),phi(n,J(z),J.U,NAMES.index(kb))); fa,fb=lift(a),lift(b); h=learn(fa[:64]-fa[64:],Y,fb[:200]-fb[200:])>0; k=int(m[-1])-1
                for rn,sl in(('new',slice(0,10)),('far',slice(10,20))): O.setdefault((m[:-1],rn),[[] for _ in range(6)])[s].append([100*(h==ans[k])[:,sl].mean(),100*(h==ans[1-k])[:,sl].mean()])
for k,v in O.items(): v=np.mean(v,1); print(k,'own',v[:,0].mean().round(1),'other',v[:,1].mean().round(1),'own-other',ci(v[:,0]-v[:,1]))
