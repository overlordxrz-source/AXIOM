"""Second step of named.py: only real names of methods, laws or models (sorted by hand from the list of names alone, before any pair was seen), names of the same thing merged, reserved fields (distances, linear algebra) out."""
import sys,io,contextlib,collections,random,re,os
with contextlib.redirect_stdout(io.StringIO()): import named as Nm
rows,cw=Nm.rows,Nm.cw; R=random.Random(20261225)
KEEP={ # name -> merged idea ; statistics tests and named distributions marked S (both sides are nearly always statistics)
'"bootstrap"':'bootstrap','"maximum likelihood"':'maximum likelihood','"nearest neighbor"':'nearest neighbour','fourier':'Fourier','gaussian':'Gaussian','"bisection"':'bisection','"breadth first"':'breadth first','"depth first"':'depth first','"gradient descent"':'gradient descent','"minimum spanning tree"':'minimum spanning tree','prim':'minimum spanning tree','"power law"':'power law','"shortest path"':'shortest path','dijkstra':'shortest path','floyd':'shortest path','floyd-warshall':'shortest path',
'"cross validation"':'cross validation','"dynamic programming"':'dynamic programming','"fixed point"':'fixed point','"monte carlo"':'Monte Carlo','"mutual information"':'mutual information','"sliding window"':'sliding window','bessel':'Bessel','poisson':'Poisson','wiener':'Wiener','"autocorrelation"':'autocorrelation','"exponential decay"':'exponential decay','"line search"':'line search','"low pass filter"':'low pass filter','butterworth':'low pass filter','"mean field"':'mean field','"priority queue"':'priority queue','"rejection sampling"':'rejection sampling','"union find"':'union find','"variational"':'variational',
'gibbs':'Gibbs','greedy':'greedy','laplace':'Laplace','markov':'Markov chain','"markov chain"':'Markov chain','newton':'Newton','rayleigh':'Rayleigh','riemann':'Riemann','"assignment problem"':'assignment problem','"coordinate descent"':'coordinate descent','"finite difference"':'finite difference','"gaussian mixture"':'Gaussian mixture','"hidden markov"':'hidden Markov','"hierarchical clustering"':'hierarchical clustering','"minimum cut"':'minimum cut','"partition function"':'partition function','"random walk"':'random walk','"steady state"':'steady state','"trust region"':'trust region','trust-region-reflective':'trust region',
'backtracking':'backtracking','burg':'Burg','chebyshev':'Chebyshev','conjugate-gradient':'conjugate gradient','dirac':'Dirac','hodrick-prescott':'Hodrick-Prescott','huber':'Huber','katz':'Katz','kullback-leibler':'Kullback-Leibler','lagrange':'Lagrange','lloyd':'Lloyd','lorentzian':'Lorentzian','powell':'Powell','shannon':'Shannon entropy','simpson':'Simpson','taylor':'Taylor','welch':'Welch','euler':'Euler','bayesian':'Bayes','baye':'Bayes','jaccard':'Jaccard','kaplan-meier':'Kaplan-Meier',
'pearson':'S Pearson','bartlett':'S Bartlett','binomial':'S binomial','box-cox':'S Box-Cox','kolmogorov-smirnov':'S Kolmogorov-Smirnov','akaike':'S Akaike','anderson-darling':'S Anderson-Darling','behrens-fisher':'S Behrens-Fisher','benhrens-fisher':'S Behrens-Fisher','brunner-munzel':'S Brunner-Munzel','dirichlet':'S Dirichlet','fisher':'S Fisher','jarque-bera':'S Jarque-Bera','lilliefor':'S Lilliefors','mann-whitney':'S Mann-Whitney','spearman':'S Spearman','student':'S Student','wald':'S Wald','white':'S White','yeo-johnson':'S Yeo-Johnson','beta':'S beta','gamma':'S gamma'}
two=collections.defaultdict(set); src=collections.defaultdict(set)
for n,v in Nm.two1.items():
    if n in KEEP: two[KEEP[n]]|=set(v); src[KEEP[n]]|=Nm.dropn(n)
two={k:sorted(v) for k,v in two.items()}
for x in sorted(Nm.two1):
    pass
st=[k for k in two if k.startswith('S ')]; ge=sorted(k for k in two if not k.startswith('S '))
print('names in 2 or more fields',len(Nm.two1),'| thrown out as ordinary words or reserved',len(Nm.two1)-sum(n in KEEP for n in Nm.two1),'| real ideas after merging',len(two),'= statistics tests and distributions',len(st),'+ others',len(ge))
f3=[k for k in ge if len({rows[i]['field'] for i in two[k]})>2]; print('others in 3 or more fields',len(f3)); print('others:',', '.join(f"{k} {len({rows[i]['field'] for i in two[k]})}" for k in ge))
print('fields',dict(collections.Counter(f for k in ge for f in {rows[i]['field'] for i in two[k]}).most_common()))
raw=sum(1 for k in ge for a in range(len(two[k])) for b in range(a) if rows[two[k][a]]['field']!=rows[two[k][b]]['field']); print('raw cross-field pairs among the others',raw)
Nm.R.seed(1); Nm.telltale({k:two[k] for k in ge},lambda n:src[n])
idea=collections.defaultdict(set)
for k,v in two.items():
    for i in v: idea[i].add(k)
lab=sorted(idea); n0=0; cnt=[]
for k in ge:
    a,b=Nm.draw(two[k]); s=cw.cos(cw.vec(cw.words(rows[a],src[k])),cw.vec(cw.words(rows[b],src[k])))
    c=sum(1 for d in lab if rows[d]['field']!=rows[a]['field'] and not idea[a]&idea[d] and cw.cos(cw.vec(cw.words(rows[a],src[k])),rows[d]['v'])>=s); cnt.append(c)
print('contrast: ideas whose drawn pair has a false partner (other named idea, other field) with at least the same overlap: %d of %d, median number %d'%(sum(c>0 for c in cnt),len(cnt),sorted(cnt)[len(cnt)//2]))
j=[i for i in idea if len(idea[i])>1]; print('functions whose description names 2 or more ideas',len(j))
R2=random.Random(20261225); Nm.R=R2
with open('named_eye.txt','w') as o:
    for k in R2.sample(ge,10):
        a,b=Nm.draw(two[k]); o.write(f'\n######## {k}\n')
        for i in(a,b):
            d=re.sub(r'\s+',' ',rows[i]['doc']); w=sorted(src[k],key=len)[-1]; p=d.lower().find(w); o.write(f"--- {rows[i]['field']} {rows[i]['name']}\n  {d[:260]} [...] {d[max(0,p-150):p+150]}\n")
