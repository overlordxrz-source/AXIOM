"""Switches the listed influences could hide: simple derived ones, whole numbers, field. Learned on the practice half, judged on the other."""
import numpy as np; from mine import *
Z=np.load('results/SWITCH2/data2.npz'); L=lambda a:np.log2(np.maximum(a,1e-9))
def derived(p,X,nm,fl):
    g={n:X[:,i] for i,n in enumerate(nm)}; o={}
    whole=[n for n in nm if np.allclose(X[:,nm.index(n)],np.round(X[:,nm.index(n)]))]
    for n in whole: a=g[n]; l=L(a); o['up to 2^k:'+n]=np.ceil(l)-l; o['log step:'+n]=np.ceil(l); o['even:'+n]=a%2; o['mod4:'+n]=a%4
    for i,a in enumerate(nm):
        for b in nm[i+1:]:
            o[f'{a}*{b}']=g[a]*g[b]; o[f'{a}/{b}']=g[a]/np.maximum(g[b],1e-9); 
            if p in('three tables','long numbers'): o[f'min({a},{b})']=np.minimum(g[a],g[b]); o[f'max({a},{b})']=np.maximum(g[a],g[b])
    if p=='powers': o['number of ones']=g['ones']*8*g['n']; o['nonzero bytes']=g['not_zero']*g['n']
    if p=='long numbers':
        lo,hi=np.minimum(g['a'],g['b']),np.maximum(g['a'],g['b']); o['pieces of shorter in longer']=np.floor(hi/lo); o['rest']=hi%lo; h=np.ceil(hi/2); o['shorter over half longer']=lo-h; q=hi.copy()
        for _ in range(8): q=np.where(q>8,np.ceil(q/2),q)
        o['leaf size longer']=q; q=lo.copy()
        for _ in range(8): q=np.where(q>8,np.ceil(q/2),q)
        o['leaf size shorter']=q
    o['text?']=(fl=='text')*1.; o['binary?']=(fl=='binary')*1.
    return np.column_stack(list(o.values())),list(o)
for p in dict.fromkeys(k.split('|')[0] for k in Z.files):
    if p=='first repeat': continue
    for w in(0,1):
        X,c,f,h,nm,fl=load(Z,p,w); Y,ny=derived(p,X,nm,fl)
        for k in(8,32):
            o=judge(Y,c,f,h,ny,k=k,B=300); show(f'{p} {"AB"[w]} derived, {k} slices',o)
        # every influence alone, listed and derived: best at the tie on the unseen half (max of many: a lead only)
        ok=(abs(c[:,0]-c[:,1])>10); d=L(c[:,1])-L(c[:,0]); A=np.column_stack([X,Y]); na=nm+ny; res=[]
        tr=ok&h&(abs(d)<=.025); te=ok&~h&(abs(d)<=.025); te2=ok&~h&(abs(d)>.025)&(abs(d)<=.1); tr2=ok&h&(abs(d)<=.1)
        if tr.sum()<100: continue
        for j in range(A.shape[1]):
            g1=slices(A[tr,j],np.sign(d[tr]),wt(np.sign(d[tr])),32); g2=slices(A[tr2,j],np.sign(d[tr2]),wt(np.sign(d[tr2])),32); r=[]
            for g,m in((g1,te),(g2,te2)):
                a=g(A[m,j]); s=np.sign(d[m]); r+=[kn(a,s),*( (s[a==v]==v).mean() if (a==v).any() else 0 for v in(1,-1))]
            res.append((r[0],na[j],r))
        res.sort(key=lambda z:-z[0]); print('     each alone, 32 slices: '+'; '.join(f'{n} K {r[0]:.2f}/{r[3]:.2f} calls {r[1]:.2f} {r[2]:.2f} / {r[4]:.2f} {r[5]:.2f}' for _,n,r in res[:4]),flush=True)
