"""Reviewer's own judge (independent of experiments/). Used as a module and to reproduce verdicts."""
import sys, numpy as np
R=[(0,.025),(.025,.1),(.1,.2),(.2,.4),(.4,.8)]
def load(Z,p,w):
    g=lambda s:Z[p+'|'+s]; c=g('cost')[:,2*w:2*w+2]; return g('x'),c,g('file'),g('half')==0,list(g('names')),g('field')
def slices(x,s,w,k):
    e=np.unique(np.quantile(x,np.arange(1,k)/k)); b=np.searchsorted(e,x,'right'); v=np.bincount(b,w*s,len(e)+1)
    return lambda z: np.where(v[np.searchsorted(e,z,'right')]>=0,1,-1)
def wt(s): return np.where(s>0,.5/max((s>0).mean(),1e-9),.5/max((s<0).mean(),1e-9))
def kn(g,s): return np.mean([(g[s==v]==v).mean() if (s==v).any() else .5 for v in(1,-1)])*2-1
def learn(X,d,f,Xt,hi,k):
    m=(abs(d)<=hi)&(d!=0); x,s,ff=X[m],np.sign(d[m]),f[m]//5%4; best=(-9,0)
    for j in range(X.shape[1]):
        h=np.zeros(len(s))
        for q in range(4):
            a=ff!=q
            if a.any() and (~a).any(): h[~a]=slices(x[a,j],s[a],wt(s[a]),k)(x[~a,j])
        best=max(best,(kn(h,s),-j))
    j=-best[1]; return j,slices(x[:,j],s,wt(s),k)(Xt[:,j])
def judge(X,c,f,h,names,k=8,hair=10,rings=R,B=1000,MIN=100,seed=77,full=False,cut=None):
    ok=(abs(c[:,0]-c[:,1])>hair)&(c.min(1)>0)
    if cut is not None: ok&=cut
    X,c,f,h=X[ok],c[ok],f[ok],h[ok]; d=np.log2(c[:,1]/c[:,0]); Xt,dt,ft=X[~h],d[~h],f[~h]; X,d,f=X[h],d[h],f[h]
    r0=rings[0][1]; n=[int(((abs(dt)>a)&(abs(dt)<=b)).sum()) for a,b in rings]; m=abs(dt)<=.4; side=max((dt[m]>0).mean(),(dt[m]<0).mean()) if m.any() else 1
    o=dict(n=n,side=side)
    if min((abs(d)<=r0).sum(),n[0])<MIN: return dict(o,v='TOO FEW')
    if side>.7: o['one']=1
    u,fi=np.unique(ft,return_inverse=True); W=np.vstack([np.ones(len(u),int),np.random.default_rng(seed).multinomial(len(u),np.ones(len(u))/len(u),B)]); s=np.sign(dt)
    cn=lambda m:W@np.bincount(fi[m],minlength=len(u)); K=[];calls=[];pick=[]
    for i,(a,b) in enumerate(rings):
        if not full and i not in(0,1,len(rings)-1): continue
        j,g=learn(X,d,f,Xt,b,k); m=(abs(dt)>a)&(abs(dt)<=b); pick.append(names[j]); K.append(sum(cn(m&(s==v)&(g==v))/np.maximum(cn(m&(s==v)),1) for v in(1,-1))-1)
        if i<2: calls+=[cn(m&(g==v)&(s==v))/np.maximum(cn(m&(g==v)),1) for v in(1,-1)]
        if i==0: x=Xt[:,j]; q=np.quantile(x[m],[.1,.9]); room=((x>=q[0])&(x<=q[1])).mean()
    q=lambda v:np.quantile(v[1:],[.025,.975]); low=min(q(z)[0] for z in calls); inn,out,half=q(K[0]),q(K[-1]),q(K[0]-K[-1]/2)
    v=('SWITCH' if room>=.2 else 'BORDER') if low>.7 else 'NOT SEEN' if out[0]<.2 else 'BALANCE' if half[1]<0 and inn[0]<=.1 else 'UNCLEAR'
    if side>.7: v='ONE-SIDED('+v+')'
    return dict(o,v=v,K=[round(float(z[0]),2) for z in K],inn=inn.round(3),half=half.round(3),calls=[round(float(z[0]),2) for z in calls],low=round(low,2),room=round(float(room),2),pick=pick)
def show(t,o): print(f"{t:<46}{o['v']:<22} n0 {o['n'][0]:<5} side {o['side']:.3f}",*( [f"K {o['K']} inn {o['inn']} half {o['half']} calls {o['calls']} low {o['low']} room {o['room']} {o['pick']}"] if 'K' in o else []),flush=True)
if __name__=='__main__':
    for fn in('data','data2'):
        Z=np.load(f'results/SWITCH2/{fn}.npz'); print('==',fn)
        for p in dict.fromkeys(k.split('|')[0] for k in Z.files):
            for w in(0,1): X,c,f,h,nm,fl=load(Z,p,w); show(f'{p} {"AB"[w]}',judge(X,c,f,h,nm,full=True))
