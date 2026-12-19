"""Own check of REVIEW_X9_R2: renamed copies of test rules, Weitzman/rework inside the grammar, distinct orderings, 64-rule comparison."""
import sys, json, glob, numpy as np, torch
sys.path.insert(0,'experiments/x9'); import amortise as A, repr_pilot as P
rng=np.random.default_rng(77); a,b=A.items(rng,4000),A.items(rng,4000); S=A.allsign(a,b)
for n,k in (('weitzman',P.HELD['weitzman']),('rework',P.HELD['rework'])): m=(S==torch.tensor(k(a.numpy().astype(float))<k(b.numpy().astype(float)))).float().mean(1); print(n,'best agreement with a grammar form',float(torch.maximum(m,1-m).max()))
for seed in (0,1,2):
    test,tr,ok=A.universe(seed); T=S[tr[:16384]].float()*2-1; hit=torch.zeros(len(test),dtype=torch.bool)
    for q in P.QS[1:]: hit|=((T@(A.allsign(a[:,q],b[:,q])[test].float()*2-1).T/4000).abs().max(0).values>.9995)
    same=(T@(S[test].float()*2-1).T/4000).abs().max(0).values/2+.5; print('seed',seed,'test rules with a renamed copy in training',int(hit.sum()),'of',len(test),'| closest same-order neighbour, max',round(float(same.max()),4),'| distinct orderings among 16,384:',len(np.unique(np.packbits(S[tr[:16384]].numpy(),axis=1),axis=0)))
D=[json.loads(l) for f in sorted(glob.glob('results/X9/amortise_[0-9].jsonl')) for l in open(f)]; D=[r for r in D if r['kind']=='grammar' and r['c']==16]
for K in (64,1024,16384): print('network - vote over the same',K,'rules:',[round(100*np.mean([r['res'][f'amort{K}']-r['res'][f'pool{K}'] for r in D if r['seed']==s]),2) for s in range(3)])
