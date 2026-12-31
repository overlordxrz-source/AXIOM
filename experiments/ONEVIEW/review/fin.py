import numpy as np
z=np.load('P5.npz');P=z['P'];w=z['w'];num=z['num'];m=z['m'];pr=np.load('prep5.npz')['pr'];k=len(w);V=83328
keys=[(m[i],num[i],tuple(np.unique(pr[i],return_counts=True)[1])) for i in range(k)];print('kinds',k,'distinct keys',len(set(keys)))
D=np.diag(P);rng=np.random.default_rng(5)
def sim(same_price=False,runs=400):
    diffs=[];tw=[];per=np.zeros(k);n=np.zeros(k);clus=[]
    for r in range(runs):
        f=rng.choice(k,300,p=w);pool=rng.choice(k,1200,p=w);d=np.abs(np.log(num[pool][None]/num[f][:,None]));d[pool[None]==f[:,None]]=99
        if same_price:d[m[pool][None]!=m[f][:,None]]+=50
        j=pool[np.argmin(d,1)];x=D[f]-P[f,j];diffs.append(x.mean());tw.append(D[f].mean());np.add.at(per,f,x);np.add.at(n,f,1)
    return np.mean(diffs),np.std(diffs)/runs**.5,np.std(diffs),per/np.maximum(n,1)
for s in(0,1):
    a,b,c,per=sim(bool(s));print('twin-control, same price',s,'%.4f se %.4f; spread between sets of 300 from kinds alone %.4f'%(a,b,c));
    print('  weight of kinds with diff>.10: %.3f, <-.10: %.3f, |d|<.05: %.3f'%(w[per>.1].sum(),w[per<-.1].sum(),w[abs(per)<.05].sum()))
    if s==0:p0=per
# smoother control: all other kinds within 5% of N, weighted
x=[];ww=[]
for i in range(k):
    q=(abs(np.log(num/num[i]))<.05);q[i]=False
    if q.any():x.append(D[i]-(w[q]@P[i,q])/w[q].sum());ww.append(w[i])
x=np.array(x);ww=np.array(ww);print('within 5%% of N: %.4f covering %.3f'%((x*ww).sum()/ww.sum(),ww.sum()))
i=np.argsort(-w)[:25]
for a in i:print('N',num[a],'price',m[a],'w %.4f twin %.3f lot %.3f nearN-control %.3f mean common %.2f'%(w[a],D[a],P[a]@w,D[a]-p0[a],num[a]**2/V))
print('by N');
for lo,hi in((0,100),(100,200),(200,400),(400,1000),(1000,1e6)):
    q=(num>=lo)&(num<hi);W=w[q].sum();print(lo,hi,'w %.3f twin %.3f control %.3f'%(W,(w*D)[q].sum()/W,(w*(D-p0))[q].sum()/W))
ex=np.argsort(-w*abs(p0))[:12];print('largest contributions',[(int(num[a]),int(m[a]),round(w[a],4),round(p0[a],3)) for a in ex])
print('extremes among kinds',[(int(num[a]),round(w[a],5),round(D[a],3),round(D[a]-p0[a],3)) for a in list(np.argsort(p0)[:4])+list(np.argsort(-p0)[:6])])
