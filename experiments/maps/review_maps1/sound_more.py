# odd cases of soundness.py on 12 maps; share of listed rules (max, 4 exits) that fail on 12 maps of mine
import sys; sys.argv=['x','full','1']; import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import soundness as S
import random
def frac(rule,k,N=12):
    d,g=S.KD[k]; n=0
    for i in range(N):
        S.cache[k]=[(m,S.best(m,range(len(m)),g)) for m in [S.mk(d,random.Random(910000+100*k+i))]]
        n+=S.ok(rule,k)
    return n
import numpy as np
for lang in ('full','wide','equal'):
    S.SG={'full':'=<>','wide':'=[]','equal':'='}[lang]; R=np.load(f'/Users/overlord/Projects/AXIOM/scratch/maps/kinds_{lang}.npz')['rows']
    odd={'full':[((2,3,(87,53)),8),((2,4,(87,56)),8),((0,3,(37,86)),5),((1,4,(8,40)),5),((0,3,(40,5)),5)],'wide':[((2,4,(87,53)),8),((2,4,(87,56)),8),((0,3,(37,85)),5),((1,3,(37,37)),5)],'equal':[((0,3,(40,5)),5),((0,3,(40,40)),5),((0,3,(8,40)),5)]}[lang]
    print(lang,[(r,k,frac(r,k)) for r,k in odd],'(of 12 maps)',flush=True)
    for k in (8,9):
        L=sorted({(int(x[1]),int(x[2]),tuple(int(z) for z in x[5:5+x[4]])) for x in R[R[:,0]==k]}); cut=[r for r in L if any(e>=84 for e in r[2])]; bad=[r for r in cut if frac(r,k,8)<8]; print('  kind',k,'listed spelled rules',len(L),'with a cut',len(cut),'failing on one of 8 maps',len(bad),flush=True)
