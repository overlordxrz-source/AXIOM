"""X5 recount, written before any X5 score was read. Rebuilds bodies, sensors, relations, tables and splits; re-answers every fit from saved symbols; rescores separately.
python results/X5/audit.py FOLDER SHARDS"""
import sys, json, itertools, numpy as np, torch
from experiments import x2_groups as G, x2_run as X, x4_src as S, x5_pilot as P
torch.set_num_threads(1); D=sys.argv[1]; sh=range(int(sys.argv[2])); N=48; I=np.arange(N); x,y=np.divmod(np.arange(N*N),N); tx,ty=torch.tensor(x),torch.tensor(y)
R=[json.loads(l) for i in sh for l in open(f'{D}/run{i}.jsonl')]; Z={k:v for i in sh for k,v in np.load(f'{D}/symbols{i}.npz').items()}; F=[r for r in R if r['kind'] in ('fit','control')]
RAW=dict(add=np.add.outer(I,I)%N,neg=-np.add.outer(I,I)%N,sub=np.subtract.outer(I,I)%N); AT=dict(none=None,y=1,z=2); OK=dict(add='none',sub='y',neg='z')
def tab(t,s):
    if t in ('D24','Z2xZ24'): return X.tables(s)[t]
    raw=RAW[t] if t in RAW else X.isotope(RAW['add'],np.random.default_rng(s+77),False); p=np.random.default_rng(s*10+['add','neg','sub','isotope'].index(t)).permutation(N); T=np.zeros((N,N),int); T[np.ix_(p,p)]=p[raw]; return T
def split(s): i=np.random.default_rng(s+1).permutation(N*N)[:int(.4*N*N)]; g=np.zeros(N*N,bool); g[i]=True; g=g.reshape(N,N); v=np.zeros(N*N,bool); v[i[:len(i)//3]]=True; return v.reshape(N,N),~g&~g.T
made={}
def body(b,src):
    if b not in made:
        q=S.Source(S.MID if src=='mid' else S.ROTOR,b); q.load_state_dict(torch.load(f'{D}/source_{b}.pt')); [p.requires_grad_(False) for p in q.parameters()]
        made[b]=(q,{n:P.relation(q,n,'mlp',b)[0] for n in ('back','half')})
    return made[b]
def answer(q,rel,c,E):
    n=q.net; s=[E,E,E]
    if AT[c] is not None: s[AT[c]]=rel(E)
    h=torch.stack([s[0][tx],s[1][ty],n.eq.expand(N*N,-1)],1)+n.pos; h=h+n.attn(h,h,h,need_weights=False)[0]; h=h+n.mlp(h); return (h[:,2]@s[2].T).argmax(1).numpy().reshape(N,N)
bad=0; out=[]
for r in F:
    q,rel,dig=body(r['body'],r['source']); k=f"{r['body']}_{r['table']}_{r['target']}_{r['rel']}_{r['comp']}_{r['start']}"; T=tab(r['table'],r['target']); v,u=split(r['target'])
    with torch.no_grad(): a=answer(q,rel[r['rel']],r['comp'],torch.tensor(Z[k+'_E']))==T; b=answer(q,rel[r['rel']],r['comp'],q.table(torch.tensor(Z[k+'_U'])))==T
    got=(a[v].mean(),a[u].mean(),b[v].mean(),b[u].mean()); log=(r['val'],r['unmirrored'],r['polished']['val'],r['polished']['unmirrored']); bad+=max(abs(p-q) for p,q in zip(got,log))>1e-6; out.append((r,got))
from experiments import x5_run as XR                                      # the logged digest covers an unused random symbol table, so it can only be matched by retraining
dif=0
for r in R:
    if r['kind']=='body' and r['body'] in made: q,m,_,o=XR.make(r['body'],5000 if len(sh)>1 else 20,r['source']); dif+=o['digest']!=r['digest'] or not all(torch.equal(a,b) for a,b in zip(q.net.body_parameters(),made[r['body']][0].net.body_parameters()))
print('fits',len(F),'mismatches with log',bad,'| retrained bodies that differ from log or saved weights',dif,'of',len(made))
if len(sh)<2: sys.exit()
cells={}
for r,g in out:
    if r['kind']=='fit': cells.setdefault((r['rel'],r['table'],r['body'],r['target']),[]).append((g,r))
ch={k:sorted(v,key=lambda t:(-t[0][2],-t[0][0],t[1]['start'],list(AT).index(t[1]['comp'])))[0] for k,v in cells.items()}
for rel,t in (('back','add'),('back','sub'),('back','neg'),('back','D24'),('back','Z2xZ24'),('back','isotope'),('half','sub'),('half','neg')):
    c=[v for k,v in ch.items() if k[:2]==(rel,t)]; acc=[v for v in c if v[0][2]>=.95]
    print(f"{rel} {t}: cells {len(c)}, accepted {len(acc)}, accepted and exact {sum(v[0][3]==1 for v in acc)}, accepted with right slot {sum(v[1]['comp']==OK.get(t) for v in acc)}, best polished validation {max(v[0][2] for v in c):.3f}, mean polished accuracy {np.mean([v[0][3] for v in c]):.3f}")
for c in ('untrained','mid'):
    g=[g for r,g in out if r['kind']=='control' and r['source']==c]; print('control',c,len(g),'best free validation %.3f, best polished %.3f'%(max(q[0] for q in g),max(q[2] for q in g)))
bs=sorted({k[2] for k in cells}); ts=sorted({k[3] for k in cells})
for t in ('sub','neg'):
    m={rel:np.array([np.mean([max((w for w in cells[rel,t,b,s] if w[1]['comp']==OK[t]),key=lambda w:(w[0][0],-w[1]['start']))[0][1] for s in ts]) for b in bs]) for rel in ('back','half')}
    v=np.r_[m['back'],m['half']]; p=np.mean([v[list(c)].sum()>=m['back'].sum()-1e-12 for c in itertools.combinations(range(len(v)),len(bs))]); print(t,'free: undo %.3f half %.3f p %.2g'%(m['back'].mean(),m['half'].mean(),p))
print('post hoc, per start at the right slot: accepted', {t:'%d of %d'%(sum(w[0][2]>=.95 for k,c in cells.items() if k[:2]==('back',t) for w in c if w[1]['comp']==OK[t]),sum(w[1]['comp']==OK[t] for k,c in cells.items() if k[:2]==('back',t) for w in c)) for t in OK})
fr=[(w[0][0],w[0][2]) for k,c in cells.items() if k[0]=='back' and k[1] in OK for w in c if w[1]['comp']==OK[k[1]]]; print('post hoc, polished to >= .95 by free validation band:',{f'{lo:.2f}-{hi:.2f}':'%d of %d'%(sum(b>=.95 for a,b in fr if lo<=a<hi),sum(lo<=a<hi for a,b in fr)) for lo,hi in ((0,.3),(.3,.5),(.5,.7),(.7,.9),(.9,1.01))})
