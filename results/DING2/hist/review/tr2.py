from tr import *
t0=time.time(); X=[prac(s) for s in range(301,305)]; best={}
for arm in ('wiped','scratch'):
    out=[]
    for lr in (.0015,.003,.006,.01,.015):
        for wd in (0,.1):
            for sc in (1,.6,1.5):
                r=[run(x[0] if arm=='scratch' else x[1],None,x[3],2,lr,wd,sc,700) for x in X]; out.append((st.median(r),lr,wd,sc,r))
    out.sort(); print(arm,'sec %.0f'%(time.time()-t0),flush=True)
    for o in out[:6]: print(o,flush=True)
