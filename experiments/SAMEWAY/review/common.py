"""Shared loading for the SAMEWAY review. Rebuilds run.py's list D independently of run.py's scoring."""
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="6"
import pickle, pathlib, re, sqlite3, sys, numpy as np
H=pathlib.Path(__file__).resolve(); ROOT=H.parents[3]; LIB=ROOT.parent/"AXIOM-Library"
sys.path[:0]=[str(ROOT/"experiments/SAMEWAY"),str(LIB)]
from ways import SENT, WAYS
def load():
    rng=np.random.default_rng(20270101); D0=pickle.load(open(ROOT/"scratch/sameway_fresh.pkl","rb"))
    D0=[D0[i] for i in rng.permutation(len(D0))]; n={}; D=[]
    for r in D0:
        k=(r[1],r[2]); n[k]=n.get(k,0)+1
        if n[k]<=600: D.append((r[0],r[1],r[2],SENT.split(r[3])[0],r[4].split()[0],r[4],r[3]))
    V=np.load(ROOT/"scratch/sameway_fresh_run.npy"); assert len(V)==len(D)
    return D,V
def db(): return sqlite3.connect(f"file:{(LIB/'data/papers.db').as_posix()}?mode=ro",uri=True)
def auc(s,t,k):
    """own pair count: wins and pairs inside each stratum k"""
    a=b=0.
    for x in np.unique(k[t]):
        i=k==x; P=s[i&t]; N=np.sort(s[i&~t])
        if len(P) and len(N):
            a+=(np.searchsorted(N,P,"left")+np.searchsorted(N,P,"right")).sum()/2; b+=len(P)*len(N)
    return a,b
