from experiments.x6_count import *
for s in (6590,6591,6592):
    T,o,g=make('Z2xZ24',s); r=np.random.default_rng(s); p=r.permutation(N); fit=np.arange(307,921); x,y,z=gx[g[fit]],gy[g[fit]],o[fit]; f=np.empty(N,int); f[p]=2*(I%24)+I//24
    e=peel(x,y,z,1,1,f,np.random.default_rng(1)); print('planted correct map',s,'law alone',round(credit(x,y,z,1,1,f)/614,3),'law + shift',round(e[0]/614,3),e[3])
