"""Own check of the code X10 shares with R2: (1) batched rule evaluation against a plain Python evaluator; (2) on 20,000 fresh pairs,
the real maximum agreement between training rules and every new or blind rule; (3) constant or tied rules in the pool."""
import sys, numpy as np, torch
sys.path.insert(0,'experiments/x10'); import x10 as E
A=E.A; b=E.blind(); rng=np.random.default_rng(555); a,c=E.X(rng,20000),E.X(rng,20000)
def leaf(x,i): return x[:,i] if i<3 else 1-x[:,i-3]
def o(p,q,k): q=np.where(np.abs(q)<1e-3,1e-3,q) if k==3 else q; return p if k==-1 else p+q if k==0 else p-q if k==1 else p*q if k==2 else p/q
def plain(i,x): f=A.FORMS[i]; s=lambda j:(lambda t:o(leaf(x,t[0]),leaf(x,t[2]),t[1]))(A.SUB[j]); return o(s(f[0]),s(f[2]),f[1])
for seed in (0,1,2):
    ids,fam,new,_=E.rules(seed,b.RULES); fa,fc=E.kmany(ids,a),E.kmany(ids,c); S=fa<fc
    d=np.mean([np.mean((plain(int(i),a)<plain(int(i),c))!=S[:,k]) for k,i in enumerate(ids[:60])]); tie=np.mean(fa==fc,0)
    H=np.stack([k(a)<k(c) for k in [*b.RULES.values(),*new]],1); ag=((S*2.-1).T@(H*2.-1))/20000; m=np.abs(ag).max(0)/2+.5
    print('seed',seed,'rules',len(ids),'| disagreement with plain evaluator',round(d,5),'| most tied rule',tie.max().round(4),'| max agreement of a training rule with: blind',m[:10].round(3),'new',m[10:].round(3))
