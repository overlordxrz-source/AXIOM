"""Points 2, 3, 5: jargon in the first sentence, papers that really use the method, cheap signs. Lists written before looking at any count."""
from core import *; import re
J={"dynamic programming":r"bellman|hamilton[- ]jacobi|\bHJB|optimal control|markov decision|optimal stopping|value function|optimal polic|stochastic control|reinforcement learning|shortest path|sequential decision",
"renormalization":r"renormali|critical exponent|universality class|fixed point",
"message passing":r"message|belief|factor graph|graphical model|graph neural|\bGNN|LDPC|low[- ]density parity|decoding|decoder|cavity|bethe",
"simulated annealing":r"anneal|metaheuristic|global optimi|combinatorial optimi|heuristic|ising machine",
"Monte Carlo chain":r"monte[- ]carlo|bayesian|posterior|markov chain|sampler|sampling from|langevin|metropolis|gibbs",
"variational inference":r"variational|bayesian|posterior|\bVAE|autoencoder|latent variable|evidence lower",
"mean field":r"mean[- ]field|mckean|vlasov|interacting (particle|agent)s?|large (number|population) of|propagation of chaos",
"linear programming":r"linear program|\bLPs?\b|simplex|integer program|linear optimi|polytope|polyhedr|linear constraint|linear inequalit|approximation algorithm|integrality|optimi[sz]ation problem|programming",
"semidefinite programming":r"semi-?definite|\bSDPs?\b|sum[- ]of[- ]squares|convex (optimi|relax|program)|linear matrix inequalit|\bLMIs?\b|relaxation|quadratic(ally)?[- ](constrained|program)|programming",
"Kalman filter":r"kalman|filtering|\bfilters?\b|state[- ]estimat|state[- ]space|observer|data assimilation|tracking|sensor fusion",
"EM algorithm":r"\bEM\b|expectation|maximum[- ]likelihood|mixture|latent|missing data|hidden markov|incomplete data",
"Gaussian process":r"gaussian process|kriging|bayesian optimi|surrogate|emulator|nonparametric|kernel|random field",
"principal components":r"principal|\bPCA\b|singular (value|vector)|\bSVD\b|dimension(ality)?[- ]reduc|low[- ]rank|eigenvector|covariance matri|factor model|matrix (completion|factori)",
"wavelets":r"wavelet|multi-?resolution|multi-?scale|time[- ]frequency|scaling function|refinable|frames?\b|besov|denois|compression",
"Fourier":r"fourier|spectral|spectrum|frequency|frequencies|harmonic|\bFFT|trigonometric|periodic",
"perturbation":r"perturb|expansion|loop\b|next-to-leading|small parameter|coupling constant",
"large deviations":r"deviation|rare event|empirical measure|rate function|fluctuation|tail (probabilit|asymptotic)",
"replica":r"replica|spin glass|disorder",
"optimal transport":r"transport|wasserstein|earth mover|gradient flow|monge|couplings?\b|probability (measure|distribution)s?|distributions|barycent|generative adversarial|\bW?GANs?\b|distributional(ly)? robust",
"random matrices":r"random[- ]matri|eigenvalue|wigner|wishart|\bGUE\b|\bGOE\b|circular law|level spacing|quantum chaos|determinantal|free probability|covariance matri",
"game theory":r"\bgames?\b|nash|equilibri|\bplayers?\b|strategic|incentive|cooperat|mechanism design|competit|selfish|dilemma|auction",
"percolation":r"percolat|random graph|giant component|critical probabilit|cluster|epidemic|phase transition|connectivity",
"genetic algorithm":r"genetic|evolutionary|metaheuristic|swarm|multi-?objective|heuristic|combinatorial optimi|optimi[sz]ation problem|fitness",
"coupling":r"\bcouplings?\b|mixing time|markov chain|total variation|stein's method|ergodic"}
JR={k:re.compile(v,re.I) for k,v in J.items()}
def table(name,keep,D,V,g,y,sub,testpos=None,X=None):
    X=V if X is None else X; R=[]; M=[]
    for h,m in cases(g,y):
        tr=(g!=h)&keep; te=(g==h)&keep; t=y==m; pos=te&t if testpos is None else te&t&testpos
        if pos.sum()<10 or (tr&t).sum()<30: continue
        te=(te&~t)|pos; b=balance(g[tr],t[tr])
        if not b.sum(): continue
        s=X[te]@newton(X[tr],t[tr],b)[:-1]; a,n=auc(s,t[te],sub[te])
        if n: R.append(a/n); M.append(m)
    R=np.array(R); print(f"{name:62} papers {keep.sum():6d} cases {len(R)} mean {R.mean():.3f} {ci(R[:,None],M).round(3).ravel()} above .55: {(R>.55).mean():.2f}",flush=True); return R,M
