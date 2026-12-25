"""Extra runs asked by a second look: T3 with and without the ready-made address as a rival; rejecting, all-or-nothing links, new threshold; T5 kinds needed with the added condition."""
import numpy as np, importlib.util, io, contextlib
def load(f):
    s=importlib.util.spec_from_file_location(f,f+'.py'); m=importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
c=load('chances23'); g=lambda s:s.split()[0]
for tau,s in ((15,5),(25,15)):
    for L in (5,7,10,15):
        o=55-L; print(f'T3 kinds {tau}, starts {s}, lead {L}: six rivals',g(c.T3(A0=o,T=o,C=o,H=(o,)*3,A=55,Ap=65,sol=6,tau=tau,s=s,R=6000)),' ready-made far down',g(c.T3(A0=o,T=5,C=o,H=(o,)*3,A=55,Ap=65,sol=6,tau=tau,s=s,R=6000)))
rng=np.random.default_rng(8); N=60000; oth=np.sort(rng.normal(size=(N,149)),1); ten=oth[:,-10]; mx=rng.normal(size=(N,150)).max(1)
for q in (.2,.3,.35,.4,.45,.5,.7):
    t=np.where(rng.random(N)<q,8,rng.normal(size=N)); f=t>ten; a=(mx>np.quantile(t[f],.1)).mean(); thr=np.quantile(np.where(f,t,-9),.6); b=1. if f.mean()<.4 else (mx>thr).mean()
    print(f'all-or-nothing, {q:.0%} locked: found {f.mean():.0%}, wrong acceptances as written {a:.0%}, new {b:.0%}')
d=load('chances5b')
for K in (120,160,200): print('T5 with the added condition, 1 in 5 needs both, kinds',K,'%.0f%%'%(100*d.run((.2,0,0,.8),K=K)[1]))
