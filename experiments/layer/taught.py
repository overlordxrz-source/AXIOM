"""A look AFTER the result of LAYER1, exploratory, decides nothing.  taught.py STATES
A. Does the taught map help with NEW situations of laws it WAS taught?   B. Made-up: how many laws does such a map need before it finds a weak lesson?"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import layer2 as M, numpy as np
G=M.frame(); law,field,ten,right,sib,N=(G[k] for k in('law','field','tenth','right','sib','N')); n=len(law); L=law.max()+1; MIX=(.1,.3,.6,1.); SET=[(d,m,c) for d in(64,256) for m in MIX for c in range(16)]
def halves(seed):
    """each law cut in two; situations that share a name stem or an entry stay together"""
    g=np.random.default_rng([41,seed]); h=np.zeros(n,bool)
    for l in range(L):
        k=np.where(law==l)[0]; c=list(range(len(k)))
        for a in range(len(k)):
            for b in range(a):
                if N[k[a]]&N[k[b]] or (sib[k[a],k[b]] and not right[k[a],k[b]]): o,w=c[a],c[b]; c=[w if x==o else x for x in c]
        size=[0,0]; 
        for x in g.permutation(sorted(set(c))): m=[k[i] for i in range(len(k)) if c[i]==x]; s=int(size[1]<size[0] or (size[0]==size[1] and g.random()<.5)); h[m]=s; size[s]+=len(m)
    return h
def places(Y,b):
    """1/place of the first right partner for situations b, all others of b as pool"""
    K=M.cos(Y,Y); r=right[np.ix_(b,b)]; pool=(field[b][:,None]!=field[b][None])&(~sib[np.ix_(b,b)]|r); q=r.any(1); Z=np.where(pool,K,-9); top=np.where(r,Z,-9).max(1)[:,None]; v=np.full(len(b),np.nan); v[q]=1/(1+((Z>top)&~r).sum(1)[q]); return v
def perlaw(v,b): o=np.full(L,np.nan); [o.__setitem__(l,v[(law[b]==l)&np.isfinite(v)].mean()) for l in np.unique(law[b][np.isfinite(v)])]; return o
def arm(A,B,b,use):
    """all settings of a map taught by the situations marked in use (None: untaught) -> laws x settings"""
    out=[]
    for d in(64,256):
        Z=A[:,:d]; t=Z.T@Z/len(Z); w=None if use is None else M.spread(Z[use],law[a_][use],field[a_][use])
        for m in MIX:
            V,c=M.curves(t if w is None else (1-m)*t+m*w*np.trace(t)/np.trace(w)); Y=B[:,:d]@V; out+=[perlaw(places(Y*x,b),b) for x in c]
    return np.array(out).T
def made(g,laws,r): z=np.repeat(g.normal(size=(laws,256)),6,0)*np.sqrt(r)+g.normal(size=(6*laws,256))*np.sqrt(1-r); return z*np.sqrt(lam),np.repeat(np.arange(laws),6)
def find(Y,l,size=13):
    K=M.cos(Y,Y); o=[]
    for i in range(0,l.max()+1,size): k=np.where((l>=i)&(l<i+size))[0]; S=K[np.ix_(k,k)]; same=l[k][:,None]==l[k][None]; np.fill_diagonal(S,-9); r=same&~np.eye(len(k),dtype=bool); j=np.argmax(np.where(r,np.random.default_rng(1).random(r.shape),-1),1); top=S[np.arange(len(k)),j][:,None]; o.append((1/(1+((S>top)&~same).sum(1))).mean())
    return float(np.mean(o))
if __name__=='__main__':
    parts=np.array([ten[law==l][0] for l in range(L)]); X=np.load(os.path.join(sys.argv[1],'i2_plain.npy'))[:,4].astype(float); names=['untaught','taught: all laws, the tested one too','taught: other laws only','other laws, half of them','other laws, a quarter','only divided','control: taught by lot, all laws']; R={k:[] for k in names}
    Q=(X-X.mean(0))/(X.std(0)+1e-6); w=np.linalg.eigvalsh(Q@Q.T)[::-1]; print('A. step 29. Share of the whole spread in the strongest 64 / 256 directions: %.2f / %.2f'%(w[:64].sum()/w.sum(),w[:256].sum()/w.sum()))
    for seed in range(8):
        h=halves(seed); a_,b=np.where(~h)[0],np.where(h)[0]; m,sd=X[a_].mean(0),X[a_].std(0)+1e-6; A,T=(X[a_]-m)/sd,(X[b]-m)/sd; w,V=np.linalg.eigh(A@A.T); k=np.argsort(-w)[:256]; P=A.T@V[:,k]/np.sqrt(w[k]); A,B=A@P,T@P; g=np.random.default_rng([43,seed]); allr=np.ones(len(a_),bool)
        R['untaught'].append(arm(A,B,b,None)); R['taught: all laws, the tested one too'].append(arm(A,B,b,allr)); R['only divided'].append(np.repeat(perlaw(places(T,b),b)[:,None],len(SET),1))
        true=law.copy(); law=law.copy()
        for f in np.unique(field): i=np.where(~h&(field==f))[0]; u,z=np.unique(true[i],return_inverse=True); law[i]=u[g.permutation(len(u))][z]
        A_=[]; lab=law[a_].copy(); law=true
        for d in(64,256):
            Z=A[:,:d]; t=Z.T@Z/len(Z); s=M.spread(Z,lab,field[a_])
            for m in MIX: V_,c=M.curves((1-m)*t+m*s*np.trace(t)/np.trace(s)); Y=B[:,:d]@V_; A_+=[perlaw(places(Y*x,b),b) for x in c]
        R['control: taught by lot, all laws'].append(np.array(A_).T)
        for name,part in(('taught: other laws only',1),('other laws, half of them',.5),('other laws, a quarter',.25)):
            o=np.full((L,len(SET)),np.nan)
            for t in range(10): ls=np.array([l for l in np.unique(law[a_]) if parts[l]!=t and l not in G['out'][t]]); ls=g.permutation(ls)[:round(part*len(ls))]; z=arm(A,B,b,np.isin(law[a_],ls)); o[parts==t]=z[parts==t]
            R[name].append(o)
    v={}
    for k in names:
        x=np.nanmean(np.array(R[k]),0); ok=np.isfinite(x[:,0]); o=np.full(L,np.nan)
        for t in range(10): s=np.nanmean(x[ok&(parts!=t)],0); o[parts==t]=x[parts==t][:,int(np.argmax(s))]      # settings chosen by the other parts, for every arm alike
        v[k]=o
    ok=np.isfinite(v['untaught']); print('laws',ok.sum(),'| situations taught / asked about',(~h).sum(),h.sum(),'| 1/place of the first right partner, pool = all situations asked about')
    def two(a,b):
        d=(v[a]-v[b])[ok]; p=parts[ok]; u=np.unique(p); c=np.array([d[p==x].sum()-d.mean()*(p==x).sum() for x in u]); se=np.sqrt((c**2).sum()*len(u)/(len(u)-1))/len(d); return '%+.3f (95%% %+.3f to %+.3f), p %.4f'%(d.mean(),d.mean()-2.262*se,d.mean()+2.262*se,M.flip(d,p))
    for k in names: print('  %-38s %.3f'%(k,v[k][ok].mean()),'' if k=='untaught' else '| against untaught '+two(k,'untaught'))
    print('  the tested law taught too, against other laws only',two(names[1],names[2])); print('  the tested law taught too, against lot',two(names[1],names[6]))
    print('B. made-up states with the spread of the real ones; 24 of the 96 strongest directions carry the law more than the rest does; %d situations per law'%6)
    lam=np.sort(np.linalg.eigvalsh(Q@Q.T)/n)[::-1][:256]
    for r0,extra in((.1,.2),(.1,.3),(.15,.2)):
        for laws in(137,300,1000,3000):
            res=[]
            for seed in range(4 if laws<1000 else 2):
                g=np.random.default_rng([47,seed,laws]); r=np.full(256,r0); r[g.permutation(96)[:24]]+=extra; Z,l=made(g,laws,r); V1,l1=made(g,260,r); V2,l2=made(g,520,r); T=Z.T@Z/len(Z); m=Z.reshape(laws,6,256).mean(1); W=(Z-np.repeat(m,6,0)); W=W.T@W/(5*laws); best={}
                for name,ms in(('untaught',[0]),('taught',MIX)):
                    c=[(find(V1@V*x,l1),V*x) for q in ms for V,cs in [M.curves((1-q)*T+q*W*np.trace(T)/np.trace(W))] for x in cs]; best[name]=find(V2@max(c,key=lambda y:y[0])[1],l2)
                for name in('told',): best[name]=max((find(V1*x,l1),find(V2*x,l2)) for p in(.5,1) for x in [np.sqrt(r/(1-r))/lam**(p/2)])[1]
                res.append([best[k] for k in('untaught','taught','told')])
            u,t,o=np.mean(res,0); print('  law share %.2f, in 24 directions %.2f more | %4d laws: untaught %.3f, taught %+.3f, told the directions %+.3f | part reached %.2f'%(r0,extra,laws,u,t-u,o-u,(t-u)/(o-u)),flush=True)

