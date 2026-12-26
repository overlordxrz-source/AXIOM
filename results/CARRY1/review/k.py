from own import *
for n,K,m in ((5,3,20),(6,3,20),(7,3,20),(8,3,20),(7,2,40)):
    g=np.linspace(0,1,m+1);o=Game('ins',half(n),K,g)
    for t in (.12,.33,.5,.76):
        N=Game('tau',half(n),K,g,t);print(f'n={n} K={K} base first {o.first()} known threshold {t}: first {N.first()} losses by first query',' '.join('%.5f'%float(N.Q[(),i]) for i in range(n)))
for n,K,m in ((7,1,60),(8,1,60),(7,2,60),(8,2,60),(6,3,30),(7,3,30),(8,3,24),(6,4,14),(7,4,12)):
    g=np.linspace(0,1,m+1);print(f'n={n} K={K} grid {m+1}',{k:Game(k,half(n),K,g).first() for k in ('ins','rec','sum','mix')})
