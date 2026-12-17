"""Own check of three review claims. Exploratory."""
import sys, json, itertools, numpy as np, torch
from experiments import x4_src as S, x2_groups as G, x2_run as X, x4b_run as B
torch.set_num_threads(1); N=48; I=np.arange(N); x,y=np.divmod(np.arange(N*N),N)
# 1. encode residue k as the wheel state k/48 through each body's own sensors, with separate maps per slot
add=np.add.outer(I,I)%N; g=np.random.default_rng(5401+77); p1=g.permutation(N); p2=g.permutation(N); p3=g.permutation(N); iso=X.isotope(add,np.random.default_rng(5401+77),False); inv=np.argsort
assert (iso==p3[add[p1][:,p2]]).all()
maps=dict(add=(I,I,I),neg=(I,I,-I%N),sub=(I,-I%N,I),isotope=(p1,p2,inv(p3)))   # residue carried by each row, column, answer
T=dict(add=add,neg=-add%N,sub=np.subtract.outer(I,I)%N,isotope=iso)
def logits(m,A,Bb,C):
    h=torch.stack([A[x],Bb[y],m.eq.expand(N*N,-1)],1)+m.pos; h=h+m.attn(h,h,h,need_weights=False)[0]; h=h+m.mlp(h); return h[:,2]@C.T
for s in range(5100,5108):
    q=S.train(S.ROTOR,s,2000,stop=.98); m=G.Net(N); m.load_state_dict(torch.load(f'results/X4b/main/body_sum_{s}.pt'))
    same=all(torch.equal(a,b) for a,b in zip(m.body_parameters(),q.net.body_parameters()))
    with torch.no_grad():
        E=q.table(torch.tensor(I/48,dtype=torch.float32))
        sep={t:float((logits(m,*[E[torch.tensor(k)] for k in maps[t]]).argmax(1).numpy()==T[t].ravel()).mean()) for t in T}; tied={t:float((logits(m,E,E,E).argmax(1).numpy()==T[t].ravel()).mean()) for t in T}
    print(s,'retrained body equal',same,'separate',{k:round(v,3) for k,v in sep.items()},'shared',{k:round(v,3) for k,v in tied.items()})
# 2. early validation in X4a on Z2xZ24
r=[json.loads(l) for l in open('results/X4a/main/run.jsonl')]; r=[q for q in r if q['kind']=='fit']; print('X4a max early validation, rotor bodies',{t:round(max(max(v for k,v in q['curve'] if k<=500) for q in r if q['arm']=='rotor' and q['table']==t),3) for t in {q['table'] for q in r}})
# 3. symmetry rule on the known entries: not symmetric -> sub; else test mirror in (column, answer)
hit=0; n=0
for t,s in B.TARGETS[:6]:
    U=B.table(t,s); f,val,te,un=__import__('experiments.x4a_run',fromlist=['parts']).parts(s); kn={(a//N,a%N):U.flat[a] for a in np.r_[f,val]}
    sym=[kn[a,b]==kn[b,a] for a,b in kn if a<b and (b,a) in kn]; swap=[kn[a,c]==b for (a,b),c in kn.items() if (a,c) in kn and c!=b]
    g='diff' if np.mean(sym)<.5 else 'neg' if np.mean(swap)>.5 else 'sum'; print(t,s,'symmetric share %.2f swap share %.2f ->'%(np.mean(sym),np.mean(swap)),g); hit+=g==B.OWN[t]; n+=1
print('symmetry rule right',hit,'of',n)
D=[json.loads(l) for l in open('results/X4b/main/run.jsonl')]; D={(q['law'],q['i'],q['table'],q['target'],q['start']):q for q in D if q['kind']=='fit'}
o=np.mean([max((D[l,i,t,s,j] for i in c for j in range(3)),key=B.early)['unmirrored'] for t,l in B.OWN.items() for s in B.TS for c in itertools.combinations(range(8),3)]); print('oracle over all triples',round(float(o),3))
