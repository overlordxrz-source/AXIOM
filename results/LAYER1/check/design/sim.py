"""made-up states only. imports the program unchanged; `one` is recompiled with small, named changes where asked"""
import sys,os,re,random,collections,json,io,time
os.environ['VECLIB_MAXIMUM_THREADS']='1'
sys.path[:0]=['/Users/overlord/Projects/AXIOM/experiments/layer','/Users/overlord/Projects/AXIOM/experiments/known',os.path.dirname(os.path.abspath(__file__))]
import numpy as np, inspect, layer1 as L, cousins as K
X,law,field,C,N=L.frame(); nl=law.max()+1; DEC={c['card'] for c in C if c['decides']}; CL={c['card']:c['law'] for c in C}
SRC=inspect.getsource(L.one); FAM=K.families(K.SS,nl); FAMALL=K.families(K.ALL,nl)
def variant(fold=None,drop=None,extra=''):
    s=SRC
    if fold is not None: s=s.replace("test=split(range(law.max()+1),FOLDS,r)[fo]","test={l for l in range(law.max()+1) if FOLD[l] in split(sorted(set(FOLD)),FOLDS,r)[fo]}" ).replace("test={l for l in range(law.max()+1) if FOLD[l] in split(sorted(set(FOLD)),FOLDS,r)[fo]}","sf=split(sorted(set(FOLD)),FOLDS,r)[fo]; test={l for l in range(law.max()+1) if FOLD[l] in sf}")
    if drop is not None: s=s.replace("law[i] not in test and not twins","law[i] not in test and law[i] not in dr and not twins").replace("ends={x for z in q for x in z[:2]};","ends={x for z in q for x in z[:2]}; dr=set().union(*[DROP[c['law']] for c in cards if c['law'] in test]);")
    if extra: s=s.replace("    best=max(inn,",extra+"    best=max(inn,")
    d=dict(L.__dict__); d.update(FOLD=fold,DROP=drop); exec(s,d); return d['one']
REWORD="""    def same_field(Z,k):
        A=((lt[k][:,None]==lt[k][None])&(ft[k][:,None]==ft[k][None])).astype(float); np.fill_diagonal(A,0); return Z.T@(A.sum(1)[:,None]*Z-A@Z)/A.sum()
    arm('reworded',same_field,inn)
"""
def run(A,nsh,splits,pool,one=L.one,W=None):
    global JOB; JOB=(one,(A,law,field,C,N,None,W),nsh)
    Z=pool.map(work,[(A,W,nsh,s,f) for s in range(splits) for f in range(5)],chunksize=1) if pool else [one((s,f,nsh,(A,law,field,C,N,None,W))) for s in range(splits) for f in range(5)]
    V={}
    for o,_,_ in Z:
        for a,D in o.items():
            for (c,x),(rk,n) in D.items(): V.setdefault(a,{}).setdefault(c,[]).append(rk)
    return V
def share(V,a,cards,top=5): return np.array([np.mean(np.array(V[a][c])<=top) for c in sorted(cards) if c in V[a]])
def verdict(V,cards=DEC):
    T=share(V,'trained',cards); U=share(V,'untrained',cards); s=[share(V,a,cards).mean() for a in V if a.startswith('shuffled')]
    ps=(1+sum(x>=T.mean()-1e-12 for x in s))/(1+len(s)); pu=L.flip(T-U,4000); p3=L.flip(T-share(V,'trained step 0',cards),4000)
    return dict(t=T.mean(),u=U.mean(),sh=np.mean(s) if s else np.nan,sd=np.std(T-U),ps=ps,pu=pu,v1=max(ps,pu)<=.05,t0=share(V,'trained step 0',cards).mean(),u0=share(V,'untrained step 0',cards).mean(),p3=p3,sd3=np.std(T-share(V,'trained step 0',cards)))
def world(seed,place,strength,D=600,noise=.5,loudf=1.5,loudn=2,q=24,step0=0,wide=0,own=.5):
    """the program's own planted states, but `place` (one integer per situation) decides who shares a place in the quiet part. place None = law. wide: law spread evenly over all directions as well"""
    g=np.random.default_rng(seed); n=len(law); loud=g.normal(size=(60,D)); quiet=g.normal(size=(q,D)); A=np.zeros((n,3,D),np.float32); p=law if place is None else np.asarray(place)
    for s in range(3):
        a=strength*(1 if s>0 else step0)
        A[:,s]=(g.normal(size=(field.max()+1,60))[field]*loudf+g.normal(size=(n,60))*loudn)@loud/8+(a*g.normal(size=(p.max()+1,q))[p]+g.normal(size=(n,q))*own)@quiet/8+g.normal(size=(n,D))*noise
        if wide: A[:,s]+=wide*g.normal(size=(nl,D))[law]
    return A
VAR={'orig':L.one,'reword':variant(extra=REWORD),'fam':variant(fold=FAM),'famreword':variant(fold=FAM,extra=REWORD),'drop':variant(drop={l:K.SS[l] for l in range(nl)})}
def work(a): k,A,W,nsh,s,f=a; return VAR[k]((s,f,nsh,(A,law,field,C,N,None,W)))
def merge(Z):
    V={}
    for o,_,_ in Z:
        for a,D in o.items():
            for (c,x),(rk,n) in D.items(): V.setdefault(a,{}).setdefault(c,[]).append(rk)
    return V
def many(pool,jobs,nsh,splits,key='orig'):
    """jobs: dict name -> A. all folds of all worlds in one queue"""
    T=[(key,A,None,nsh,s,f) for A in jobs.values() for s in range(splits) for f in range(5)]; R=pool.map(work,T,chunksize=1); k=5*splits; return {n:merge(R[i*k:(i+1)*k]) for i,n in enumerate(jobs)}
def ctx(n=3):
    from multiprocessing import get_context
    return get_context('fork').Pool(n)
def even(seed,a,f=0.,D=600,own=1.):
    """law spread over all directions in the same way as everything else: nothing to learn. f = strength of the field"""
    g=np.random.default_rng(seed+777); n=len(law); M=g.normal(size=(D,D))/np.sqrt(D)*np.exp(-np.arange(D)/150)[:,None]; A=np.zeros((n,3,D),np.float32)
    for s in range(3): A[:,s]=(f*g.normal(size=(field.max()+1,D))[field]+own*g.normal(size=(n,D))+(a if s else 0)*g.normal(size=(nl,D))[law])@M
    return A
fmt=lambda d:' '.join(f'{k} {float(v):.3f}' if k!='v1' else f'V1 {"YES" if v else "no"}' for k,v in d.items())
