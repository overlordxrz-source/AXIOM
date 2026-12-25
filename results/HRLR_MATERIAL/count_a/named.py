"""Labels from the makers' words: (1) the same named method, law or model, (2) the same cited work, in descriptions of functions of different fields."""
import json,re,random,collections,os,importlib.util,math,bisect
rows=json.load(open(os.environ['TABLE'])); R=random.Random(20261225)
KIND='algorithm|method|equation|equations|transform|model|law|theorem|formula|process|filter|rule|scheme|procedure|criterion|problem|approximation|iteration|sampling|sampler|decomposition|search|estimator|kernel|function|potential|inequality|principle|expansion|integration|recursion|heuristic|test|statistic|distance|index|coefficient|entropy|divergence|chain|tree|walk'
CAP=r"[A-Z][a-zé]{2,}(?:'s|s')?"
P1=re.compile(r"((?:%s)(?:(?:[ -]| and |-and-|/)(?:%s))*)[ -]+((?:[a-z]+[ -]){0,1}(?:%s))\b"%(CAP,CAP,KIND))
GEN="dynamic programming|divide and conquer|branch and bound|breadth[- ]first|depth[- ]first|shortest path|minimum spanning tree|maximum flow|minimum cut|assignment problem|topological sort|union[- ]find|disjoint set|priority queue|hidden markov|forward[- ]backward|expectation[- ]maximi[sz]ation|markov chain|monte carlo|simulated annealing|genetic algorithm|random walk|fixed[- ]point|gradient descent|steepest descent|line search|trust region|lagrange multiplier|augmented lagrangian|maximum likelihood|finite difference|diffusion equation|heat equation|wave equation|exponential decay|power law|mutual information|partition function|detailed balance|steady state|harmonic oscillator|random projection|importance sampling|rejection sampling|inverse transform sampling|majority vote|low[- ]pass filter|preferential attachment|moving average|autocorrelation|mean field|nearest neighbou?r|hierarchical clustering|gaussian mixture|total variation|level set|sliding window|matching pursuit|coordinate descent|bisection|bootstrap|cross[- ]validation|integrate[- ]and[- ]fire|master equation|perturbation theory|variational"
P2=re.compile(r'\b(%s)\b'%GEN,re.I)
BAD=set('The This That These Those For From With When Use Uses Using See Note Notes Returns Return Parameters Compute Computes Calculate Calculates Get Gets Set Sets Given Create Creates Apply Applies Example Examples Default Defaults Each Any All Some Our Its His Default Initial Base Abstract Simple General Generic Linear Python Numpy NumPy SciPy Scipy Internal Private Public Helper Main First Second Third Test Tests Run Input Output Data Call Same Other Based Whether Which Where Fit Evaluate Perform Performs Implements Implement Fast Exact Approximate Partial Inverse Joint Random Local Global Standard New Old Current Optional Only Also Not Non One Two Three Class Static Wrapper Model Function Method Convert Return Add Wrap Make Find Determine Generate Construct Estimate Object'.split())
def names(d):
    d=re.sub(r'\s+',' ',d); o=set()
    for m in P1.finditer(d):
        w=re.split(r"[ /-]+",m.group(1)); w=[re.sub(r"('s|s'|')$",'',x) for x in w if x!='and']
        while w and w[0] in BAD: w=w[1:]
        if not w or any(x in BAD for x in w): continue
        o.add('-'.join(w).lower())
    for m in P2.finditer(d): o.add('"'+re.sub(r'[- ]+',' ',m.group(1).lower()).replace('neighbour','neighbor').replace('maximisation','maximization')+'"')
    return o
def cites(d):
    o={('doi',x.lower().rstrip('.,;)')) for x in re.findall(r'10\.\d{4,9}/[^\s"<>`\]]+',d)}|{('arxiv',x) for x in re.findall(r'arxiv[:./ ]*(?:abs/|pdf/)?(\d{4}\.\d{4,5})',d,re.I)}
    f=re.sub(r'\s+',' ',d)
    for t in re.findall(r'["“]([A-Z][^"”]{25,160})["”]',f): o.add(('title',re.sub(r'[^a-z ]','',t.lower()).strip()))
    return o
spec=importlib.util.spec_from_file_location('cp','code_words.py'); cw=importlib.util.module_from_spec(spec); spec.loader.exec_module(cw)
cw.prepare(rows)
def report(label,get):
    use=collections.defaultdict(list)
    for i,r in enumerate(rows):
        for n in sorted(get(r['doc']),key=str): use[n].append(i)
    two={n:v for n,v in use.items() if len({rows[i]['field'] for i in v})>1}
    print(f'\n== {label}: different names or works {len(use)}, in 2 or more fields {len(two)}, in 3 or more {sum(len({rows[i]["field"] for i in v})>2 for v in two.values())}')
    fl=collections.Counter(f for v in two.values() for f in {rows[i]['field'] for i in v}); print('per field',dict(fl.most_common()))
    fp=collections.Counter(' + '.join(sorted({rows[i]['field'] for i in v})) for v in two.values()); print('commonest field sets',fp.most_common(8))
    print('; '.join(f"{n if isinstance(n,str) else n[1][:70]} ({len({rows[i]['field'] for i in v})})" for n,v in sorted(two.items(),key=lambda x:(-len({rows[i]['field'] for i in x[1]}),str(x[0])))))
    return two
def draw(v):
    by=collections.defaultdict(list)
    for i in v: by[rows[i]['field']].append(i)
    a,b=R.sample(sorted(by),2); return R.choice(by[a]),R.choice(by[b])
def telltale(two,drop):
    byf=collections.defaultdict(list)
    for i,r in enumerate(rows): byf[r['field']].append(i)
    T=[];T2=[];Q=[];Q2=[]
    for n,v in two.items():
        for _ in range(20):
            a,b=draw(v); c,d=R.choice(byf[rows[a]['field']]),R.choice(byf[rows[b]['field']]); dr=drop(n)
            T.append(cw.cos(rows[a]['v'],rows[b]['v'])); Q.append(cw.cos(rows[c]['v'],rows[d]['v']))
            T2.append(cw.cos(cw.vec(cw.words(rows[a],dr)),cw.vec(cw.words(rows[b],dr)))); Q2.append(cw.cos(cw.vec(cw.words(rows[c],dr)),cw.vec(cw.words(rows[d],dr))))
    print('tell-tale by shared words %.2f, with the shared name taken out %.2f'%(cw.auc(T,Q),cw.auc(T2,Q2)))
two1=report('named method',names)
def dropn(n): w=[x for x in re.findall('[a-z]+',n)]; return {re.sub(r'(ing|ed|es|s|ion|al)$','',x) for x in w}|set(w)
telltale(two1,dropn)
two2=report('same source',cites); telltale(two2,lambda n:set())
# the 10 pairs for the eye are drawn in named_clean.py, after ordinary words are out
