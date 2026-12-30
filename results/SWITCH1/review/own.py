"""Own judge (no code shared with judge.py): six verdicts, then the same under other choices."""
import numpy as np, sys, time
A,B=[np.load(f'results/SWITCH1/{h}.npz') for h in ('practice','test')]
PA={'sort':('merge','counting'),'smallest k':('heap','split'),'find in tree':('level_by_level','deep_first'),'find text':('naive','skip'),'common part':('side_by_side','gallop'),'compare':('greedy','matches')}
def get(Z,p):
    c=Z[p+'|cost']; w=list(Z[p+'|ways']); i,j=[w.index(x) for x in PA[p]]
    return dict(X=Z[p+'|x'],d=np.log2(np.maximum(c[:,j],1)/np.maximum(c[:,i],1)),f=Z[p+'|file'],F=Z[p+'|field'],c=np.minimum(c[:,i],c[:,j]))
def sub(D,m): return {k:v[m] for k,v in D.items()}
def table(x,s,bins,wt):
    e=np.unique(np.quantile(x,np.arange(1,bins)/bins)); b=np.searchsorted(e,x,side='right')
    vote=np.bincount(b,weights=np.where(s>0,1/max((s>0).sum(),1),-1/max((s<0).sum(),1)),minlength=len(e)+1); return e,vote>=0
def say(r,x): return np.where(r[1][np.searchsorted(r[0],x,side='right')],1,-1)
def K(g,s): return (np.mean(g[s>0]==1) if (s>0).any() else .5)+(np.mean(g[s<0]==-1) if (s<0).any() else .5)-1
def ring_guess(T,E,hi,bins,fix=None):
    m=(np.abs(T['d'])<=hi)&(T['d']!=0); X,s,f=T['X'][m],np.sign(T['d'][m]),T['f'][m]; best=(-9,0)
    for j in range(X.shape[1]) if fix is None else [fix]:
        h=np.zeros(len(s))
        for q in range(4): a=(f//5)%4!=q; h[~a]=say(table(X[a,j],s[a],bins,1),X[~a,j])
        best=max(best,(K(h,s),-j))
    j=-best[1]; return say(table(X[:,j],s,bins,1),E['X'][:,j]),j
def verdict(T,E,inner=(0,.025),outer=(.4,.8),bins=8,cut=.5,room=.2,fix=None,draws=1000,many=150):
    r=np.random.default_rng(3); u,fi=np.unique(E['f'],return_inverse=True); W=np.vstack([np.ones(len(u)),r.multinomial(len(u),np.ones(len(u))/len(u),draws)]); s=np.sign(E['d']); ks=[]; js=[]; n0=0
    for lo,hi in (inner,outer):
        g,j=ring_guess(T,E,hi,bins,fix); m=(abs(E['d'])>lo)&(abs(E['d'])<=hi); k=-1
        for v in (1,-1): q=m&(s==v); k=k+(W@np.bincount(fi[q],g[q]==v,len(u)))/np.maximum(W@np.bincount(fi[q],minlength=len(u)),1)
        ks.append(k); js.append(j); n0=n0 or m.sum()
    a,b=ks; l=lambda v:np.quantile(v[1:],[.025,.975]); h=l(a-cut*b); m=(abs(E['d'])<=.4)&(s!=0); side=max(np.mean(s[m]>0),np.mean(s[m]<0)); x=E['X'][:,js[0]]; z=x[(abs(E['d'])<=inner[1])&(s!=0)]; q=np.quantile(z,[.1,.9]); rm=np.mean((x>=q[0])&(x<=q[1]))
    v='ONE-SIDED' if side>.7 else 'TOO FEW' if n0<many else 'NOT SEEN' if l(b)[0]<.2 else ('SWITCH' if rm>=room else 'BORDER') if h[0]>0 else 'UNDECIDED' if h[1]>=0 else 'MIXED' if l(a)[0]>.1 else 'BALANCE'
    return v,a[0],b[0],n0,h,js,rm
def show(t,T,E,**k):
    hi=k.get('inner',(0,.025))[1]
    if min(np.sum((abs(D['d'])<=hi)&(D['d']!=0)) for D in (T,E))<60: print(f'  {t:<34}fewer than 60 close calls'); return
    v,a,b,n,h,j,rm=verdict(T,E,**k); print(f'  {t:<34}{v:<10} inner {a:+.2f} outer {b:+.2f} n {n:>5}  inner-half [{h[0]:+.2f},{h[1]:+.2f}] feature {j} room {rm:.2f}',flush=True)
if __name__=='__main__':
    t0=time.time()
    for p in PA:
        T,E=get(A,p),get(B,p); print('\n'+p); show('as registered',T,E)
        for w in (.0125,.05,.1): show(f'inner ring to {w}',T,E,inner=(0,w))
        show('outer ring .8 to 1.6',T,E,outer=(.8,1.6)); show('outer ring 1.6 to 3.2',T,E,outer=(1.6,3.2)); show('outer ring .2 to .4',T,E,outer=(.2,.4))
        for b in (4,16,32): show(f'{b} slices',T,E,bins=b)
        show('cut one third',T,E,cut=1/3); show('cut two thirds',T,E,cut=2/3)
        # larger inputs: cheaper cost above median / upper quarter; same for training
        for q in (.5,.75): t=np.quantile(T['c'],q); show(f'cost above quantile {q}',sub(T,T['c']>t),sub(E,E['c']>t))
        if p in('sort','smallest k'): t=np.median(T['X'][:,0]); show('n above median',sub(T,T['X'][:,0]>t),sub(E,E['X'][:,0]>t)); show('n at least 200',sub(T,T['X'][:,0]>=200),sub(E,E['X'][:,0]>=200))
        for F in ('code','text','binary'): show(F+' only',sub(T,T['F']==F),sub(E,E['F']==F))
        # single rows
        key=np.column_stack([E['X'],E['d']]); _,i=np.unique(key,axis=0,return_index=True); show('repeated rows once',T,sub(E,i))
        if p=='smallest k':
            for a in (2,3): show(f'k at least {a}',sub(T,T['X'][:,5]>=a),sub(E,E['X'][:,5]>=a))
        if p=='find in tree': show('without depth 5',sub(T,T['X'][:,0]<5),sub(E,E['X'][:,0]<5)); show('without depth 1 and 5',sub(T,(T['X'][:,0]<5)&(T['X'][:,0]>1)),sub(E,(E['X'][:,0]<5)&(E['X'][:,0]>1))); show('only depth 3 and 4',sub(T,np.isin(T['X'][:,0],(3,4))),sub(E,np.isin(E['X'][:,0],(3,4))))
        if p=='find text': show('without m = 2',sub(T,T['X'][:,0]>2),sub(E,E['X'][:,0]>2)); show('m at least 4',sub(T,T['X'][:,0]>3),sub(E,E['X'][:,0]>3))
    print(f'{time.time()-t0:.0f} s')
