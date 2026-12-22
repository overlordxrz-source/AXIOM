src=open('r5.py').read().split('A=[];gaps=[]')[0]; exec(src)
G=[];A=[]
for seed in range(6):
    r=np.random.default_rng(777+seed); op,ok,f=world(r); tot=g=a=0
    while tot<N:
        x=r.integers(S);c=r.integers(Q,size=L);T=np.zeros((m,L+1),int);T[:,0]=x;y=[x]
        for k,q in enumerate(c): y.append(op[q][y[-1]]); T[:,k+1]=[f[s,q][T[s,k]] for s in range(m)]
        if (T[:,L]==y[L]).any(): continue
        tot+=1; h=e=False
        for s in range(m):
            for k in range(1,L):
                for s2 in range(m):
                    if s2==s: continue
                    z=T[s,k]; good=z==y[k]
                    for j in range(k,L): z=f[s2,c[j]][z]; good&=z==y[j+1]
                    e|=z==y[L]; h|=good
        g+=h; a+=e
    G.append(100*g/N);A.append(100*a/N)
print('one switch, every state from the switch on right: %',np.round(G,1),np.mean(G).round(1),'| any hit incl. accidents',np.mean(A).round(1))
