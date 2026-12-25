"""python3 main.py P R [runs] : smallest number of kinds, right/wrong simulation, then a fresh seed at exactly that number"""
import sys,json,time; from core import *
P,R=int(sys.argv[1]),int(sys.argv[2]); runs=int(sys.argv[3]) if len(sys.argv)>3 else 4000; t=time.time(); res=[]
def fitK(Ks,p,target=.8):
    z=ndtri(np.clip(p,1e-3,1-1e-3)); s=(p>.55)&(p<.96); x=np.log(Ks)
    if s.sum()<4: return None
    co=np.polyfit(x[s],z[s],2 if s.sum()>6 else 1); g=np.arange(Ks[s][0],Ks[s][-1]+1); f=np.polyval(co,np.log(g)); h=np.nonzero(f>=ndtri(target))[0]
    return (int(g[h[0]]),float(f[-1])) if len(h) else None
for c in CASES:
    w=V.index(WANT[c]); K0=normal_K(P,R,c); seed=7000000+1000*P+100*R+ord(c)
    top=int(min(3000,1.5*K0)) if np.isfinite(K0) else 3000
    r=dict(case=c,P=P,R=R,K_normal=float(K0))
    if K0>3300:
        v,_=simulate(seed,runs,[3000],P,R,c); r.update(K='over 3000',at=3000,verd=v[0].tolist(),runs=runs)
    else:
        Ks=np.unique(np.round(np.geomspace(max(8,.5*K0),top,30)).astype(int)); v,_=simulate(seed,runs,Ks,P,R,c); K=fitK(Ks,v[:,w])
        if K is None or K[0]>3000: K='over 3000'; at=3000
        else: K=at=K[0]
        v2,_=simulate(seed+50000,runs,[at],P,R,c)
        r.update(K=K,at=at,verd=v2[0].tolist(),runs=runs,curve=[Ks.tolist(),np.round(v,4).tolist()],maxstop=float(v[:,2].max()))
    res.append(r); print(c,P,R,'K',r['K'],'(normal theory %.0f)'%K0,'at',r['at'],dict(zip(V,np.round(100*np.array(r['verd']),2).tolist())),'%.0fs'%(time.time()-t),flush=True)
json.dump(res,open(f'final_{P}_{R}.json','w'))
