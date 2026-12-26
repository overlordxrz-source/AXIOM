import sys,collections; sys.path.insert(0,'/Users/overlord/Projects/AXIOM/experiments/layer'); import layer2 as M, numpy as np, json
G=M.prepare(M.frame()); law,field,ten=G['law'],G['field'],G['tenth']; X=G['X']; n=len(law); fam=json.load(open(M.O+'families.json'))
print('sit',n,'laws',law.max()+1,'fields',field.max()+1,'right pairs',G['right'].sum()//2,'questions',G['right'].any(1).sum(),'laws',len(set(law[G['right'].any(1)])))
assert (G['right']==G['right'].T).all(); a,b=np.where(G['right']); print('right pairs across parts',(ten[a]!=ten[b]).sum())
near=G['near']
for k in range(10):
    ins=set(np.where(np.array(fam['tenth'])==k)[0].tolist()); need={j for i in ins for j in np.where(near[i])[0].tolist()}-ins
    te=np.where(ten==k)[0]; q=[i for i in te if G['right'][i].any()]
    print(k,'laws',len(ins),'deciding laws',len(set(law[q])),'questions',len(q),'left out ok',need==G['out'][k],len(need),'questions per law',sorted(collections.Counter(law[q]).values()))
# authors
Mg=M.J('KNOWN1/merged.json'); W=M.J('KNOWN1/mix_key.json'); src={str(i):{str(x['n']):x for x in M.J(f'KNOWN1/links_{i}.json')} for i in(1,2,3)}; at=collections.defaultdict(list); [at[M.L.norm(x['name'])].append(x['i']) for x in X]; A=np.zeros((n,3),bool)
for m in Mg:
    w=W[m['id']]
    if w['who'] in src:
        for s in 'ab':
            for i in at[M.L.norm(src[w['who']][w['src']]['side_'+s])]: A[i,int(w['who'])-1]=1
np.save('/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_c/author.npy',A)
print('authors per situation',A.sum(0),A.sum(1).min(),A.sum(1).max()); share=(A.astype(int)@A.T.astype(int))>0
pool=(ten[:,None]==ten[None])&(field[:,None]!=field[None])&(G['sib']==0); r=G['right']; rows=r.any(1)
def bylaw(f): 
    v=[]; 
    for l in set(law[rows]): 
        i=np.where((law==l)&rows)[0]; v.append((np.mean([f[x][r[x]].mean() for x in i]),np.mean([f[x][pool[x]].mean() for x in i])))
    return np.mean(v,0)
print('same author: right, wrong in the pool',bylaw(share.astype(float)))
# field pairs alone: how often are two fields partners among the laws one may learn from?
F=field.max()+1; rank=np.full(n,np.nan); rr=np.full(n,np.nan); rk={i:np.full(n,np.nan) for i in range(2)}; ch=np.full(n,np.nan)
for k in range(10):
    te=np.where(ten==k)[0]; al=(ten!=k)&~np.isin(law,list(G['out'][k])); P=np.zeros((137,F)); 
    for l in set(law[al]): P[l,np.unique(field[al&(law==l)])]=1
    N=P.sum(0); co=P.T@P; L=len(set(law[al])); S=np.log((co+1)/(N[:,None]*N[None]/L+1))
    for x in te:
        if not r[x].any(): continue
        p=np.where((ten==k)&(field!=field[x])&(~G['sib'][x]|r[x]))[0]; s=S[field[x],field[p]]; ok=r[x][p]; b=s[ok].max(); rr[x]=1/(1+(s>b).sum()+.5*((s==b)&~ok).sum()); m=ok.sum(); w=(~ok).sum(); 
        g=np.random.default_rng(x); ch[x]=np.mean([1/(1+(z[~ok]>z[ok].max()).sum()) for z in g.random((200,len(p)))])
        for i in range(2):
            K=G['kinds'][i][law]; o=(~ok)&(K[p]==K[x])
            if o.any(): rk[i][x]=np.mean([(s[o]<y).mean()+.5*(s[o]==y).mean() for y in s[ok]])
per=lambda v:np.array([np.nanmean(v[(law==l)&rows]) for l in sorted(set(law[rows])) if np.isfinite(v[(law==l)&rows]).any()])
print('FIELD PAIRS ALONE: 1/place %.3f, by chance %.3f | within own kind, sorter 1 %.3f (%d laws), sorter 2 %.3f (%d laws)'%(per(rr).mean(),per(ch).mean(),per(rk[0]).mean(),len(per(rk[0])),per(rk[1]).mean(),len(per(rk[1]))))
s1=per(rr)-per(ch); pt=np.array([ten[law==l][0] for l in sorted(set(law[rows]))]); print('against chance, sign flip by parts p',M.flip(s1,pt)); 
v=per(rk[0])-.5; pt=np.array([ten[law==l][0] for l in sorted(set(law[rows])) if np.isfinite(rk[0][(law==l)&rows]).any()]); print('own kind against .5 p',M.flip(v,pt))
print(sorted({x['field']:i for x,i in zip(X,field)}.items(),key=lambda t:t[1]),np.bincount(field))
# lots: share of true pairs that survive, number of pairs
for j in range(3): sh=M.lot(G,j); q=(sh[:,None]==sh[None])&(field[:,None]!=field[None]); print('lot',j,'pairs',q.sum()//2,'true among them %.3f'%((q&G['sib']).sum()/q.sum()),'situations that keep their law %.2f'%(sh==law).mean(),'same set of fields per label',all(set(field[law==l])==set(field[sh==l]) for l in range(137)))
