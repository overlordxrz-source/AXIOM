# is the step enough to predict cost inside AX25's own table? leap 1 cell Q1 against leap 3; and is C4's own model a step-1 problem that jumps
import numpy as np
from scipy.integrate import solve_ivp
for a,b in ((1e-3,1e-3),(1e-3,.1),(1e-3,1.)):
    s=solve_ivp(lambda t,y:[y[1]*(1-y[0]*y[1]),y[0]*(1-y[0]*y[1])],(0,40),[a,b],dense_output=True,rtol=1e-10,atol=1e-13); t=np.linspace(0,40,400001); w=np.prod(s.sol(t),0); t10,t50,t90=[t[np.argmax(w>=q)] for q in (.1,.5,.9)]
    print('a·b, start',a,b,': gradient at the start',round(np.hypot(a,b),4),'(never zero), output 10%% at %.2f, 50%% at %.2f, 90%% at %.2f: %.0f%% of the wait is below 10%%'%(t10,t50,t90,100*t10/t50))
