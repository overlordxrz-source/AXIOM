"""stripped version: one step, one size, one shrinkage; many worlds. strip.py WORLD NWORLDS NSH [scheme] [d] [lam] [key=val]"""
import sys,random,math; from worlds import *
from multiprocessing import Pool
name,nw,ns=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); scheme=sys.argv[4] if len(sys.argv)>4 else 'asis'; d=int(sys.argv[5]) if len(sys.argv)>5 else 64; lam=float(sys.argv[6]) if len(sys.argv)>6 else .4; kw={k:float(v) for k,v in (z.split('=') for z in sys.argv[7:])}
SP=4; ATOMS=len(sys.argv)>4 and sys.argv[4].startswith('atoms'); AT=L.split(range(nl),10,random.Random(4242)); ATI=np.array([next(a for a in range(10) if l in AT[a]) for l in range(nl)])
FAKE=os.environ.get('FAKE','')   # 'block' or 'all': the trained arm gets a relabelling that has nothing to do with the states, one for the whole world
MASK=os.environ.get('MASK','')=='entry'; OTHER=os.environ.get('OTHER','')=='1'
SE=np.array([[bool(set(a)&set(b)) for b in EN] for a in EN])
def within(Z,l,f,se):
    if not MASK: return L.within(Z,l,f)
    A=((l[:,None]==l[None])&(f[:,None]!=f[None])&~se).astype(float); u,m=np.unique(l,return_inverse=True); k=np.bincount(m); p=np.bincount(m,A.sum(1)); A*=(np.where(p>0,(k-1)/np.maximum(p,1),0))[m][:,None]; return Z.T@(A.sum(1)[:,None]*Z-A@Z)/A.sum()
pre=[]
for sp in range(SP):
    for fo in range(5):
        r=random.Random(1000*sp+7); folds=L.split(range(nl),5,r) if not ATOMS else [set().union(*(AT[a] for a in z)) for z in L.split(range(10),5,r)]; test=folds[fo]; te=np.array([i for i in range(n) if law[i] in test]); q=[(c[s],c[t],c['card'],c['decides']) for c in C if c['law'] in test for s,t in('ab','ba')]
        ends={x for z in q for x in z[:2]}; tr=np.array([i for i in range(n) if law[i] not in test and not L.twins(N,i,ends)]); at={x:i for i,x in enumerate(te)}
        Q=[(at[x],at[y],c,np.array([field[z]!=field[x] and (law[z]!=law[x] or z==y) for z in te])) for x,y,c,dd in q if dd]
        if OTHER: Q=[(at[x],[at[z] for z in te if law[z]==law[x] and field[z]!=field[x] and not SE[x,z]],c,np.array([field[z]!=field[x] and law[z]!=law[x] for z in te])) for x,y,c,dd in q if dd]; Q=[z for z in Q if z[1]]
        blk=np.zeros(nl,int)
        for b,v in enumerate(folds):
            for l in v: blk[l]=b
        pre.append((sp,fo,te,tr,Q,blk))
