# The replacement wording of the review, as conditions; every arm its own score, half widths drawn per comparison (not one common h).
import numpy as np
R=np.random.default_rng(99);N=1_000_000
def S(*lv): return lambda:R.choice(np.array(lv,float),N)
def H(): return R.choice([1.,2.,3.,5.,8.],N)
def d(a,b): h=H(); return a-b-h,a-b+h
up=lambda i:i[0]>0; b5=lambda i:i[1]<5
def show(n,o,must=True):
    k=list(o);M=np.array([o[x] for x in k]);c=M.sum(0);print(f'{n}: none {int((c==0).sum())}, two at once {int((c>1).sum())}; '+', '.join(f'{x} {M[i].mean():.3f}' for i,x in enumerate(k)))
s=S(44,45,46.5,48,50,53,60)
no,ra,fa,al,pk,sh,di,ne=[s() for _ in range(8)]
riv=[no,ra,fa];top=np.argmax(riv,0)
def three(x):
    I=[d(x,r) for r in riv];lo=np.array([i[0] for i in I]);hi=np.array([i[1] for i in I]);return (lo>0).all(0),np.take_along_axis(hi,top[None],0)[0]
pU,pH=three(pk);aU,aH=three(al);dU,dH=three(di);near=up(d(ne,ra));P=pU;St=~P&near&(pH<5)&(aH<5)&(dH<5)
ps=d(pk,sh);lab=P&(aU|up(ps));pd=d(pk,di);link=P&dU&~up(pd)&b5(pd)
T1P=lab
show('T1',{'pass, relative or link shown to matter':lab,'pass, open whether only extra text helped':P&~lab,'stop':St,'undecided':~P&~St})
print('   "the link is enough" together with a stop:',int((link&St).sum()),'; without the dictionary helping:',int((link&~dU).sum()),'; reachable:',int(link.sum())>0)
q=S(7,12,20,30,45,52,60,80,95);c,a,r,f=[q() for _ in range(4)]
rd=d(r,c);h=H();E=(a-c)-.8*(r-c);half=a-H()>50;hand=up(d(f,a));nv=~up(rd);P=~nv&(E+h<0);St=~nv&(E-h>0)&half&~hand
show('T2',{'no verdict':nv,'pass':P,'stop':St,'undecided':~nv&~P&~St})
print('   stop with the address finding half or less:',int((St&(a<=50)).sum()))
q=S(20,30,31,33,36,42,60);A0,Rd,A,C,F1,F2,F12,Ap,Bl=[q() for _ in range(9)];sv=R.random(N)<.5
def two(a,b):                       # one interval over kinds, one over left-out fields: both lower ends above 0 / both upper ends under 5
    k,f=d(a,b),d(a,b);return up(k)&up(f),b5(k)&b5(f)
a0U,a0L=two(A,A0);cU,cL=two(A,C);rU,rL=two(A,Rd);f=[two(A,x) for x in(F1,F2,F12)];plus=two(Ap,A0)[0]&two(Ap,Bl)[0];pa=two(Ap,A)[0]
find=a0U&rU&cU&np.all([x[0] for x in f],0);T3P=find&sv;M=find&~sv
S1=plus&pa&~a0U&a0L;S2=a0U&~cU&cL;S3=a0U&np.any([~x[0]&x[1] for x in f],0);S4=a0U&~rU&rL;NV=~a0U&~plus;stop=S1|S2|S3|S4
show('T3',{'pass':T3P,'map without shown use':M,'stop (any of four)':stop,'no verdict':NV,'undecided':~(T3P|M|stop|NV)})
print('   stop 1 with any other:',int((S1&(S2|S3|S4)).sum()),'; two or three of stops 2 to 4 together (all are named):',int((S2.astype(int)+S3+S4>1).sum()),'; stop 4 alone:',int((S4&~S2&~S3).sum()))
wA,wA0,wR=[R.choice([2.,20,45,60,90,100],N) for _ in range(3)];rej=(d(wA,wA0)[1]<0)&(d(wA,wR)[1]<0)&(wA+H()<50)
print('   rejecting holds with A accepting half or more of the false ones:',int((rej&(wA>=50)).sum()),'; reachable:',int(rej.sum())>0)
q=S(-2,0,2,4,6,12,40,90);z=np.zeros(N);fo,st,ro,em,ctl=[d(q(),z) for _ in range(5)]
ok=up(ctl);used=ok&up(fo)&b5(st);P=used&up(ro);L=used&~up(ro)&b5(ro);quiet=ok&~used&b5(fo)&b5(st)&b5(ro);sp=quiet&up(em);idle=quiet&~up(em)&b5(em)
T4P=P
show('T4',{'pass':P,'method label travels':L,'spare':sp,'stop (idle)':idle,'no verdict (control address not followed)':~ok,'undecided':ok&~(P|L|sp|idle)})
q=S(10,30,32,35,42,60,75);b,p1,p2,w,w2,n=[q() for _ in range(6)];I=[d(b,x) for x in(p1,p2,w,w2,n)];top=np.argmax([p1,p2,w,w2,n],0)
P=np.all([up(i) for i in I],0);hi=np.take_along_axis(np.array([i[1] for i in I]),top[None],0)[0];can=R.random(N)<.7;St=~P&can&(hi<5)
T5a=P
show('T5 first part',{'helps':P,'stop':St,'undecided':~P&~St})
L,Ad,Co,Hc,l,ad,co,hc=[q() for _ in range(8)];I=[d(L,Ad),d(L,Co),d(L,Hc),d(l,ad),d(l,co),d(l,hc)]
P=np.all([up(i) for i in I],0);St=np.any([~up(i)&b5(i) for i in I],0);T5b=P;show('T5 second part',{'pass':P,'stop':St,'undecided':~P&~St})

sup=T1P&T3P&rej&T4P&T5a&T5b
print('"supported" in',int(sup.sum()),'of',N,'random outcomes (drawn independently); expected about',round(N*np.prod([x.mean() for x in(T1P,T3P,rej,T4P,T5a,T5b)]),2))
from itertools import product
def nxt(t1,t2): return 'more material or another solver first' if t1 in('undecided','open pass') or t2 in('undecided','no verdict') else 'T3 may be run'+(' (for solving and rejecting; finding needs no second space)' if t2=='stop' else '')
print('What follows T1 x T2 with row 13:');[print('  ',a,'|',b,'->',nxt(a,b)) for a,b in product(('pass','open pass','stop','undecided'),('pass','stop','undecided','no verdict'))]
