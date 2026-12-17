import json,itertools,sys,time,numpy as np; from rev import *; from experiments.h2_ceiling import new_laws
import experiments.h2_ceiling as H
R=json.load(open('results/H2_ceiling/run.json'))['laws']; L=new_laws(); assert all(R[k]['law']==l for k,l in L.items())
P=np.array(list(itertools.permutations(range(8)))); mx=0;logn={}
for i,(k,l) in enumerate(L.items()):
    d=generate(8801+i,l); t,e=told(d,l); la=np.array(l); 
    if k in('normal0','exp0','exp2','two0','sparse1'):   # brute 8!
        y,s=ev(d); ds=0
        for n in range(60):
            lk=np.stack([logk(y[n:n+1],s[n:n+1],a)[0] for a in l],1); w=lk[np.arange(8),P].sum(1); w=np.exp(w-w.max()); w/=w.sum(); q=(w[:,None]*(la[P]*np.tanh(y[n]*la[P]/s[n]))).sum(0); ds=max(ds,abs(q-t[n]).max())
        print(k,'8! brute vs my subset DP',ds)
    a,ae=H.posterior(d,l); b,be=H.posterior(d,l,True); dif=abs(a-t).max(),abs(b-t).max(); y,s=ev(d)
    V=dict(told=act(d['z'],d['beta'],t),fixed=act(d['z'],d['beta'],d['u']),agree=act(d['z'],d['beta'],(d['z']+d['u'])/2)); B=broad(d); 
    for m in B: V[f'broad{m}']=act(d['z'],d['beta'],B[m])
    for m in (0,16,64): V[f'scale{m}']=act(d['z'],d['beta'],scale(d,m))
    err=max(abs(v.mean()-R[k]['mean'][n]['mean']) for n,v in V.items()); over=max(abs(st(V[n]-V['fixed'])[1]-R[k]['over_fixed'][n]['lower']) for n in V if n!='fixed')
    print(k,[round(x,2) for x in l],'post diff plain/log %.1e %.1e'%dif,'evid spread %.1e'%np.ptp(ae-e),'vs raw mean %.1e low %.1e'%(err,over),'fixed',round(V['fixed'].mean(),4),flush=True)
    np.savez(sys.argv[1]+f'/V_{k}.npz',**V)