dec=sorted({c for p in pre for _,_,c,_ in p[4]})
def score(H): return np.mean([np.mean(H[c]) for c in dec])
def world(seed):
    A=states(name,seed,1,**kw)[:,0].astype(float); arms=['t','u']+list(range(ns)); H={a:{c:[] for c in dec} for a in arms}; fk={}
    for sp,fo,te,tr,Q,blk in pre:
        B0=A[tr]; m,sd=B0.mean(0),B0.std(0)+1e-6; B0=(B0-m)/sd; w,V=np.linalg.eigh(B0@B0.T); k=np.argsort(-w)[:d]; P=B0.T@V[:,k]/np.sqrt(w[k]); Z=B0@P; Y=((A[te]-m)/sd)@P; lt,ft=law[tr],field[tr]
        for a in arms:
            if a=='t':
                lf=lt
                if FAKE:
                    key=sp if FAKE=='block' else 0
                    if key not in fk:
                        gg=np.random.default_rng([seed,key,99]); full=law.copy()
                        for f in range(nf):
                            for b in (range(5) if FAKE=='block' else [None]):
                                kk=np.where((field==f)&((blk[law]==b) if b is not None else True))[0]; full[kk]=full[gg.permutation(kk)]
                        fk[key]=full
                    lf=fk[key][tr]
                S=within(Z,lf,ft,SE[np.ix_(tr,tr)])
            elif a=='u': S=Z.T@Z/len(Z)
            else:
                sh=lt.copy()
                if scheme=='asis': g=np.random.default_rng([sp,a,fo]); cell=ft
                elif scheme=='group':      # situations of one law in one field move together
                    g=np.random.default_rng([sp,a,fo]); cell=None
                    for f in np.unique(ft): kk=np.where(ft==f)[0]; u,ui=np.unique(lt[kk],return_inverse=True); sh[kk]=u[g.permutation(len(u))][ui]
                elif scheme=='groupsplit':
                    g=np.random.default_rng([sp,a]); cell=None; full=law.copy()
                    for f in range(nf):
                        for b in range(5):
                            kk=np.where((field==f)&(blk[law]==b))[0]
                            if len(kk): u,ui=np.unique(law[kk],return_inverse=True); full[kk]=u[g.permutation(len(u))][ui]
                    sh=full[tr]
                elif scheme in('atoms','atomsgroup'):     # ONE relabelling per j for all splits and folds: inside field x atom (a tenth of the laws, never cut by a fold)
                    if ('s',a) not in fk:
                        g=np.random.default_rng([a,31]); full=law.copy()
                        for f in range(nf):
                            for b in range(10):
                                kk=np.where((field==f)&(ATI[law]==b))[0]
                                if not len(kk): continue
                                if scheme=='atoms': full[kk]=full[g.permutation(kk)]
                                else: u,ui=np.unique(law[kk],return_inverse=True); full[kk]=u[g.permutation(len(u))][ui]
                        fk['s',a]=full
                    sh=fk['s',a][tr]
                elif scheme=='split': g=np.random.default_rng([sp,a]); cell=None      # one relabelling for all five folds of a split, inside field x fold
                if scheme=='split':
                    full=law.copy()
                    for f in range(nf):
                        for b in range(5): kk=np.where((field==f)&(blk[law]==b))[0]; full[kk]=full[g.permutation(kk)]
                    sh=full[tr]
                elif scheme=='asis':
                    for f in np.unique(ft): kk=np.where(ft==f)[0]; sh[kk]=sh[g.permutation(kk)]
                S=within(Z,sh,ft,SE[np.ix_(tr,tr)])
            M=Y@L.roots(S,[lam])[0]; M=L.cos(M,M)
            for x,y,c,p in Q: H[a][c].append((M[x][p]>np.max(M[x,y])).sum()+1<=5)
    s=[score(H[a]) for a in range(ns)]; T=score(H['t']); d1=np.array([np.mean(H['t'][c])-np.mean(H['u'][c]) for c in dec])
    return seed,T,score(H['u']),np.mean(s),np.std(s,ddof=1),(1+sum(x>=T-1e-12 for x in s))/(1+ns),L.flip(d1,4000)
if __name__=='__main__':
    with Pool(4) as P: R=np.array(list(P.imap_unordered(world,range(nw))))
    z=(R[:,1]-R[:,3])/R[:,4]; ps,pu=R[:,5],R[:,6]
    print(FAKE,'MASK' if MASK else '','OTHER' if OTHER else '',len(dec),name,scheme,'d',d,'lam',lam,kw,'worlds',nw,'shuffles',ns,'| trained %.3f untrained %.3f shuffled %.3f'%tuple(R[:,1:4].mean(0)),'| sd of trained-shuffled over worlds %.4f, sd among shuffles %.4f, mean z %.2f sd z %.2f'%((R[:,1]-R[:,3]).std(),R[:,4].mean(),z.mean(),z.std()),'| shuffle gate p<=.05: %d (%.3f) | untrained gate: %d (%.3f) | V1 YES: %d (%.3f)'%((ps<=.05).sum(),(ps<=.05).mean(),(pu<=.05).sum(),(pu<=.05).mean(),(np.maximum(ps,pu)<=.05).sum(),(np.maximum(ps,pu)<=.05).mean()),flush=True)
