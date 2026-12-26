"""real texts, no state, nothing fitted: do small words, length and signs alone find the partner? and the fields-only table with ties broken at random"""
import sys,re,collections; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_c/layer'); import layer2 as M, numpy as np, json
G=M.prepare(M.frame()); law,field,ten,r=G['law'],G['field'],G['tenth'],G['right']; n=len(law); T=json.load(open(M.O+'texts.json')); rows=r.any(1); L=sorted(set(law[rows])); pt=np.array([ten[law==l][0] for l in L])
FW='a an the of in on at to for from by with as is are was be been it its that this these those which when where while than then so but and or if each every one two more less most some any all only not no into over under between through until because after before per'.split()
def feat(t): w=re.findall(r"[a-z']+",t.lower()); c=collections.Counter(w); m=max(len(w),1); return [c[f]/m for f in FW]+[np.log(m),np.mean([len(x) for x in w]),t.count(',')/m,t.count('.')/m,t.count(';')/m,sum(ch.isdigit() for ch in t)/m]
F=np.array([feat(t) for t in T]); F=(F-F.mean(0))/(F.std(0)+1e-9); print('features',F.shape[1])
A=np.load('/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_c/author.npy').astype(float)
def go(name,S):
    out=np.full(n,np.nan); k=[np.full(n,np.nan),np.full(n,np.nan)]; g=np.random.default_rng(1)
    for x in np.where(rows)[0]:
        p=np.where((ten==ten[x])&(field!=field[x])&(~G['sib'][x]|r[x]))[0]; ok=r[x][p]; s=S(x)[p]; v=[]
        for _ in range(40): z=s+1e-7*g.random(len(p)); v.append(1/(1+(z[~ok]>z[ok].max()).sum()))
        out[x]=np.mean(v)
        for i in range(2):
            K=G['kinds'][i][law]; o=~ok&(K[p]==K[x])
            if o.any(): k[i][x]=np.mean([(s[o]<y).mean()+.5*(s[o]==y).mean() for y in s[ok]])
    a=np.array([out[(law==l)&rows].mean() for l in L]); kk=[np.array([np.nanmean(v[(law==l)&rows]) if np.isfinite(v[(law==l)&rows]).any() else np.nan for l in L]) for v in k]; return a,kk
g=np.random.default_rng(0); ch,_=go('chance',lambda x:np.zeros(n)); C=M.cos(F,F)
def show(name,a,kk): print(f'{name}: 1/place {a.mean():.3f}, by chance {ch.mean():.3f}, sign flip by parts p {M.flip(a-ch,pt):.4f} | in own kind',[('%.3f p %.3f'%(np.nanmean(v),M.flip((v-.5)[np.isfinite(v)],pt[np.isfinite(v)]))) for v in kk])
show('style (small words, length, signs)',*go('style',lambda x:C[x])); show('length alone',*go('len',lambda x:-abs(F[:,len(FW)]-F[x,len(FW)]))); show('same author',*go('author',lambda x:(A@A[x]>0).astype(float)))
FF=field.max()+1; SS={}
for k in range(10):
    al=(ten!=k)&~np.isin(law,list(G['out'][k])); P=np.zeros((137,FF)); [P.__setitem__((l,np.unique(field[al&(law==l)])),1) for l in set(law[al])]; N=P.sum(0); SS[k]=np.log((P.T@P+1)/(N[:,None]*N[None]/len(set(law[al]))+1))
show('field table from the learning laws',*go('field',lambda x:SS[ten[x]][field[x]][field]))
# pairs of lots and of true laws inside each part's learning set
q=[]
for k in range(10):
    al=np.where((ten!=k)&~np.isin(law,list(G['out'][k])))[0]; f=lambda l:((l[al][:,None]==l[al][None])&(field[al][:,None]!=field[al][None])).sum()/2; q.append((f(law),np.mean([f(M.lot(G,j)) for j in range(5)])))
print('pairs learned from, true and by lot, per part',[(int(a),int(b),round(a/b,2)) for a,b in q])
