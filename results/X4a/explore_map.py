"""Post hoc, exploratory. Refit rotor and Z48 bodies on Z48 targets and ask where each token was placed. Final-step embeddings.
Undo the relabelling, then take the Fourier shares of the embeddings over the true residue 0..47."""
import json, sys, numpy as np, torch
from experiments import x4a_run as A, x2_groups as G, x2_run as X, x3_run as X3
torch.set_num_threads(1); L={(r['arm'],r['body'],r['target']):r for r in map(json.loads,open('results/X4a/main/run.jsonl')) if r['kind']=='fit' and r['table']=='Z48'}
real=torch.optim.AdamW; box=[]
for arm,bodies in (('rotor',range(4100,4108)),('Z48',(4400,4401)),('mid',(4303,4307))):
    for b in bodies:
        m=G.Net(48); m.load_state_dict(torch.load(f'results/X4a/main/body_{arm}_{b}.pt')); [p.requires_grad_(False) for p in m.parameters()]
        for s in A.TS:
            def cap(ps,**k): box.append(ps[0]); return real(ps,**k)      # keep a handle on the learned embeddings
            torch.optim.AdamW=cap
            try: r,_=A.align(m,X.tables(s)['Z48'],s)
            finally: torch.optim.AdamW=real
            perm=np.random.default_rng(s*10).permutation(48); E=box[-1].detach().double().numpy()[perm]; E=E-E.mean(0); o=X3.readout(E); sh=np.array(o['shares']); top=np.argsort(-sh)[:3]
            null=X3.readout(E[np.random.default_rng(1).permutation(48)])['shares']
            print(arm,b,s,'unm %.3f replay %s | top freqs %s | shuffled top share %.2f'%(r['unmirrored'],r['unmirrored']==L[arm,b,s]['unmirrored'],[(int(k)+1,round(float(sh[k]),2)) for k in top],max(null)),flush=True)
