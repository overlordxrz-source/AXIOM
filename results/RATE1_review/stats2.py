"""The program's own three measures (imported only to read them) under my ranges, and mine beside them: seeds, far and near, t-range by rules."""
import sys, io, contextlib, numpy as np, json
from scipy.stats import t as T
sys.dont_write_bytecode=True
with contextlib.redirect_stdout(io.StringIO()):
    sys.path.insert(0,'/Users/overlord/Projects/AXIOM/results/RATE1_review'); import stats as s
sys.path.insert(0,'/Users/overlord/Projects/AXIOM/experiments/rate1'); import rate1 as r
M=r.sims(); C=s.C
def tr(d,Q):
    by=np.array([d[v].mean() for v in s.groups(Q)]); h=T.ppf(.975,len(by)-1)*by.std(ddof=1)/len(by)**.5; return f"{by.mean():+.3f} [{by.mean()-h:+.3f}, {by.mean()+h:+.3f}] ahead in {(by>0).sum()} of {len(by)}"
print('same order of pairs, program against mine (rank correlation):',{f:round(float(np.corrcoef(*(np.argsort(np.argsort(X[np.ix_(s.bl,s.bl)][s.iu])) for X in (M[f],s.S[f])))[0,1]),3) for f in M})
for nm,SS in (('program',M),('mine',s.S)):
    for name,Q in (('confirmed',C),('far',s.far),('near',s.near)):
        E={f:s.share(X,Q) for f,X in SS.items()}; print(nm,name,{f:round(float(e.mean()),3) for f,e in E.items()},'| by rules (t): less words',tr(E['step 29']-E['words'],Q),'| less step 0',tr(E['step 29']-E['step 0'],Q))
    d=s.share(SS['step 29'],C)-s.share(SS['words'],C); lo=[s.rng(d,C,'notes',k)[0] for k in range(40)]; print('  ',nm,'note range, lower end over 40 seeds %.4f to %.4f, above 0 in %d of 40'%(min(lo),max(lo),sum(x>0 for x in lo)))
    e=s.share(SS['step 0'],C)-s.share(SS['words'],C); lo,hi=s.rng(e,C,'notes'); print('  ',nm,f"step 0 less words {e.mean():+.3f} [{lo:+.3f}, {hi:+.3f}]")
print('\nconfirmed pair by pair, program measures: share of other pairs behind'); E={f:s.share(X,C) for f,X in M.items()}
for k,p in enumerate(C): print(p,s.I[p[0]]['field'],'/',s.I[p[1]]['field'],s.mine[p][1],{f:round(float(e[k]),3) for f,e in E.items()})
no=[p for p in C if not set(p)<={61,82,88,132}]; print('\nwithout the general rule "test, else wait and test again":',len(no),'pairs, 1 in',round(28680/len(no)),{f:round(float(s.share(X,no).mean()),3) for f,X in M.items()}); d=s.share(M['step 29'],no)-s.share(M['words'],no); print('   less words',round(float(d.mean()),3),s.rng(d,no,'notes'))
