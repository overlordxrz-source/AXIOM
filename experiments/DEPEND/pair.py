"""Look for a quadratic invariant with no assumptions on other symbols."""
import itertools,json,sys
import sympy as s
from sample import parse


def named(a):
    f,original=parse(a['formula'],return_names=True)
    return f.xreplace({key:s.Symbol(name) for key,name in original.items()})


def conserved(x,y,f,g):
    cols=[2*x*f,y*f+x*g,2*y*g]
    # One common denominator preserves linear combinations.
    d=s.prod(v.as_numer_denom()[1] for v in cols)
    coeff=[s.Poly(s.cancel(v*d),*sorted({x,y}|f.free_symbols|g.free_symbols,key=str)).as_dict()
           for v in cols]
    mat=s.Matrix([[p.get(k,0) for p in coeff] for k in sorted(set().union(*coeff))])
    basis=mat.nullspace()
    if not basis:
        return [],False
    B=s.Matrix.hstack(*basis)
    # 4AC-B^2 > 0 exactly when the binary symmetric form is definite.
    det=B.T*s.Matrix([[0,0,2],[0,-1,0],[2,0,0]])*B
    definite=not bool((-det).is_positive_semidefinite)
    return [list(v) for v in basis],definite


if __name__=='__main__':
    rows=[json.loads(line) for line in open(sys.argv[1])]
    laws=[(a,s.Symbol(a['state']),named(a)) for a in rows if a['field']!='dev']
    assert len(laws)==62
    eligible=linked=checked=0
    for (a,x,f),(b,y,g) in itertools.combinations(laws,2):
        if (x==y or a['time']!=b['time'] or a['doc']!=b['doc']
                or abs(a['start']-b['start'])>600):
            continue
        eligible+=1
        if not (f.has(y) and g.has(x)):
            continue
        linked+=1
        solution=conserved(x,y,f,g)
        print('linked',a['doc'],a['start'],b['start'],x,y,f,g,solution)
        for A,B,C in solution[0]:
            h=A*x**2+B*x*y+C*y**2
            assert s.cancel(h.diff(x)*f+h.diff(y)*g)==0
        if (a['doc'],a['start'],b['start'])==(27802,3813,3839):
            assert solution==([[1,0,1]],True)
            w=s.Dummy('fresh')
            mask=([],False)
            for tag,F,G,expected in [('left mask',w,g,mask),('right mask',f,w,mask),
                                     ('split',f,g.subs(s.Symbol('f'),w),mask),
                                     ('sign',f,-g,([[-1,0,1]],False))]:
                out=conserved(x,y,F,G)
                print(tag,out)
                assert out==expected
            checked+=1
    assert checked==1
    print('eligible',eligible,'mutual',linked,'PASS')
