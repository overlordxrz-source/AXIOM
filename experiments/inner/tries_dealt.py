"""Control missing in tries_look.py, added 27 December after INNER3's void: laws dealt anew within each field; the figure must be near 1 of the blind tries. python3 -B tries_dealt.py FOLDER_WITH_STATES"""
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from tries_look import *
n=len(law); law=np.asarray(law); f=np.asarray(f); other=f[:,None]!=f[None]
for name,M in(('shared words',W),*[(f'step {k}',sim(A[:,s])) for s,k in enumerate(I.KEEP)]):
    z=[]
    for _ in range(40):
        l=law.copy()
        for w in np.unique(f): k=np.where(f==w)[0]; l[k]=l[g.permutation(k)]
        s=l[:,None]==l[None]; r=s&other; qq=np.where(r.any(1))[0]; B=M+g.random(M.shape)*1e-9; z.append(np.mean([(1+(B[i][other[i]]>B[i][r[i]].max()).sum())/((other[i].sum()+1)/(r[i].sum()+1)) for i in qq]))
    print(f'{name:14s} laws dealt anew need {np.mean(z):.2f} of the blind tries')