if __name__=="__main__":
    D,V=load(); g,y,sub=cols(D); S=[d[3] for d in D]; allk=np.ones(len(D),bool)
    H_=np.array([[bool(JR[k].search(s)) for k in JR] for s in S]); ks=list(JR); own=np.array([H_[i,ks.index(y[i])] for i in range(len(D))]); anyj=H_.any(1)
    base=np.array([H_[y!=k][:,j].mean() for j,k in enumerate(ks)])
    print("first sentence has jargon of its OWN method:",own.mean().round(3),"; of any method:",anyj.mean().round(3))
    for j,k in enumerate(ks): 
        q=y==k
        if q.any(): print(f"   {k:26} own jargon {H_[q,j].mean():.2f}  same list in other papers {base[j]:.2f}")
    table("as registered",allk,D,V,g,y,sub)
    table("C no paper with jargon of any method",~anyj,D,V,g,y,sub)
    # per method: only that method's jargon dropped, from both sides
    R=[];M=[]
    for h,m in cases(g,y):
        k=~H_[:,ks.index(m)]; tr=(g!=h)&k; te=(g==h)&k; t=y==m
        if (te&t).sum()<10 or (tr&t).sum()<30: continue
        a,n=auc(V[te]@newton(V[tr],t[tr],balance(g[tr],t[tr]))[:-1],t[te],sub[te]); R.append(a/n); M.append(m)
    print(f"own-method jargon dropped only: cases {len(R)} mean {np.mean(R):.3f} {ci(np.array(R)[:,None],M).round(3).ravel()} above .55 {np.mean(np.array(R)>.55):.2f}")
    # used, not mentioned
    c=db(); USE=re.compile(r"\b(using|use|uses|used|via|by|apply|applying|applied|employ\w*|based on|through|with|utili[sz]\w+|leverag\w+|adopt\w*|propose\w*|develop\w*|implement\w*|combin\w+)\b[^.;:]{0,60}$",re.I)
    BAD=re.compile(r"compar|conventional|traditional|unlike|contrast|beyond|outperform|baseline|versus|instead of|in general|such as|not apply",re.I); used=np.zeros(len(D),bool)
    for i,d in enumerate(D):
        a,=c.execute("select abstract from papers where n=?",(d[0],)).fetchone()
        for x in SENT.split(a):
            q=WAYS[d[2]].search(x)
            if q and USE.search(x[:q.start()]) and not BAD.search(x): used[i]=True; break
    print("papers whose wording says the method is used:",used.mean().round(3)); np.save(H.parent/"used.npy",used)
    table("D used only (training and test)",used,D,V,g,y,sub)
    cl=np.isin(y,list(CLEAN)); table("D clean 11 methods only, others taken out entirely",cl,D,V,g,y,sub); table("D clean methods, used only",cl&used,D,V,g,y,sub); table("D+C clean, used, no jargon",cl&used&~anyj,D,V,g,y,sub)
    yr=dict(c.execute("select n,year from papers where n in (%s)"%",".join(str(d[0]) for d in D))); 
    f=np.array([[len(s),len(s.split()),np.mean([len(w) for w in s.split()]),sum(ch.isdigit() for ch in s),s.count("$"),s.count("\\"),sum(ch.isupper() for ch in s),s.count(","),s.count("-"),s.count("("),bool(re.search(r"\b(we|our)\b",s,re.I)),bool(re.search(r"\b(this|the present) (paper|article|work|study|letter|note)|in this",s,re.I)),len(d[5].split()),len(d[6].split())] for s,d in zip(S,D)],float); f=np.c_[f,np.log1p(f)]; Y=np.array([yr[d[0]] or 2012 for d in D],float)
    z=lambda a:((a-a.mean(0))/(a.std(0)+1e-9)).astype(np.float32); table("E style of the sentence only",allk,D,V,g,y,sub,X=z(f)); Yf=np.c_[Y,(Y-Y.mean())**2]; table("E year only",allk,D,V,g,y,sub,X=z(Yf)); table("E style and year",allk,D,V,g,y,sub,X=z(np.c_[f,Yf]))
    five=np.array([f"{a}|{int(b)//3}" for a,b in zip(sub,Y)]); table("E pairs of one subfield and the same three years",allk,D,V,g,y,five)
    q=np.random.default_rng(4).random(len(D)); lo=np.array([n for n in range(len(D))])
    kk=np.zeros(len(D),bool)
    for h in np.unique(g):
        for m in np.unique(y): i=np.flatnonzero((g==h)&(y==m)); kk[i[:200]]=True
    table("E cap 200 in place of 600",kk,D,V,g,y,sub)
