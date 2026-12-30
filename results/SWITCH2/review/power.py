"""1. How right must a planted switch be to pass, at the real case numbers? 2. How often is the outcome 'balance is usual' when files are drawn again (one-sided limit only)? 3. Would any smooth formula pass 'no switch'?"""
import sys, numpy as np; from mine import *
Z=np.load('results/SWITCH2/data2.npz'); rng=np.random.default_rng(11); T=['three tables','sums of stretches','many lookups','code a text','word list','list that reorders','powers']
def plant(p,w,q,tilt=0,part=1.,reps=15):
    X,c,f,h,nm,fl=load(Z,p,w); ok=abs(c[:,0]-c[:,1])>10; X,c,f,h=X[ok],c[ok],f[ok],h[ok]; d=abs(np.log2(c[:,1]/c[:,0])); n=0; g=0; m=(d<=.8); X,d,f,h=X[m],d[m],f[m],h[m]; x=X[:,0]; s=np.where(x>np.median(x),1,-1)
    for i in range(reps):
        on=rng.random(len(d))<q; sg=np.where(on,s,-s)
        if part<1: z=X[:,1]; reg=z<=np.quantile(z,part); sg=np.where(reg,sg,rng.choice([-1,1],len(d)))
        b=np.full(len(d),1e6); o=judge(X,np.column_stack([b,b*2**(sg*d)]),f,h,nm,B=200,seed=i); n+=o['v']=='SWITCH'; g+=o['v'] in('BALANCE',)
    return n/reps,g/reps
print('share of planted switches named SWITCH, by how often the influence is right (K = 2q-1)')
for p,w in(('sums of stretches',1),('many lookups',0),('three tables',0),('powers',0),('list that reorders',0)):
    print(f'  {p} {"AB"[w]}',' '.join(f'q {q:.2f}: {plant(p,w,q)[0]:.2f}' for q in(.7,.75,.8,.85,.9)),flush=True)
print('perfect switch (q=.95) but only in a part of the questions, a coin elsewhere: SWITCH / BALANCE')
for p,w in(('three tables',0),('list that reorders',0)): print('  ',p,' '.join(f'part {a}: {plant(p,w,.95,part=a)}' for a in(.3,.5,.7)),flush=True)
# 2
S={}; u=np.unique(Z['powers|file'][Z['powers|half']==1]); W=rng.multinomial(len(u),np.ones(len(u))/len(u),4000)
for p in T+['long numbers']:
    for w in(0,1):
        X,c,f,h,nm,fl=load(Z,p,w); t=~h; c=c[t]; fi=np.searchsorted(u,f[t]); d=np.log2(np.maximum(c[:,1],1e-9)/np.maximum(c[:,0],1e-9)); m=(abs(d)<=.4)&(abs(c[:,0]-c[:,1])>10); a=(W@np.bincount(fi[m&(d>0)],minlength=len(u)))/(W@np.bincount(fi[m],minlength=len(u))); S[p]=S.get(p,False)|(np.maximum(a,1-a)>.7)
us=sum(~S[p] for p in S); ba=sum(~S[p] for p in('three tables','many lookups','word list','list that reorders')); print('files drawn again, verdicts held fixed, only the .70 one-sided limit moves: usable counts',dict(zip(*map(lambda x:x.tolist(),np.unique(us,return_counts=True)))),'balance more than half in',np.mean(ba>us/2).round(3))
