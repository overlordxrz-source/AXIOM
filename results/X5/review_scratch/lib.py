"""Reviewer's own recount library: own forward pass, own tables, splits, snapping helpers."""
import json, math, numpy as np, torch
from experiments import x4_src as S, x5_pilot as P
torch.set_num_threads(1); N=48; I=np.arange(N); D='results/X5/main/'
rows=[json.loads(l) for i in (0,1) for l in open(f'{D}run{i}.jsonl')]
fits=[r for r in rows if r['kind']=='fit']; ctl=[r for r in rows if r['kind']=='control']; bodies=[r for r in rows if r['kind']=='body']
SYM={}
for i in (0,1): SYM.update({k:v for k,v in np.load(f'{D}symbols{i}.npz').items()})
key=lambda r:f"{r['body']}_{r['table']}_{r['target']}_{r['rel']}_{r['comp']}_{r['start']}"
PLACE=dict(add='none',sub='y',neg='z')
LAW=dict(add=lambda a,b:(a+b)%N,sub=lambda a,b:(a-b)%N,neg=lambda a,b:(-a-b)%N)
def perm(t,s): return np.random.default_rng(s*10+dict(add=0,neg=1,sub=2,isotope=3)[t]).permutation(N)
def apply_perm(raw,p):
    T=np.empty((N,N),int)
    for a in range(N):
        for b in range(N): T[p[a],p[b]]=p[raw[a,b]]
    return T
def raw_false(t):
    if t=='Z2xZ24': return np.array([[((a//24+b//24)%2)*24+(a%24+b%24)%24 for b in I] for a in I])
    if t=='D24':   # i + 24 j, (i,j)(i',j')=(i+(-1)^j i', j+j')
        return np.array([[((a%24+(1 if a<24 else -1)*(b%24))%24)+24*((a//24+b//24)%2) for b in I] for a in I])
def table(t,s):
    if t in LAW: return apply_perm(LAW[t](I[:,None],I),perm(t,s))
    if t=='isotope':
        g=np.random.default_rng(s+77); a=g.permutation(N); b=g.permutation(N); c=g.permutation(N); return apply_perm(c[(a[:,None]+b)%N],perm(t,s))
    i=dict(Z2xZ24=1,D24=3)[t]; return apply_perm(raw_false(t),np.random.default_rng(s*10+i).permutation(N))
def split(s):
    i=np.random.default_rng(s+1).permutation(N*N)[:921]; giv=np.zeros((N,N),bool); giv.flat[i]=1; v=np.zeros((N,N),bool); v.flat[i[:307]]=1; return giv,v,~giv&~giv.T
_b={}
def body(b,kind='rotor'):
    if b not in _b:
        q=S.Source(S.MID if kind=='mid' else S.ROTOR,b); q.load_state_dict(torch.load(f'{D}source_{b}.pt'))
        for p in q.parameters(): p.requires_grad_(False)
        with torch.enable_grad(): _b[b]=(q,{n:P.relation(q,n,'mlp',b) for n in ('back','half')})
    return _b[b]
def forward(q,A,B,C):
    """own one-layer transformer read-out: logits for all 48x48 pairs from slot codes A,B and answer codes C"""
    n=q.net; d=128; H=4; x=torch.arange(N).repeat_interleave(N); y=torch.arange(N).repeat(N)
    h=torch.stack([A[x],B[y],n.eq.expand(N*N,d)],1)+n.pos; a=n.attn; Q,K,V=(h@a.in_proj_weight.T+a.in_proj_bias).split(d,-1)
    f=lambda t:t.reshape(N*N,3,H,d//H).transpose(1,2)
    w=torch.softmax(f(Q)@f(K).transpose(-1,-2)/math.sqrt(d//H),-1); o=(w@f(V)).transpose(1,2).reshape(N*N,3,d)
    h=h+o@a.out_proj.weight.T+a.out_proj.bias; z=h[:,2]; z=z+torch.relu(z@n.mlp[0].weight.T+n.mlp[0].bias)@n.mlp[2].weight.T+n.mlp[2].bias
    return z@C.T
def answers(q,R,place,E):
    E=torch.as_tensor(E); RE=R(E) if place!='none' else E
    return forward(q,E,RE if place=='y' else E,RE if place=='z' else E).argmax(1).numpy().reshape(N,N)
