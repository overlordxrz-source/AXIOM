import numpy as np
r=np.random.default_rng(11);n,c,a,b=2000,.33,.33,.37;A=r.binomial(n,a,40000)/n;R=r.binomial(n,b,40000)/n
h=1.96*np.sqrt((1-A)/(A*n)+(1-R)/(R*n));stop=np.log(A/R)-h>np.log(.8);above=R-1.96*np.sqrt(R*(1-R)/n)>c
e=(A-c)-.8*(R-c);he=1.96*np.sqrt(A*(1-A)/n+.64*R*(1-R)/n)
print(f'chance {c} address {a} reading {b}, {n} questions: raw ratio {a/b:.2f}; ratio rule stops {stop.mean():.2f}; stops with reading shown above chance {(stop&above).mean():.2f}; rule with E: stop {(above&(e-he>0)).mean():.2f}, pass {(above&(e+he<0)).mean():.2f}')
