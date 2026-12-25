"""Gate K3 (research/designs/STOCKS.md): how many really different methods hold SymPy's solvers for ordinary differential equations?
.venv/bin/python experiments/stock_ode.py matrix OUT PART PARTS   which methods fit which example (parts run side by side)
.venv/bin/python experiments/stock_ode.py count FILES...          the number N by the rule, with both controls"""
import sys,signal,re
def merge(h):
    h=h.replace('_Integral','')
    return None if 'power_series' in h or h in('lie_group','default','order','ordered_hints','best','best_hint') else '1st_homogeneous' if h.startswith('1st_homogeneous_coeff') else h
def best(E,M):
    """largest set S of methods such that every m in S has an example e with E[e] & S = {m}; exact, by trying sets from large to small"""
    import numpy as np
    k=len(M); ix={m:i for i,m in enumerate(M)}; e=sorted({sum(1<<ix[m] for m in x) for x in E if x}); S=np.arange(1<<k,dtype=np.uint32); own=np.zeros(1<<k,np.uint32)
    for x in e: t=S&np.uint32(x); own|=np.where((t&(t-np.uint32(1)))==0,t,0).astype(np.uint32)
    ok=own==S; pop=np.zeros(1<<k,np.uint8)
    for i in range(k): pop+=((S>>np.uint32(i))&1).astype(np.uint8)
    n=int(pop[ok].max()); w=S[ok&(pop==n)]; return n,len(w),[m for m in M if int(w[0])>>ix[m]&1]
if __name__=='__main__':
    if sys.argv[1]=='matrix':
        from sympy.solvers.ode import classify_ode; from sympy.solvers.ode.tests.test_single import _get_all_examples
        X=_get_all_examples(); a,b=int(sys.argv[3]),int(sys.argv[4]); o=open(sys.argv[2],'w')
        class Late(Exception): pass
        def stop(*_): raise Late
        signal.signal(signal.SIGALRM,stop)
        for i,x in enumerate(X):
            if i%b!=a: continue
            signal.alarm(20)
            try: h=classify_ode(x['eq'],x['func']); r=','.join(sorted({merge(z) for z in h}-{None}))
            except Late: r='LATE'
            except Exception as z: r='ERROR '+type(z).__name__
            finally: signal.alarm(0)
            print(i,'|',x['hint'],'|',r,'|',str(x['eq'])[:150],file=o,flush=True)
        print('END',len(X),file=o)
    else:
        L=[l.rstrip('\n').split(' | ') for f in sys.argv[2:] for l in open(f)]; T={l[0] for l in L if l[0].startswith('END')}; L=[l for l in L if not l[0].startswith('END')]
        late=[l for l in L if l[2]=='LATE' or l[2].startswith('ERROR')]; E=[set(l[2].split(','))-{''} for l in L if l not in late]; M=sorted(set().union(*E))
        print('examples',len(L),T,'| skipped',[(l[0],l[1],l[2]) for l in late],'| no method fits',sum(not e for e in E)); print('methods after merging',len(M))
        for m in M: print('  %-62s fits %3d, alone %3d'%(m,sum(m in e for e in E),sum(e=={m} for e in E)))
        n,c,w=best(E,M); print('N =',n,'| sets of this size',c,'| one of them:',', '.join(w)); print('RULE (at least 20):','PASS' if n>=20 else 'FAIL')
        m=w[0]; print('control a, copy of',m,': N =',best([e|({'copy'} if m in e else set()) for e in E],M+['copy'])[0],'(must be',n,')'); print('control b, new method with its own example: N =',best(E+[{'new'}],M+['new'])[0],'(must be',n+1,')')
