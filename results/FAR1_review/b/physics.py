"""Are the notes right as physics? 300 random pairs of unlike pendulums (1 longer AND heavier), weak spring between the bobs, small swings, no friction, exact solution by modes."""
import numpy as np
r=np.random.default_rng(3); g=9.81; bad=dict(slow_same=0,fast_opp=0,slow_long_most=0,fast_short_most=0,S_minus_ratio=0,mass_sum=0,force_rule=0,lab_line_right=0,wrong_weight_exactly_on_line=0,some_wrong_weight_scatters_under_a_thousandth=0,second_diff=0,weights_signs=0)
for _ in range(300):
    l2=r.uniform(.3,1); l1=l2*r.uniform(1.1,2); m2=r.uniform(.2,1); m1=m2*r.uniform(1.1,3); k=r.uniform(.02,.3)*min(m1,m2)*g/l1
    M=np.diag([m1,m2]); Ki=np.array([[m1*g/l1+k,-k],[-k,m2*g/l2+k]]); w2,V=np.linalg.eig(np.linalg.solve(M,Ki)); o=np.argsort(w2); w=np.sqrt(w2[o]); V=V[:,o]
    rs,rf=V[1]/V[0]                              # S/L in slow and fast
    bad['slow_same']+=rs<=0; bad['fast_opp']+=rf>=0; bad['slow_long_most']+=abs(rs)>=1; bad['fast_short_most']+=abs(rf)<=1
    dt=2*np.pi/w[1]/9; t=np.arange(200)*dt; q=np.array([np.cos(w[0]*t+.4),.7*np.cos(w[1]*t+1.9)]); L,S=(V/V[0])@q
    def resid(v,f): c=2*np.cos(f*dt); y=v[:-2]+v[2:]; return np.abs(y-c*v[1:-1]).max()/np.abs(v).max()
    bad['S_minus_ratio']+=resid(S-rf*L,w[0])>1e-9 or resid(S-rs*L,w[1])>1e-9
    bad['mass_sum']+=resid(m1*L+m2*rs*S,w[0])>1e-9 or resid(m1*L+m2*rf*S,w[1])>1e-9
    F=r.normal(size=2); acc=np.linalg.solve(M,F); 
    for x in (rs,rf): bad['force_rule']+=abs(m1*acc[0]+m2*x*acc[1]-(F[0]+x*F[1]))>1e-9
    W=[m2*rs/m1,m2*rf/m1]; bad['weights_signs']+=W[0]*W[1]>=0
    def scat(v): y=v[:-2]+v[2:]; u=v[1:-1]; c=(u@y)/(u@u); return np.abs(y-c*u).max()/np.abs(v).max()
    bad['lab_line_right']+=max(scat(L+x*S) for x in W)>1e-9; wr=[scat(L+x*S) for x in (0,W[0]+.5,W[1]-.5,1.) if min(abs(x-W[0]),abs(x-W[1]))>.2]; bad['wrong_weight_exactly_on_line']+=min(wr)<1e-9; bad['some_wrong_weight_scatters_under_a_thousandth']+=min(wr)<1e-3
    v=L+W[0]*S; y=v[2:]-2*v[1:-1]+v[:-2]; bad['second_diff']+=np.abs(y-(2*np.cos(w[0]*dt)-2)*v[1:-1]).max()>1e-9*np.abs(v).max()+1e-12
print('failures in 300 random pairs:',{a:int(b) for a,b in bad.items()})
