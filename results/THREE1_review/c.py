"""own check of WHO_IS_THE_PARTNER: exact ranks modulo a prime, every set of readings, all four worlds, both ways of asking"""
import itertools as I, numpy as np, time
p=2147483629; r=2; m=3
def inv(a):
    e=p-2; o=np.ones_like(a); b=a%p
    while e: 
        if e&1: o=o*b%p
        b=b*b%p; e>>=1
    return o
def rank(M):
    M=M.copy()%p; N,R,C=M.shape; k=np.zeros(N,int); idx=np.arange(N)
    for c in range(C):
        ok=(np.arange(R)[None]>=k[:,None])&(M[:,:,c]!=0); has=ok.any(1); w=ok.argmax(1); s=idx[has]
        if not len(s): continue
        kk=k[s]; a=M[s,kk].copy(); M[s,kk]=M[s,w[s]]; M[s,w[s]]=a
        pv=M[s,kk]*inv(M[s,kk,c])[:,None]%p; M[s,kk]=pv; f=M[s,:,c].copy(); f[np.arange(len(s)),kk]=0
        M[s]=(M[s]-f[:,:,None]*pv[:,None,:]%p)%p; k[s]+=1
        if (k==R).all(): break
    return k
def world(pair):
    # free: per problem y1..yr, z1..zr are readings; x free; a=sum z - x, b=sum y - x  -> choose free x,a,b,y1..y(r-1),z1..z(r-1)
    d=3+2*(r-1); u=np.eye(m*d,dtype=np.int64); Q=[];X=[]
    for t in range(m):
        o=t*d; x,a,b=u[o],u[o+1],u[o+2]
        if pair and t==pair[1]: a,b=u[pair[0]*d+1],u[pair[0]*d+2]
        y=[u[o+3+j] for j in range(r-1)]; z=[u[o+3+r-1+j] for j in range(r-1)]; y=y+[x+b-sum(y)]; z=z+[x+a-sum(z)]
        Q+=y+[a+sum((j+1)*c for j,c in enumerate(y))]+z+[b+sum((j+1)*c for j,c in enumerate(z))]; X.append(x)
    return np.array(Q),np.array(X)
W={q:world(q) for q in (None,(0,1),(0,2),(1,2))}; n=m*2*(r+1)
for size in (10,11,12,13):
    t0=time.time(); Sx=np.array(list(I.combinations(range(n),size))); told=both=full=sure=0
    for P in np.array_split(Sx,max(1,len(Sx)//3000)):
        R={};T={}
        for q,(Q,X) in W.items(): R[q]=rank(Q[P]); T[q]=rank(np.concatenate([Q[P],np.broadcast_to(X,(len(P),)+X.shape)],1))==R[q]
        h=(0,1); k=T[h]
        # a world q shows itself if some combination vanishes in world h but not in q: rank of the two side by side is larger than the rank in h
        shows={q:rank(np.concatenate([W[h][0][P],W[q][0][P]],2))>R[h] for q in W if q!=h}
        okn=k&(T[None]|shows[None]); ok3=k&(T[0,2]|shows[0,2])&(T[1,2]|shows[1,2]); told+=k.sum(); both+=okn.sum(); full+=(okn&ok3).sum(); sure+=ok3.sum()
    print(f'{size} of {n}: told who {told} | strangers possible {both} | strangers and the other pairs possible {full} | a pair for certain, unknown which {sure} | {time.time()-t0:.0f} s',flush=True)
f=lambda m,r:(m*(2*r+1)-2*r,m*(2*r+1)-r,m*(2*r+1)); print('table m=3 r=2',f(3,2),'m=100 r=3',f(100,3),'groups 10 of 100:',100*4+3*10,'| share of the bill the pair saves: m=3 %.3f m=100 %.4f'%(2/15,3/700))
# if the signature is not exact: a read with an error, equal = nearer than 3 errors; strangers from a spread of 1
g=np.random.default_rng(3)
for e in (1e-6,1e-3,1e-2):
    for M in (10,100,1000,10000):
        v=[]
        for _ in range(5): s=np.sort(g.normal(size=M)); v.append((np.searchsorted(s,s+3*e*2**.5,'right')-np.arange(M)-1).sum())
        print(f'error {e:g}, list {M}: false meetings {np.mean(v):.1f}, for each problem {2*np.mean(v)/M:.3f}')
