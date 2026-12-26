"""A second look AFTER the result of LAYER1, exploratory, decides nothing.  share.py STATES
The old map only turned down what differs between partners. In made-up states it stayed far below a map told the right directions, however many laws it was shown (after/taught.txt, B).
Here directions are weighed by their LAW SHARE: how much of their spread lies between laws. No teaching (s=0) gives exactly the untaught map. C1: made-up states. C2: the real ones"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import taught as T, layer2 as M, numpy as np
CUR=[(l,p) for l in(.03,.1,.4,.8) for p in(.5,1,2,3)]; SH=(.2,.4,.7,1.); Q=(.5,1,2)
def maps(t,w=None):
    """t: spread of all, w: spread inside a law (half the partner difference). yields the maps of all settings; the untaught ones come first"""
    e,V=np.linalg.eigh(t); m=e.mean(); e=np.maximum(e,1e-6*m); c=[(np.maximum((1-l)*e+l*m,1e-9)/m)**(-p/2) for l,p in CUR]
    for x in c: yield V*x
    if w is None: return
    H=V/np.sqrt(e); R=np.eye(len(t))-H.T@w@H; r,U=np.linalg.eigh((R+R.T)/2); r=np.clip(r,1e-3,1); a=r.mean()      # law share of every direction of the evened-out states
    for s in SH:
        for q in Q:
            g=(U*((1-s)*a+s*r)**q)@U.T
            for x in c: yield H@g*(np.sqrt(e)*x)
def inside(Z,law,field): return M.spread(Z,law,field)      # scale checked in main()
def made():
    print('C1. made-up states: part of the told gain that is reached, old form (after/taught.txt) and law share'); lam=T.lam
    for r0,extra in((.1,.2),(.1,.3),(.15,.2)):
        for laws in(137,300,1000):
            res=[]
            for seed in range(4):
                g=np.random.default_rng([47,seed,laws]); r=np.full(256,r0); r[g.permutation(96)[:24]]+=extra; Z,l=T.made(g,laws,r); V1,l1=T.made(g,260,r); V2,l2=T.made(g,520,r); t=Z.T@Z/len(Z); m=Z.reshape(laws,6,256).mean(1); W=Z-np.repeat(m,6,0); W=W.T@W/(5*laws); s=[]
                old=[V*x for q in T.MIX for V,cs in [M.curves((1-q)*t+q*W*np.trace(t)/np.trace(W))] for x in cs]; new=list(maps(t,W)); told=[np.diag(np.sqrt(r/(1-r))/lam**(p/2)) for p in(.5,1)]
                for c in(new[:16],old,new,told): s.append(T.find(V2@max(c,key=lambda y:T.find(V1@y,l1)),l2))
                res.append(s)
            u,o,n,b=np.mean(res,0); print('  law share %.2f, 24 directions %.2f more | %4d laws: untaught %.3f, old form %+.3f, law share %+.3f, told %+.3f | part reached: old %.2f, law share %.2f'%(r0,extra,laws,u,o-u,n-u,b-u,(o-u)/(b-u),(n-u)/(b-u)),flush=True)
def real(X):
    law,field,G,L=T.law,T.field,T.G,T.L; names=['untaught','taught: all laws, the tested one too','taught: other laws only','control: by lot']; R={k:[] for k in names}; parts=np.array([T.ten[law==l][0] for l in range(L)])
    for seed in range(8):
        h=T.halves(seed); a,b=np.where(~h)[0],np.where(h)[0]; m,sd=X[a].mean(0),X[a].std(0)+1e-6; A,B=(X[a]-m)/sd,(X[b]-m)/sd; w,V=np.linalg.eigh(A@A.T); k=np.argsort(-w)[:256]; P=A.T@V[:,k]/np.sqrt(w[k]); A,B=A@P,B@P; g=np.random.default_rng([43,seed]); lot=law.copy()
        for f in np.unique(field): i=np.where(~h&(field==f))[0]; u,z=np.unique(law[i],return_inverse=True); lot[i]=u[g.permutation(len(u))][z]
        def arm(lab,use):
            o=[]
            for d in(64,256): Z=A[:,:d]; t=Z.T@Z/len(Z); w=None if use is None else inside(Z[use],lab[a][use],field[a][use]); o+=[T.perlaw(T.places(B[:,:d]@Y,b),b) for Y in maps(t,w)]
            return np.array(o).T
        al=np.ones(len(a),bool); R[names[0]].append(arm(law,None)); R[names[1]].append(arm(law,al)); R[names[3]].append(arm(lot,al)); o=None
        for t in range(10):
            z=arm(law,(T.ten[a]!=t)&~np.isin(law[a],list(G['out'][t]))); o=np.full_like(z,np.nan) if o is None else o; o[parts==t]=z[parts==t]
        R[names[2]].append(o)
    v={}
    for k in names:
        x=np.array(R[k]); c=np.isfinite(x).sum(0); x=np.where(c>0,np.nansum(x,0)/np.maximum(c,1),np.nan); ok=np.isfinite(x[:,0]); o=np.full(L,np.nan)
        for t in range(10): o[parts==t]=x[parts==t][:,int(np.argmax(x[ok&(parts!=t)].mean(0)))]
        v[k]=o
    ok=np.isfinite(v['untaught']); p=parts[ok]; print('C2. real states, step 29, new situations of',ok.sum(),'laws, settings chosen by the other parts for every arm alike')
    def two(a,b): d=(v[a]-v[b])[ok]; c=np.array([(d-d.mean())[p==x].sum() for x in np.unique(p)]); se=np.sqrt((c**2).sum()*10/9)/len(d); return '%+.3f (95%% %+.3f to %+.3f), p %.4f'%(d.mean(),d.mean()-2.262*se,d.mean()+2.262*se,M.flip(d,p))
    for k in names: print('  %-38s %.3f'%(k,v[k][ok].mean()),'' if k=='untaught' else '| against untaught '+two(k,'untaught'))
    print('  the tested law taught too, against other laws only',two(names[1],names[2]))
if __name__=='__main__':
    X=np.load(os.path.join(sys.argv[1],'i2_plain.npy'))[:,4].astype(float); Z=(X-X.mean(0))/(X.std(0)+1e-6); T.lam=np.sort(np.linalg.eigvalsh(Z@Z.T)/len(Z))[::-1][:256]
    (made if len(sys.argv)>2 else lambda:real(X))()
