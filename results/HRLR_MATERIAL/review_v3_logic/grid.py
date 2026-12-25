# Section 5 as printed (third version), each rule written out over the measured quantities; every arm has its own score.
# A "measured outcome" = one score per arm (per 100) and one half width h of all differences. All rival comparisons are kept apart.
import numpy as np
from itertools import product
def G(levels,n): return np.array(list(product(levels,repeat=n)),float)
def show(name,out,extra=()):
    k=list(out);M=np.array([out[x] for x in k]);c=M.sum(0)
    print(f'{name}: {M.shape[1]} outcomes; none of the named verdicts {np.sum(c==0)}; two or more at once {np.sum(c>1)}; '+', '.join(f'{x} {int(out[x].sum())}' for x in k))
    for a in range(len(k)):
        for b in range(a+1,len(k)):
            z=int((out[k[a]]&out[k[b]]).sum())
            if z: print(f'     both at once: "{k[a]}" and "{k[b]}": {z}')
up=lambda d,h:d-h>0; b5=lambda d,h:d+h<5
print('--- T1 (nothing, random, false, far alone, package, shuffled, dictionary alone, near)')
X=G((44,45,47,51,60),8)
for h in(1.5,3.,6.):
    no,ra,fa,al,pk,sh,di,ne=X.T; T=np.maximum.reduce([no,ra,fa])
    P=up(pk-no,h)&up(pk-ra,h)&up(pk-fa,h); S=~P&up(ne-ra,h)&b5(pk-T,h)&b5(al-T,h)&b5(di-T,h)
    show(f'h={h}',{'pass':P,'stop':S,'undecided':~P&~S})
    link=~up(pk-di,h)&b5(pk-di,h)
    print(f'     reading "the link is enough": {link.sum()}; of these with a stop {(link&S).sum()}; with a pass but dictionary alone not above 0 against its rivals {(link&P&~up(di-T,h)).sum()}')
    print(f'     stop although a far form lies above 0 against NOTHING by 5 or more (lower end): {(S&(np.maximum.reduce([al,pk,di])-no-h>=5)).sum()}')
    print(f'     pass although package not above shuffled and far alone not above its rivals: {(P&~up(pk-sh,h)&~up(al-T,h)).sum()}')
    print(f'     far relative alone above 0 against all three, yet no pass: {(~P&up(al-T,h)).sum()}, of these stop {(~P&S&up(al-T,h)).sum()}')
print('--- T2 (chance, three ordinary addresses, reading); h = half width of E and of reading minus chance')
X=G((7,12,20,30,40,60,80),5)
h=4.;c,a1,a2,a3,r=X.T
nv=~up(r-c,h);E=[(a-c)-.8*(r-c) for a in(a1,a2,a3)]
show('one address',{'no verdict':nv,'pass':~nv&(E[0]+h<0),'stop':~nv&(E[0]-h>0),'undecided':~nv&(abs(E[0])<=h)})
anyP=~nv&np.any([e+h<0 for e in E],0);anyS=~nv&np.any([e-h>0 for e in E],0)
show('three addresses, each read as "the address"',{'no verdict':nv,'pass':anyP,'stop':anyS,'undecided':~nv&~anyP&~anyS})
print('--- T3, finding (A0, A, C, F1, F2, F1+F2, A+) x solving (above all / not)')
F=G((30,31,34,40,60),7)
for h in(1.5,3.,6.):
    A0,A,C,F1,F2,F12,Ap=np.repeat(F,2,0).T; sv=np.tile([True,False],len(F))
    hand=[F1,F2,F12]
    fnd=up(A-A0,h)&up(A-C,h)&np.all([up(A-f,h) for f in hand],0); P=fnd&sv
    S1=up(Ap-A0,h)&up(Ap-A,h)&~up(A-A0,h)&b5(A-A0,h); S2=up(A-A0,h)&~up(A-C,h)&b5(A-C,h)
    S3=up(A-A0,h)&np.any([~up(A-f,h)&b5(A-f,h) for f in hand],0); N=~up(A-A0,h)&~up(Ap-A0,h)
    und=~(P|S1|S2|S3|N)
    show(f'h={h}',{'pass':P,'stop demands fail':S1,'stop any training':S2,'stop learning unnecessary':S3,'no verdict':N,'undecided':und})
    print(f'     finds best of all but does not solve better -> called undecided: {(und&fnd).sum()}; "no verdict" although A0 already finds as much as the best of all: {(N&(A0>=F.max())).sum()}')
print('--- T4: swap 1 (follows/changes otherwise/nothing), 2 (still/moves), 3 (as predicted/otherwise/nothing), words emptied (changes/nothing)')
from collections import Counter
cnt=Counter();ex={}
for s1,s2,s3,e in product(('follows','other','nothing'),('still','moves'),('predicted','other','nothing'),('changes','nothing')):
    used=s1=='follows' and s2=='still'; carries=used and s3=='predicted'
    none=s1=='nothing' and s2=='still' and s3=='nothing'
    v='carries structure' if carries else 'method label travels' if used else 'idle (stop)' if none and e=='nothing' else 'spare' if none else 'nothing named'
    cnt[v]+=1; ex.setdefault(v,[]).append((s1,s2,s3,e))
print('  ',dict(cnt)); print('   not named, among them: roles follow but method does not:',sum(x[2]=='predicted' and x[0]!='follows' for x in ex['nothing named']))
print('--- T5 first part (both x2, one try each, wrong pair x2, nothing x2)')
X=G((10,30,33,38,50,75),4);h=4.
b,o,w,n=X.T;T=np.maximum.reduce([o,w,n]);P=up(b-T,h);S=~P&b5(b-T,h);show('h=4',{'helps':P,'stop':S,'undecided':~P&~S})
print('--- T5 second part (find both: links, address, common; use both: the same)')
h=4.;X=G((10,30,33,38,50),6);L,Ad,Co,l,ad,co=X.T
P=np.all([up(x,h) for x in(L-Ad,L-Co,l-ad,l-co)],0);clear=np.any([b5(x,h)&~up(x,h) for x in(L-Ad,L-Co,l-ad,l-co)],0)
print(f'   pass {P.sum()}, not pass {(~P).sum()}; of these a lead is ruled out (ends below 5 against some rival) {clear.sum()}, for which the text has no stop')
print('--- What follows? T1 x T2 outcomes, does the text say whether T3 is run?')
print('   T1 has 3 outcomes, T2 has 4: 12 combinations. Text (section 9, point 3): "T3 to T5 only if T1 and T2 leave something for a new space to do".')
