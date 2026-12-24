# editor of stored rules against a learner of favourite parts, over the share s of rules that are one edit from an old one; bill = guesses of the rule (rank)
import sys, numpy as np
n=int(sys.argv[1]); V,M,N=30,3,12
def rank(q,t): return 1+(q>q[t]).sum()+.5*((q==q[t]).sum()-1)
for s in (0,.1,.25,.5,.75,1):
    A=[]; cal=[]
    for i in range(n):
        g=np.random.default_rng([31,int(s*100),i]); fav=np.stack([g.permutation(1/np.arange(1,V+1)**1.5) for _ in range(M)]); fav/=fav.sum(1,keepdims=True)
        old=[]; o=np.zeros(4); lw=np.zeros(2)
        for t in range(N):
            if old and g.random()<s: r=list(old[g.integers(len(old))]); r[g.integers(M)]=int(g.integers(V))
            else: r=[int(g.choice(V,p=fav[m])) for m in range(M)]
            c=np.full((M,V),1/V*3)
            for x in old:
                for m in range(M): c[m,x[m]]+=1
            c/=c.sum(1,keepdims=True); b=np.einsum('i,j,k->ijk',*c)
            e=np.full((V,)*M,1/V**M)*(.1 if old else 1)
            for x in old:
                w=.9/len(old)/M/V; e[:,x[1],x[2]]+=w; e[x[0],:,x[2]]+=w; e[x[0],x[1],:]+=w
            W=np.exp(lw-lw.max()); W/=W.sum(); mix=W[0]*b+W[1]*e; r=tuple(r)
            o+=[(V**M+1)/2,rank(b,r),rank(e,r),rank(mix,r)]; lw+=np.log([b[r],e[r]]); old.append(r)
        A.append(o)
    A=np.array(A); m=A.mean(0); ci=1.96*(A[:,1]-A[:,2]).std()/n**.5
    print(f'share of one-edit rules {s}: fresh {m[0]:.0f} builder {m[1]:.0f} editor {m[2]:.0f} (builder-editor {m[1]-m[2]:.0f} +-{ci:.0f}) mixture {m[3]:.0f}',flush=True)
