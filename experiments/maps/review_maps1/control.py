"""partly scrambled control: every kind has private names for sign, number of exits, operation, leaf and which-exit words (kind of action, leaf-or-operation, and number of actions keep their names). control.py LANG BOOK FIRST N"""
import sys, numpy as np, sim
lang,book,a,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); w=sim.World(lang); K0=w.K
sim.ARMS=['fresh','everything','whole','parts','hedge','hedgewhole','edit','editw','editwfloor','wholemix','editwmix']
with open(f'out/control_{lang}_{book}_{a}.txt','w') as fh:
    for s in range(a,a+n):
        g=np.random.default_rng([s,79]); w.K=[]
        for o,c,m,p,x,y,st in K0:
            po,pd,pl,pp,pi=g.permutation(w.ns),g.permutation(5),g.permutation(4),g.permutation(5),g.permutation(4)
            mp=np.arange(89); mp[:4]=pl; e=np.arange(80); mp[4:84]=4+16*pp[e//16]+4*pl[e//4%4]+pl[e%4]; mp[84:88]=84+pi
            w.K.append((po[o],pd[c],m,p,mp[x],mp[y],st))
        _,b=sim.life(w,book,'random',s)
        for arm in sim.ARMS: print(s,arm,*(f'{z:.3f}' for z in b[arm]),file=fh,flush=True)
