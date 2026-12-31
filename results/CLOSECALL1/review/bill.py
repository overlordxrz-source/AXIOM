# point 2: independent check of the bill, strength of the rival, ceiling
import sys,time; sys.path.insert(0,'experiments/CLOSECALL1')
import numpy as np, closejudge as J
from multiprocessing import Pool
D=J.D; c=1e-3
def mine(pi,c,N=800,cap=None):
    # plain own version: posterior by h,n ; dp; then forward walk per d. returns bill(tries) per d, P(more than 200 tries) per d
    L=np.log(J.PW);M=np.log(1-J.PW); val=None; act=[]
    for n in range(N,-1,-1):
        h=np.arange(n+1); lw=h[:,None]*L+(n-h)[:,None]*M+np.log(pi+1e-300); lw-=lw.max(1,keepdims=True); p=np.exp(lw); p/=p.sum(1,keepdims=True)
        a=p@np.maximum(-D,0); b=p@np.maximum(D,0) # loss if choose first / second
        st=np.minimum(a,b)
        if n==N: val=st; act.append((np.zeros(n+1,bool),a<=b)); continue
        up=p@J.PW; go=c+up*val[1:]+(1-up)*val[:-1]; g=go<st-1e-13; act.append((g,a<=b)); val=np.where(g,go,st)
    act=act[::-1]; bill=np.zeros(201); late=np.zeros(201); f=np.ones((1,201))
    for n in range(N+1):
        g,s=act[n]; stop=~g; loss=np.where(s[:,None],np.maximum(-D,0),np.maximum(D,0))/c
        bill+=(f*stop[:,None]*(loss+n)).sum(0)
        f=f*g[:,None]
        if n==200: late=f.sum(0)
        if n==N or f.sum()==0: break
        nf=np.zeros((n+2,201)); nf[1:]+=f*J.PW; nf[:-1]+=f*(1-J.PW); f=nf
    return bill,late
def job(a): return J.costs(a,c)
if __name__=='__main__':
    t0=time.time(); d,t,f,text,R=J.load('deciding'); F=np.unique(f); idx=np.round(d*100).astype(int)+100
    w=np.zeros(len(d)); 
    for g in F: w[f==g]=1/(f==g).sum()
    pool=J.spread(idx[:,1],w); t1=time.time(); A=J.costs(pool,c); t2=time.time(); B,late=mine(pool,c); print('his vs mine, max difference',np.abs(A-B).max().round(6),'time his',round(t2-t1,3)); 
    pt=J.spread(idx[:,1][:300],np.ones(300)); print('second belief',np.abs(J.costs(pt,c)-mine(pt,c)[0]).max().round(6))
    print('chance of more than 200 tries (only 200 places exist) at |d|=0,.02,.05,.1',late[[100,102,105,110]].round(3),'mean over files',late[idx[:,1]].mean().round(4))
    P=Pool(6); W=[f==g for g in F]
    def share(bills): return np.array([np.mean([bills[k][j] for k in W[0:0]]) for j in range(6)])
    def km(b): return np.array([b[g].mean(0) for g in W]).mean(0)
    raw=lambda i,w: np.bincount(i,w,201)/w.sum()
    ex=np.array(P.map(job,[np.where(np.isclose(np.abs(D),x),1.,0)/(1 if x==0 else 2) for x in D[100:]],4)); 
    out={}
    bel=[]; key=[]
    for j in range(6):
        i=idx[:,j]
        for g in F: k=f!=g; key.append(('registered rival',j,g)); bel.append(J.spread(i[k],w[k]))
        key.append(('rival knows the true mix of all 15 kinds, smoothed',j,None)); bel.append(J.spread(i,w))
        key.append(('rival knows it exactly (best possible)',j,None)); bel.append(raw(i,w))
        for g in F: k=f==g; key.append(('rival knows own kind mix, smoothed',j,g)); bel.append(J.spread(i[k],w[k])); 
        for g in F: k=f==g; key.append(('own kind, side only by majority: pool folded by side share',j,g)); s=(d[k,j]>0).mean(); q=J.spread(i[~k],w[~k]); u=q+q[::-1]; bel.append(u*np.where(D>0,s,np.where(D<0,1-s,.5)).clip(.02,.98)/ (u*np.where(D>0,s,np.where(D<0,1-s,.5)).clip(.02,.98)).sum())
        # |d| known exactly plus side as in full mix / as in kind
    res=np.array(P.map(job,bel,4))
    for (n,j,g),r in zip(key,res):
        b=out.setdefault(n,np.zeros(d.shape)); k=np.ones(len(d),bool) if g is None else f==g; b[k,j]=r[idx[k,j]]
    out['size exactly, side 50:50 (registered)']=ex[np.abs(idx-100),idx]
    # exact |d| with side odds from the mix (all) and from the kind
    S=[];K2=[]
    for j in range(6):
        q=J.spread(idx[:,j],w)
        for a in range(101): p=np.zeros(201); p[100+a]=q[100+a]; p[100-a]=q[100-a]; S.append(p/p.sum()); K2.append((j,None,a))
    rs=np.array(P.map(job,S,8)); b=np.zeros(d.shape)
    for (j,_,a),r in zip(K2,rs): k=np.abs(idx[:,j]-100)==a; b[k,j]=r[idx[k,j]]
    out['size exactly, side odds of the true mix']=b
    S=[];K2=[]
    for j in range(6):
        for g in F:
            q=J.spread(idx[f==g,j],np.ones((f==g).sum()))
            for a in np.unique(np.abs(idx[f==g,j]-100)): p=np.zeros(201); p[100+a]=q[100+a]; p[100-a]=q[100-a]; S.append(p/p.sum()); K2.append((j,g,a))
    rs=np.array(P.map(job,S,8)); b=np.zeros(d.shape)
    for (j,g,a),r in zip(K2,rs): k=(np.abs(idx[:,j]-100)==a)&(f==g); b[k,j]=r[idx[k,j]]
    out['size exactly, side odds of own kind']=b
    base=km(out['registered rival'])
    print('bills in tries per race; share saved against registered rival')
    for n,b in out.items(): print(f'{n:62s}',km(b).round(1),'mean share',(100*(1-km(b)/base).mean()).round(1))
    def vs(a,b): return (100*(1-km(out[a])/km(out[b]))).mean().round(1)
    e='size exactly, side 50:50 (registered)'
    print('size exact vs true-mix rival',vs('size exactly, side odds of the true mix','rival knows the true mix of all 15 kinds, smoothed'),'| 50:50 version',vs(e,'rival knows the true mix of all 15 kinds, smoothed'),'| 50:50 vs best possible rival',vs(e,'rival knows it exactly (best possible)'))
    print('size exact vs kind-knowing rival',vs('size exactly, side odds of own kind','rival knows own kind mix, smoothed'))
    print(round(time.time()-t0),'s')
