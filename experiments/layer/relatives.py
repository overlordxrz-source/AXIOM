"""A check of look A (taught.py), after an objection: is its gain only (1) the same thing reworded, or (2) taught by close RELATIVES of the asked law?  relatives.py STATES stem|field
stem: halves as in look A.  field: situations of one law in one field also stay together, so that no thing asked about was taught in other words.
New arm: every law except the asked one, its close relatives left in. Exploratory"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import taught as T, layer2 as M, numpy as np
law,field,ten,G,L=T.law,T.field,T.ten,T.G,T.L; MODE=sys.argv[2]; parts=np.array([ten[law==l][0] for l in range(L)]); X=np.load(os.path.join(sys.argv[1],'i2_plain.npy'))[:,4].astype(float)
def halves(seed):
    if MODE=='stem': return T.halves(seed)
    g=np.random.default_rng([53,seed]); h=np.zeros(len(law),bool)
    for l in range(L):
        k=np.where(law==l)[0]; c={i:int(field[i]) for i in k}
        for i in k:
            for j in k:
                if c[i]!=c[j] and (T.N[i]&T.N[j] or (T.sib[i,j] and not T.right[i,j])): o,w=c[i],c[j]; c={x:(w if y==o else y) for x,y in c.items()}
        size=[0,0]
        for x in g.permutation(sorted(set(c.values()))): m=[i for i in k if c[i]==x]; s=int(size[1]<size[0] or (size[0]==size[1] and g.random()<.5)); h[m]=s; size[s]+=len(m)
    return h
names=['untaught','all laws, the asked one too','all laws but the asked one, relatives left in','other laws only, no relatives, not its part','the asked law and its relatives left out only']; R={k:[] for k in names}; pairs=[]
for seed in range(8):
    h=halves(seed); a,b=np.where(~h)[0],np.where(h)[0]; T.a_=a; m,sd=X[a].mean(0),X[a].std(0)+1e-6; A,B=(X[a]-m)/sd,(X[b]-m)/sd; w,V=np.linalg.eigh(A@A.T); k=np.argsort(-w)[:256]; P=A.T@V[:,k]/np.sqrt(w[k]); A,B=A@P,B@P; la=law[a]
    r=T.right[np.ix_(b,b)]; asked=np.unique(law[b][r.any(1)]); full=np.ones(len(a),bool); pairs.append(len(set(zip(law[b].tolist(),field[b].tolist()))&set(zip(la.tolist(),field[a].tolist()))))
    R[names[0]].append(T.arm(A,B,b,None)); R[names[1]].append(T.arm(A,B,b,full)); o={n:np.full((L,len(T.SET)),np.nan) for n in names[2:]}
    for t in range(10): z=T.arm(A,B,b,(ten[a]!=t)&~np.isin(la,list(G['out'][t]))); o[names[3]][parts==t]=z[parts==t]
    pool=(field[b][:,None]!=field[b][None])&(~T.sib[np.ix_(b,b)]|r)
    for l in asked:
        q=np.where((law[b]==l)&r.any(1))[0]; near=np.where(G['near'][l])[0]
        for n,use in((names[2],la!=l),(names[4],(la!=l)&~np.isin(la,near))):
            v=[]
            for d in(64,256):
                Z=A[:,:d]; t=Z.T@Z/len(Z); w=M.spread(Z[use],la[use],field[a][use])
                for m in T.MIX:
                    V,c=M.curves((1-m)*t+m*w*np.trace(t)/np.trace(w)); Y=B[:,:d]@V
                    for x in c: y=Y*x; y=y/np.linalg.norm(y,axis=1,keepdims=True); K=np.where(pool[q],y[q]@y.T,-9); top=np.where(r[q],K,-9).max(1)[:,None]; v.append((1/(1+((K>top)&~r[q]).sum(1))).mean())
            o[n][l]=v
    for n in names[2:]: R[n].append(o[n])
v={}
for k in names:
    x=np.array(R[k]); c=np.isfinite(x).sum(0); x=np.where(c>0,np.nansum(x,0)/np.maximum(c,1),np.nan); ok=np.isfinite(x[:,0]); o=np.full(L,np.nan)
    for t in range(10): o[parts==t]=x[parts==t][:,int(np.argmax(x[ok&(parts!=t)].mean(0)))]
    v[k]=o
ok=np.isfinite(v['untaught']); p=parts[ok]; print('halves by',MODE,'| laws',ok.sum(),'| same law and same field in both halves, combinations on average',np.mean(pairs))
def two(a,b): d=(v[a]-v[b])[ok]; c=np.array([(d-d.mean())[p==x].sum() for x in np.unique(p)]); se=np.sqrt((c**2).sum()*len(c)/(len(c)-1))/len(d); return '%+.3f (95%% %+.3f to %+.3f), p %.4f'%(d.mean(),d.mean()-2.262*se,d.mean()+2.262*se,M.flip(d,p))
for k in names: print('  %-48s %.3f'%(k,v[k][ok].mean()),'' if k=='untaught' else '| against untaught '+two(k,'untaught'))
f=lambda k:v[k][ok].mean(); print('  asked law taught, against relatives left in  ',two(names[1],names[2])); print('  relatives left in, against relatives left out ',two(names[2],names[4])); print('  part of the way from "other laws only" to "all laws" covered by relatives left in: %.2f'%((f(names[2])-f(names[3]))/(f(names[1])-f(names[3]))))
