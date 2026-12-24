# which strength do whole and parts choose after exactly three finds of the same goal (blocks by goal) against random order? taken with rules drawn from a fresh start
import numpy as np, sim
from collections import Counter
for lang,book in (('equal','words'),('full','pair')):
    w=sim.World(lang); F=sim.flat(w.ns,book); G=(['od'] if book=='pair' else ['o','d'])+['n']+sim.G4
    for how in ('same goal','random'):
        C={g:Counter() for g in G}; W=Counter(); r=np.random.default_rng(900777)
        for _ in range(300):
            g=r.integers(3); ks=[1+g,4+g,7+g] if how=='same goal' else r.choice(np.arange(1,10),3,replace=False); fs=[]
            for k in ks:
                X=w.K[k]; q=sim.chance(F,X,book); i=r.choice(len(q),p=q/q.sum()); ac=[int(X[4][i]),int(X[5][i])][:X[3][i]]+[88]; t=sim.acttab(F)
                while len(ac)<X[2][i]+1: ac.append(int(r.choice(89,p=t/t.sum())))
                fs.append(sim.count(w.ns,X[0][i],X[1][i],X[2][i],ac))
            sc=sim.scores(fs,F,G); W[sim.MENU[int(np.argmax(sum(sc.values())))]]+=1
            for g_ in G: C[g_][sim.MENU[int(np.argmax(sc[g_]))]]+=1
        print(lang,book,how,'share choosing the strongest trust (1): whole',round(W[1.]/300,2),{g:round(C[g][1.]/300,2) for g in G})
