"""Reviewer's own reading of SymPy's example equations: raw hints, nothing merged.  usage: ode_own.py OUT"""
import sys,signal,json,time
from sympy.solvers.ode import classify_ode
from sympy.solvers.ode.tests import test_single as t
from sympy import Derivative
class Late(Exception): pass
def stop(*a): raise Late
signal.signal(signal.SIGALRM,stop)
with open(sys.argv[1],'w') as o:
    for i,x in enumerate(t._get_all_examples()):
        t0=time.time(); signal.alarm(20); err=''
        try: h=list(classify_ode(x['eq'],x['func']))
        except Late: h=[]; err='LATE'
        except Exception as z: h=[]; err=type(z).__name__
        finally: signal.alarm(0)
        eq=x['eq']; eq=getattr(eq,'lhs',eq)-getattr(eq,'rhs',0); order=max([sum(c for v,c in d.variable_count) for d in eq.atoms(Derivative)]+[0])
        o.write(json.dumps(dict(i=i,name=x['example_name'],own=x['hint'],xfail=[str(z) for z in x["XFAIL"]],order=int(order),hints=[str(z) for z in h],err=err,sec=round(time.time()-t0,2),eq=str(x['eq'])))+'\n'); o.flush()
