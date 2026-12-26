from own import *; import time,sys
theirs=sorted([i/20 for i in range(21)]+[3/13,.22,3/14])
crit=[3/13,.22,3/14,1/5,3/11,8/71,1/13,2/65+1/5,1/3]
def show(n,K,g,lab):
    lam=half(n);old=Game('ins',lam,K,g);print(f'## {lab} n={n} K={K} grid {len(g)} base {old.v:.6f} first {old.first()}')
    T=[('rec','rec',lam,K,None),('sum','sum',lam,K,None),('random slot','mix',lam,K,None),('w 1/3','ins',geo(n,1/3),K,None),('w 2/3','ins',geo(n,2/3),K,None),('equal','ins',[.125]*n,K,None),('reversed','ins',lam[::-1],K,None)]
    if K+1<n: T.append(('K+1','ins',lam,K+1,None))
    if K>1: T.append(('K-1','ins',lam,K-1,None))
    if K+1<n: T+=[('tau %.2f'%t,'ins' and 'tau',lam,K,t) for t in (.05,.1,.15,.2,.3,.4,.5,.6,.7,.8,.9)]
    for nm,kd,l,k,t in T:
        N=Game(kd,l,k,g,t)
        if N.v<1e-12: print(nm,'best 0');continue
        o=opening(old,N);s=f'{nm:12s} best {N.v:.6f} first {N.first()} opening {o[0]:.3f}-{o[1]:.3f}'
        if k>=K: s+=f'  copy {copy(old,N,np.min):.4f}-{copy(old,N,np.max):.4f}  state-by-state best {copy(old,N,np.min,True):.4f}-{copy(old,N,np.max,True):.4f}'
        print(s)
t0=time.time()
show(4,2,theirs,'THEIR GRID')
fine=sorted(set(np.round(list(np.linspace(0,1,521))+crit+[x-1e-6 for x in crit]+[x+1e-6 for x in crit],12)))
g120=sorted(set(np.round(list(np.linspace(0,1,105))+[3/13-1e-6,3/13],12)))
old=None
show(4,2,g120,'FINER 1/104 + just below 3/13')
print(time.time()-t0)
