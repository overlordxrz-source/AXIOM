"""Sensitivity: T3 with worse starts and spread; T1 with 'far relative alone' as a second way to pass; T1 counted with the author's 'any of the three' reading of 'best of'."""
import numpy as np, importlib.util, io, contextlib, sys
def load(f):
    s=importlib.util.spec_from_file_location(f,f+'.py'); m=importlib.util.module_from_spec(s)
    with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(m)
    return m
c=load('chances23')
print('T3, kinds differ by 25, starts by 15 (H3-E1 showed 16)')
for L in (5,10,15): print('  useful, lead',L,c.T3(A0=55-L,T=55-L,C=55-L,H=(55-L,)*3,A=55,Ap=65,sol=6,rand=6,tau=25,s=15))
print('  demands add nothing, pairs +20',c.T3(A0=40,T=45,C=40,H=(40,40,40),A=40,Ap=60,sol=5,rand=0,tau=25,s=15))
print('  codes at chance: A0 2, ready-made 2, C, codes, A, A+ 7',c.T3(A0=2,T=2,C=7,H=(7,7,7),A=7,Ap=7,W=7,sol=0,rand=0,tau=8,s=3))
print('T3 solving: a random example gives +g, the found relative nothing more; one answer per start')
for g in (2,3,5): print('  g',g,c.T3(A0=40,T=40,C=40,H=(40,40,40),A=55,Ap=65,sol=g,rand=0))
d=load('chances1'); rng=d.rng
def two(R=6000,K=120,m=8,a=4,tau=10,**k):
    L=np.array([k.get(x,0) for x in('n','r','f','P','F','S')],float); sd=100*((.165/a+.15**2)/m)**.5
    y=L+rng.normal(0,tau/2**.5,(R,K,6))+rng.normal(0,sd,(R,K,6)); U=lambda i,j:d.st(y[:,:,i]-y[:,:,j])[1]
    bP=U(3,0)&U(3,1)&U(3,2); bF=U(4,0)&U(4,1)&U(4,2); return (bP&(bF|U(3,5))).mean(),(bF|(bP&U(3,5))).mean()
print('T1: pass as written / pass if the far relative alone may pass too')
for n,k in (('useless',{}),('far alone 7, package 3, shuffled 1',dict(P=3,F=7,S=1)),('far alone 7, package 5, shuffled 2',dict(P=5,F=7,S=2)),('package 5, far 2, shuffled 2',dict(P=5,F=2,S=2)),('any example +6',dict(r=6,f=6,P=6,F=6,S=6))): print(f'  {n:40s}','%.1f%% / %.1f%%'%tuple(100*x for x in two(**k)))
