"""After-the-fact look at LIVE1 outcomes (exploratory, no verdict; written after the score was seen).  live1_after.py DIR   (DIR: run folder, or results/LOOP3/live1 with out*.gz unpacked elsewhere)"""
import sys; sys.argv, REST = ['x'], sys.argv[1:]; sys.path.insert(0,'experiments/loop3'); from live1 import *
d = REST[0]
print('library', n, 'families', dict(collections.Counter(fam.tolist())), 'with >=2 needed facts, no near copy', {int(f): int(((fam==f)&(nd>=2)&(copy==0)).sum()) for f in np.unique(fam)})
Y=[];F=[];OV=[]
A=('N','X','L1','L2','P','H','T','D','B2','X2','M2')
for G in (0,1,2):
    Q,blk=problems(G); r={}; [r.update(read(f'{d}/out{k}_{G}')) for k in (1,2,3)]; b=bundles(d,G)
    Y.append(np.array([[float(r[int(i),a][0]) if (int(i),a) in r else np.nan for a in A] for i in Q])); F+=[(G,int(MOD[i])) for i in Q]
    # facts of the bundle not in N
    OV.append([[len(set(b[int(i),a])-set(b[int(i),'N'])) for a in ('X','L2','P')]+[len(set(b[int(i),'L2'])&set(b[int(i),'X'])-set(b[int(i),'N']))] for i in Q])
Y=np.concatenate(Y);F=np.array(F);OV=np.concatenate(OV); c={a:j for j,a in enumerate(A)}
u,k=np.unique(F[:,0]*10**6+F[:,1],return_inverse=True);uf=u//10**6;g=np.random.default_rng(5);draws=np.concatenate([g.choice(np.where(uf==f)[0],(4000,(uf==f).sum())) for f in range(3)],1)
def ci(e,t):
    for nm,s in (('pooled',True),('numbers',F[:,0]==0),('sequences',F[:,0]==1),('maps',F[:,0]==2)):
        m=~np.isnan(e)&s;E=np.bincount(k,np.where(m,e,0),len(u));W=np.bincount(k,m*1.,len(u));v=100*E[draws].sum(1)/np.maximum(W[draws].sum(1),1);print(f'{t} {nm}: {100*E.sum()/W.sum():+.2f} [{np.percentile(v,2.5):+.2f},{np.percentile(v,97.5):+.2f}] n {int(m.sum())}')
y=lambda a:Y[:,c[a]]
U=lambda *a:np.max([y(x) for x in a],0)
print('new facts beyond N: X, L2, P, shared by L2 and X', OV.mean(0).round(2))
for a in (('N',),('X',),('L2',),('N','X'),('N','L2'),('X','L2'),('X','P'),('N','X','L2'),('N','X','P'),('N','X','L1')): print(a, int(U(*a).sum()))
ci(U('N','X','L2')-U('N','X','P'),'closed by N, X or L2 minus N, X or P')
s=~np.isnan(y('T')); ci(np.where(s,y('L2')-y('T'),np.nan),'L2 - T'); ci(np.where(s,y('L2')-y('N'),np.nan),'L2 - N on the 1,200'); ci(np.where(s,y('L2')-y('X'),np.nan),'L2 - X on the 1,200')
t=~np.isnan(y('M2')); print('second tries: M2',int(y('M2')[t].sum()),'X2',int(y('X2')[t].sum()),'either',int(np.nanmax([y('M2')[t],y('X2')[t]],0).sum()),'B2 or X2',int(np.nanmax([y('B2')[t],y('X2')[t]],0).sum()),'B2 or M2',int(np.nanmax([y('B2')[t],y('M2')[t]],0).sum()))
