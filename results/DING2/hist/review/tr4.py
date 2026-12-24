from tr import *
t0=time.time()
def tune(X):
    out=[]
    for lr in (.001,.003,.006,.01,.015):
        for wd in (0,.1):
            for sc in (1,.6): r=[run(x[1],None,x[3],2,lr,wd,sc,700) for x in X]; out.append((st.median(r),lr,wd,sc,r))
    out.sort(); return out
for plr in (.003,.01):
    X=[prac(s,plr,0) for s in range(301,305)]; o=tune(X); print('practice itself at step size',plr,'decay 0: cost',[x[4] for x in X],'best three after',o[:3],flush=True)
    Y=[prac(s,plr,0) for s in range(305,325)]; r=[run(y[1],None,y[3],2,*o[0][1:4],1500) for y in Y]; q=[run(y[0],None,y[3],2,.003,0,1.5,1500) for y in Y]
    print('  fresh 305-324: practised median',st.median(r),'scratch',st.median(q),'practised faster',sum(a<b for a,b in zip(r,q)),'slower',sum(a>b for a,b in zip(r,q)),'practice cost median',st.median(y[4] for y in Y),flush=True)
print('sec %.0f'%(time.time()-t0))
