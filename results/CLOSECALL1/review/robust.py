# points 1, 3, 4 with the registered judge itself: planted signs, worlds of middling strength, other handicaps, refitted jackknife
import sys,time; sys.path.insert(0,'experiments/CLOSECALL1')
import numpy as np, closejudge as J
from multiprocessing import Pool
def dd(x,f,q=.5,perkind=False):
    F=np.unique(f); d=np.zeros(x.shape[::2])
    for j in range(x.shape[2]):
        if perkind: m=np.zeros(len(x)); 
        if perkind:
            for g in F: m[f==g]=np.median(x[f==g][:,:,j])
        else:
            v=np.concatenate([x[f==g][:,:,j].ravel() for g in F]); w=np.concatenate([np.full(200*(f==g).sum(),1/(f==g).sum()) for g in F]); o=np.argsort(v); m=np.full(len(x),v[o][np.searchsorted(np.cumsum(w[o]),w.sum()*q)])
        s=np.sign(x[:,:,j]-m[:,None]); s[s==0]=np.where(np.arange(200)%2,1,-1)[None].repeat(len(s),0)[s==0]; d[:,j]=np.round(-s.mean(1),2)
    return d
def p(n,z):
    print(n,'|',z['v']); 
    for k in ('look','look, kind known','|d| exactly'):
        if k in z['out']: a=z['out'][k]; print(f"    {k:18s} {100*a['share']:+.1f} [{100*a['lo']:+.1f},{100*a['hi']:+.1f}] close {100*a['close']:+.1f} [{100*a['clo']:+.1f},{100*a['chi']:+.1f}]",flush=True)
if __name__=='__main__':
    t0=time.time(); d,t,f,text,R=J.load('deciding'); x=np.load('results/CLOSECALL1/deciding.npz')['x']; assert (dd(x,f)==d).all(); F=np.unique(f); part=sys.argv[1]
    with Pool(6) as P:
        if part=='a':
            for e in (.05,.07,.15): p(f'planted in deciding files, error {e}, three idle traits',J.judge(P,d,np.stack([np.c_[np.abs(d[:,j])+np.random.default_rng(j).normal(0,e,len(d)),t[:,:3]] for j in range(6)],1),f,None,full=False,boot=300))
            src=J.made_up
            import inspect; code=inspect.getsource(src)
            for s in (1.,1.5,2.5):
                ns=dict(np=np); exec(code.replace("2.5 if case == 'weak' else .6",str(s)),ns)
                for k in range(3):
                    a=ns['made_up']('shared',np.random.default_rng(300+k)); z=J.judge(P,*a,None,full=False,boot=300); p(f'shared world, sign correlates {1/np.sqrt(1+s*s):.2f}, seed {k}',z)
        if part=='b':
            for n,kw in (('handicap at 40%',dict(q=.4)),('handicap at 60%',dict(q=.6)),('handicap makes every kind even',dict(perkind=True))): p(n,J.judge(P,dd(x,f,**kw),t,f,text,boot=300))
            # delete one kind and refit everything
            v=[]
            for g in F: k=f!=g; z=J.judge(P,d[k],t[k],f[k],None,full=False,boot=2); v.append(z['out']['look']['share'])
            v=np.array(v)*100; print('refitted without one kind:',dict(zip(map(str,F),v.round(2))),'jackknife error',np.sqrt(14/15*((v-v.mean())**2).sum()).round(2))
    print(round(time.time()-t0),'s')
