import sys; sys.path.insert(0,sys.argv[1]); from rv import *
from scipy.optimize import milp,LinearConstraint,Bounds
TH=(np.arange(64)+.5)/64
def dgrid(X,l):
    I,J=pairs(len(X));e=np.zeros(len(I))
    for t in TH:C=costs(X,l,t);e=np.maximum(e,np.maximum(C[I],C[J]).min(1))
    return e
for how in ('exact t','their 64 thresholds'):
  print('==',how)
  for n,g in ((3,3),(3,5),(4,3),(4,5),(5,4)):
    G=grid(n,g);X=G/(g-1);l=np.ones(n);d=dpairs(X,l,np.arange(g)/(g-1)) if how[0]=='e' else dgrid(X,l);I,J=pairs(len(G))
    s,c=codes(G,g);u,inv=np.unique(c,return_inverse=True);W=np.zeros(len(u));np.maximum.at(W,inv,d);P=np.zeros((len(u),n),int);P[inv]=s
    self_=(P<g).all(1); nk=[0,0]; kept=np.zeros(len(u),bool)
    for i in range(len(u)):
        star=P[i]==g; h=((P==P[i])|star).all(1)&(W>=W[i]-1e-12); h[i]=False
        kept[i]=not h.any()
    # every transcript of two reads: consistent rows
    tr=[];
    for a,b in itertools.combinations(range(n),2):
        for y in sorted({(x[a],x[b]) for x in G}): tr.append((P[:,a]==y[0])&(P[:,b]==y[1]))
    tr=np.array(tr); leaf=np.array([W[m].max() for m in tr])
    need=int((leaf>1e-12).sum())
    # least number of rows that reproduces every leaf loss: hitting set over argmax sets
    A=np.array([m&(W>=v-1e-12) for m,v in zip(tr,leaf) if v>1e-12]).astype(float)
    m=milp(np.ones(len(u)),constraints=LinearConstraint(A,1),integrality=np.ones(len(u)),bounds=Bounds(0,1))
    pos=(W>1e-12)
    pi=[(P<g).sum(1)>=2]
    # value of the game and rows above it
    line=f'n={n} g={g}: pairs {len(I)}, rows {len(u)}, of which single worlds {int(self_.sum())}, weight 0 {int((~pos).sum())}; undroppable by domination {int(kept.sum())}, of these single worlds {int((kept&self_).sum())}, with positive weight {int((kept&pos).sum())}; transcripts {len(tr)}, with positive loss {need}; fewest rows giving every two-read leaf loss {int(round(m.fun))} (status {m.status})'
    if n<=4:
        POL=policies(n,g);S=surv(G,g,POL);L=(S*d).max(1);V=L.min();opt=L<=V+1e-12;ab=kept&(W>V+1e-9)
        line+=f'; V={V:.4f}, optimal policies {int(opt.sum())} of {len(POL)}, undominated rows above V {int(ab.sum())}'
        hv=(~(S&(d>V+1e-9)).any(1)); assert (hv==opt).all()
        rows_above=np.flatnonzero(ab); Sr=np.array([[S[k][c==u[i]].any() for i in rows_above] for k in range(len(POL))]); assert ((~Sr.any(1))==opt).all()
        # smallest set of rows above V whose separation characterises the optimal policies
        bad=Sr[~opt].astype(float); m2=milp(np.ones(len(rows_above)),constraints=LinearConstraint(np.unique(bad,axis=0),1),integrality=np.ones(len(rows_above)),bounds=Bounds(0,1)); line+=f', fewest of them that fix the optimal set {int(round(m2.fun))}'
    # table size against leaves at all budgets
    tot=sum(len({tuple(x[list(z)]) for x in G}) for k in range(n+1) for z in itertools.combinations(range(n),k)); line+=f'; transcripts at all budgets together {tot}'
    print(line,flush=True)
