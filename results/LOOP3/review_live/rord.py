import sys, numpy as np
z=np.load(sys.argv[1]); AR=z['arms'].tolist(); DR=z['dr'].tolist(); sc=z['sc']; f=z['f']; u,k=np.unique(f,return_inverse=True); I=np.random.default_rng(1).integers(0,len(u),(4000,len(u)))
W={(d,a):z[f'{d}|{a}'].astype(float) for d in DR for a in AR}; T={d:z[f't{d}'] for d in DR}
for a in AR: print(f'{a:22s} thirds '+' '.join(f'{100*np.mean([W[d,a][sc&(T[d]==t)].mean() for d in DR]):5.1f}' for t in range(3))+f'   all {np.mean([W[d,a][sc].sum() for d in DR]):.0f}   proofs consultable, last third {np.mean([z[f"v{d}|{a}"][sc&(T[d]==2)].mean() for d in DR]):.0f}')
def d(a,b,t=2,drop=0,quiet=False):
    e=np.mean([(W[r,a]-W[r,b])*(sc&(T[r]==t)) for r in DR],0); m=np.mean([(sc&(T[r]==t))*1. for r in DR],0); E,Q=np.bincount(k,e,len(u)),np.bincount(k,m,len(u))
    if drop: o=np.argsort(-E)[:drop]; E,Q=E.copy(),Q.copy(); E[o]=0; Q[o]=0
    v=E[I].sum(1)/np.maximum(Q[I].sum(1),1e-9)*100; lo,hi=np.percentile(v,[2.5,97.5]); return f'{E.sum()/Q.sum()*100:+.1f} [{lo:+.1f}, {hi:+.1f}]'
def growth(a,b):   # lead in the last third minus lead in the first
    e=np.mean([(W[r,a]-W[r,b])*sc*((T[r]==2)*1.-(T[r]==0)) for r in DR],0); q=np.mean([(sc&(T[r]==2))*1. for r in DR],0); E,Q=np.bincount(k,e,len(u)),np.bincount(k,q,len(u)); v=E[I].sum(1)/np.maximum(Q[I].sum(1),1e-9)*100; lo,hi=np.percentile(v,[2.5,97.5]); return f'{E.sum()/Q.sum()*100:+.1f} [{lo:+.1f}, {hi:+.1f}]'
if __name__=='__main__':
    for p in sys.argv[2].split(','):
        a,b=p.split('~'); print(f'{a} - {b}: last third {d(a,b)}; without its 1, 3, 5 best files {d(a,b,drop=1)} {d(a,b,drop=3)} {d(a,b,drop=5)}; growth last-first {growth(a,b)}')
