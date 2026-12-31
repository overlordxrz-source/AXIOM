import numpy as np,time,sys
z=np.load('prep5.npz');B=z['B'];pr=z['pr'];size=z['size'];V=len(B);w=size/size.sum();n=5
m=pr.min(1);best=(pr==m[:,None]);num=best.sum(1);Bf=best.astype(np.float32);k=len(m)
code=lambda b:(np.left_shift(np.int64(1),b)).sum(1)
c0=code(B.astype(np.int64));o=np.argsort(c0);cs=c0[o]
rng=np.random.default_rng(2026);par=None
def gl():
    while 1:
        c=rng.integers(1,32,5);s={0}
        for v in c:
            if int(v) in s:break
            s|={x^int(v) for x in s}
        else:return c
def perm():
    c=gl();t=np.zeros(32,np.int64)
    for i in range(5):t[1<<i:2<<i]=t[:1<<i]^c[i]
    return o[np.searchsorted(cs,code(t[B]))]
T=int(sys.argv[1]);hit=np.zeros((k,k));hit2=np.zeros((k,k));com=np.zeros((k,k));exd=np.zeros(k);exl=[];t0=time.time();dtw=[];dl=[]
for t in range(T):
    p=perm();C=Bf@Bf[:,p].T;h=C>.5;hit+=h;com+=C
    dtw.append((w*np.diag(h)).sum());dl.append(w@h@w)
    if t%8==0:
        e=((pr+pr[:,p]).min(1)-2*m)/(2*m);exd+=e
        a=rng.choice(k,60,p=w);b=rng.choice(k,60,p=w);exl+=(((pr[a]+pr[b][:,p]).min(1)-m[a]-m[b])/(m[a]+m[b])).tolist()
print(T,time.time()-t0)
P=(hit+hit.T)/2/T;np.savez('P5.npz',P=P,com=com/T,w=w,num=num,m=m)
L=num[:,None]*num/V
print('Lemma n=5: mean ratio of counts, weighted',(w@(com/T)@w)/(w@L@w),'diag',(w*np.diag(com/T)).sum(),(w*np.diag(L)).sum())
print('lot %.4f se %.4f'%(w@P@w,np.std(dl)/T**.5),'twin %.4f se %.4f'%((w*np.diag(P)).sum(),np.std(dtw)/T**.5))
nt=(T+7)//8;print('extra twin %.4f lot %.4f'%((w*exd/nt).sum(),np.mean(exl)))
