import sys, os, numpy as np, torch
sys.dont_write_bytecode=True; os.environ['X16_OUT']='/dev/null/none'
os.chdir('/Users/overlord/Projects/AXIOM'); sys.path.insert(0,'experiments/x16'); from g0 import Face, WORLD, fam, pairs, phi, E
torch.set_num_threads(1); FA=fam('x14'); KS=(1,2,3,4,5,6,7,8,10,12,16,24,32)
def net(seed,m): q=torch.load(f'results/X14/net/{seed}_{m}.pt'); n=E.Phi(); n.load_state_dict(q); return n.eval()
def d2(A,B): return ((A[:,None]-B[None])**2).sum(-1)
def pct(A,B): D=d2(A,B); t=np.diag(D)[:,None]; o=~np.eye(len(D),dtype=bool); return 100*np.mean([((D[i]>t[i])&o[i]).sum()+.5*((D[i]==t[i])&o[i]).sum() for i in range(len(D))])/(len(D)-1)
def ridge(X,Y,Q):   # own rival: Gaussian kernel, median width, penalty by closed-form leave-one-out, mean removed
    m=Y.mean(0); D=d2(X,X); s=np.median(D[np.triu_indices(len(X),1)])+1e-9 if len(X)>1 else 1.; best=None
    for w in (.5,1,2,4):
        K=np.exp(-D/(w*s))
        for l in (1e-3,1e-2,1e-1,1.):
            G=np.linalg.inv(K+l*np.eye(len(X))); a=G@(Y-m); e=((a/np.diag(G)[:,None])**2).mean()
            if best is None or e<best[0]: best=(e,w,a)
    return np.exp(-d2(Q,X)/(best[1]*s))@best[2]+m
def level(cur,v):
    c=np.array(cur); j=next((i for i in range(len(KS)) if c[i]>=v),None)
    if j is None: return float('inf')
    if j==0: return KS[0]
    a,b=np.log2(KS[j-1]),np.log2(KS[j]); return 2**(a+(b-a)*(v-c[j-1])/(c[j]-c[j-1]))
for pop in ('practised','changed'):
    rows=[]
    for seed in range(6):
        torch.manual_seed(9000+seed); nets={'true':net(seed,'true'),'none':E.Phi().eval()}; r=np.random.default_rng([555,seed]); acc={k:[] for k in (*KS,'true','none')}
        for i,(a,b) in enumerate(pairs(FA,30,r)):
            G=WORLD['asym' if pop=='practised' else f'new{(i+seed)%6}']; I,J=Face(FA[a],r),Face(FA[b],r); u,v,x,l=G(r,128),G(r,128),G(r,64),G(r,32); sI,sJ=I.stat(u),J.stat(v)
            for m in nets: acc[m].append(pct(phi(nets[m],I.z(x,sI),I.z(u[:64],sI)),phi(nets[m],J.z(x,sJ),J.z(v[:64],sJ))))
            for k in KS: acc[k].append(pct(ridge(I.z(l[:k],sI),J.z(l[:k],sJ),I.z(x,sI)),J.z(x,sJ)))
        M={k:np.mean(v) for k,v in acc.items()}; cur=[M[k] for k in KS]; rows.append((M['true'],M['none'],M[8],M[32],level(cur,M['true']),level(cur,M['none'])))
        print(pop,seed,'true %.1f none %.1f | regression 8 pairs %.1f, 32 pairs %.1f | true worth %.1f pairs, none worth %.1f'%rows[-1],flush=True)
    R=np.array(rows); print(pop,'MEAN true %.1f none %.1f reg8 %.1f reg32 %.1f worth true %.1f none %.1f difference %.1f'%(*R.mean(0),(R[:,4]-R[:,5]).mean()))
