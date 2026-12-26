from own import *
print('--- continuous limits, n=4 K=2, grid with the critical points and points just beside them')
d=1e-7;c=[1/5,3/13,3/11,8/71,1/13,1/9,10/13,1/3,2/5]
g=np.array(sorted(set(np.round([i/60 for i in range(61)]+[x+s for x in c for s in (-d,0,d)],12))))
lam=half(4);old=Game('ins',lam,2,g);print('base',old.v,3/104)
for nm,kd,l,K,t in [('rec','rec',lam,2,None),('sum','sum',lam,2,None),('slot','mix',lam,2,None),('w1/3','ins',geo(4,1/3),2,None),('equal','ins',[.125]*4,2,None),('reversed','ins',lam[::-1],2,None),('K+1','ins',lam,3,None)]:
    N=Game(kd,l,K,g,t);print(f'{nm:9s} best {N.v:.6f} first {N.first()} opening {opening(old,N)[1]:.4f} copy {copy(old,N,np.min):.4f}-{copy(old,N,np.max):.4f}  deterministic whole-method loss over best {old.v/N.v:.4f}')
print('exact guesses: 15/13=%.4f 85/78=%.4f 55/39=%.4f 55/52=%.4f 10/9=%.4f 44/26=%.4f'%(15/13,85/78,55/39,55/52,10/9,176/104))
print('--- known threshold, copying loss over many thresholds (n=4,K=2)')
R=[]
for t in np.arange(.01,1,.01):
    N=Game('tau',lam,2,np.array(sorted(set(np.round(list(g)+[t-d,t,t+d],12)))),t);o=Game('ins',lam,2,np.array(sorted(set(np.round(list(g)+[t-d,t,t+d],12)))))
    R.append((round(t,2),N.first(),copy(o,N,np.min),copy(o,N,np.max)))
print('first queries seen',set(map(lambda r:tuple(r[1]),R)));print(' '.join(f'{a}:{x:.2f}-{y:.2f}' for a,_,x,y in R[::3]))
print('share of thresholds with least copying loss >1.4103:',np.mean([x>1.4103 for _,_,x,_ in R]),' >=2:',np.mean([x>=2-1e-6 for _,_,x,_ in R]))
print('--- opening loss of one more query, other sizes, by grid')
for n,K,ms in ((3,1,(20,120)),(4,1,(20,120)),(4,2,(20,60,90)),(5,1,(60,)),(5,2,(12,40,54)),(5,3,(8,16,24,30)),(6,2,(24,40))):
    for m in ms:
        gg=np.linspace(0,1,m+1);o=Game('ins',half(n),K,gg);N=Game('ins',half(n),K+1,gg);a=opening(o,N);print(f'n={n} {K}->{K+1} grid {m+1}: {a[0]:.3f} to {a[1]:.3f}')
print('--- compromise'); b=[(max(5*s,1.3*(1-s)),s) for s in np.linspace(0,1,630001)];print(min(b),65/63,13/63)
