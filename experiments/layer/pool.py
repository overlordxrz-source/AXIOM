"""Look E, after relatives.py: leaving the asked law and its relatives out of the teaching hardly lowered the gain, yet LAYER1 found next to none. One difference: in the looks most WRONG candidates belonged to laws the map had been taught; in LAYER1 none did.
Same map, two pools of equal size: wrong ones from untaught laws, wrong ones from taught laws. The asked law and its relatives are never taught.  pool.py STATES. Exploratory"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); sys.argv=[sys.argv[0],sys.argv[1],'field']
import taught as T, layer2 as M, numpy as np
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'relatives.py')).read(); i=src.index('law,field,ten'); exec(src[i:src.index("names=['untaught'")])      # the same halves: one law in one field stays together
FOLDS=5; keys=[(p,a) for p in('wrong ones untaught','wrong ones taught') for a in('untaught map','taught map','taught with half the laws')]; R={k:[] for k in keys}; info=[]
for seed in range(8):
    g=np.random.default_rng([59,seed]); h=halves(seed); a,b=np.where(~h)[0],np.where(h)[0]; T.a_=a; m,sd=X[a].mean(0),X[a].std(0)+1e-6; A,B=(X[a]-m)/sd,(X[b]-m)/sd; w,V=np.linalg.eigh(A@A.T); k=np.argsort(-w)[:256]; P=A.T@V[:,k]/np.sqrt(w[k]); A,B=A@P,B@P; la,lb=law[a],law[b]
    r=T.right[np.ix_(b,b)]; asked=np.unique(lb[r.any(1)]); fold=g.permutation(L)%FOLDS; base=(field[b][:,None]!=field[b][None])&~T.sib[np.ix_(b,b)]; o={k:np.full((L,len(T.SET)),np.nan) for k in keys}
    for l in asked:
        q=np.where((lb==l)&r.any(1))[0]; near=set(np.where(G['near'][l])[0].tolist())|{l}; U=[x for x in range(L) if fold[x]==fold[l] and x not in near]; C=[x for x in range(L) if fold[x]!=fold[l] and x not in near]; C2=g.permutation(C)[:len(U)]; half=g.permutation(C)[:len(C)//2]
        pools={'wrong ones untaught':base[q]&np.isin(lb,U),'wrong ones taught':base[q]&np.isin(lb,C2)}; n=[np.minimum.reduce([p[i].sum() for p in pools.values()]) for i in range(len(q))]
        for p in pools.values():      # equal size for every question
            for i in range(len(q)): j=np.where(p[i])[0]; p[i]=False; p[i,g.permutation(j)[:n[i]]]=True
        info.append((len(C),np.mean(n)))
        for name,use in(('untaught map',None),('taught map',np.isin(la,C)),('taught with half the laws',np.isin(la,half))):
            v={p:[] for p in pools}
            for d in(64,256):
                Z=A[:,:d]; t=Z.T@Z/len(Z); w=None if use is None else M.spread(Z[use],la[use],field[a][use])
                for m in T.MIX:
                    V,c=M.curves(t if w is None else (1-m)*t+m*w*np.trace(t)/np.trace(w)); Y=B[:,:d]@V
                    for x in c:
                        y=Y*x; y=y/np.linalg.norm(y,axis=1,keepdims=True); K=y[q]@y.T; top=np.where(r[q],K,-9).max(1)[:,None]
                        for p,pl in pools.items(): v[p].append((1/(1+((K>top)&pl).sum(1))).mean())
            for p in pools: o[p,name][l]=v[p]
    for k in keys: R[k].append(o[k])
v={}
for k in keys:
    x=np.array(R[k]); c=np.isfinite(x).sum(0); x=np.where(c>0,np.nansum(x,0)/np.maximum(c,1),np.nan); ok=np.isfinite(x[:,0]); z=np.full(L,np.nan)
    for t in range(10): z[parts==t]=x[parts==t][:,int(np.argmax(x[ok&(parts!=t)].mean(0)))]
    v[k]=z
ok=np.isfinite(v[keys[0]]); p=parts[ok]; print('laws',ok.sum(),'| laws taught, wrong ones per question, on average %.0f, %.0f'%tuple(np.mean(info,0)))
def say(name,d): d=d[ok]; c=np.array([(d-d.mean())[p==x].sum() for x in np.unique(p)]); se=np.sqrt((c**2).sum()*len(c)/(len(c)-1))/len(d); print('  %-66s %+.3f (95%% %+.3f to %+.3f), p %.4f'%(name,d.mean(),d.mean()-2.262*se,d.mean()+2.262*se,M.flip(d,p)))
for k in keys: print('  %-22s %-28s %.3f'%(*k,v[k][ok].mean()))
D={}
for q in('wrong ones untaught','wrong ones taught'):
    for n in('taught map','taught with half the laws'): D[q,n]=v[q,n]-v[q,'untaught map']; say(q+': '+n+' against untaught',D[q,n])
say('gain against taught wrong ones minus gain against untaught ones',D['wrong ones taught','taught map']-D['wrong ones untaught','taught map'])
