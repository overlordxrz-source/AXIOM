"""Finite exact monotone calibration. Returns integer fits and cancelling witnesses."""
from collections import defaultdict
from math import lcm
from fractions import Fraction
import z3

MODELS=['constant','reciprocal','difference','roles','opponent']

def features(n,table,model):
    assert model in MODELS
    for (i,j),y in sorted(table.items()):
        x=[0]*(2*n if model=='roles' else n)
        if model!='constant':
            if model!='opponent':
                x[i]=1
            x[j+(n if model=='roles' else 0)]-=1
        yield i if model=='opponent' else 0,x,y,[i,j,1]
        if model=='reciprocal':
            yield 0,[-a for a in x],100-y,[i,j,-1]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b) if y)

def integers(model,unknowns):
    v=[Fraction(str(model.eval(x,model_completion=True))) for x in unknowns]
    scale=lcm(*(x.denominator for x in v))
    return [int(x*scale) for x in v]

def diff(records,a,b):
    return [u-v for u,v in zip(records[a][1],records[b][1])]

def obstruction(records,pairs):
    # A positive weighted sum of forced strict score gaps cannot be zero.
    vectors=[diff(records,*pair) for pair in pairs]
    weights=z3.Reals(' '.join(f'c{i}' for i in range(len(pairs))))
    s=z3.Solver()
    s.add([w>=0 for w in weights])
    s.add(sum(weights)==1)
    for col in zip(*vectors):
        s.add(dot(weights,col)==0)
    assert s.check()==z3.sat
    c=integers(s.model(),weights)
    return [[a,b,w] for (a,b),w in zip(pairs,c) if w]

def feasible(records,gap):
    # gap is twice the allowed worst error, measured in percentage points.
    d=len(records[0][1])
    theta=z3.Reals(' '.join(f't{i}' for i in range(d)))
    s=z3.Solver()
    s.set(unsat_core=True)
    by_name={}
    groups=defaultdict(list)
    for a,(g,x,y,ref) in enumerate(records):
        groups[g].append(a)
    w=[0]*d
    while True:
        score=[dot(w,r[1]) for r in records]
        cuts=[]
        for ids in groups.values():
            high=None
            for b in sorted(ids,key=lambda i:(score[i],-records[i][2])):
                if high is None or records[high][2]<records[b][2]:
                    high=b
                if records[high][2]-records[b][2]>gap:
                    cuts.append((high,b))
        if not cuts:
            return w,None
        for a,b in cuts:
            name=f'q{a}_{b}'
            assert name not in by_name
            by_name[name]=(a,b)
            s.assert_and_track(z3.BoolSort().cast(dot(theta,diff(records,a,b))>=1),name)
        status=s.check()
        if status==z3.unsat:
            core=[by_name[str(x)] for x in s.unsat_core()]
            return None,obstruction(records,core)
        assert status==z3.sat
        w=integers(s.model(),theta)

def fit(n,table,model):
    records=list(features(n,table,model))
    low,high=-1,100
    w=[0]*len(records[0][1])
    witness=[]
    while high-low>1:
        t=(low+high)//2
        trial,conflict=feasible(records,t)
        if conflict is None:
            high,w=t,trial
        else:
            low,witness=t,conflict
    return dict(model=model,twice_error=high,theta=w,lower=witness)

def verify(n,table,fit):
    """Integer checks only. Also return a feasible calibrated value at each original cell."""
    records=list(features(n,table,fit['model']))
    t,w=fit['twice_error'],fit['theta']
    assert isinstance(t,int) and 0<=t<=100 and len(w)==len(records[0][1]) and all(type(x)==int for x in w)
    groups=defaultdict(list)
    for g,x,y,ref in records:
        groups[g].append((dot(w,x),y,ref))
    pred={}
    for group in groups.values():
        level=0
        for score,y,ref in sorted(group,key=lambda r:(r[0],-r[1])):
            level=max(level,2*y-t)
            assert level<=min(200,2*y+t)
            pred[tuple(ref)]=level
    for i,j in table:
        if fit['model']=='reciprocal':
            # Twice-precision envelope symmetrized. Store four times the probability in percent.
            val=pred[i,j,1]+200-pred[i,j,-1]
        else:
            val=2*pred[i,j,1]
        assert abs(val-4*table[i,j])<=2*t
    if t:
        assert fit['lower']
        total=[0]*len(w)
        for a,b,c in fit['lower']:
            assert type(c)==int and c>0 and 0<=a<len(records) and 0<=b<len(records)
            assert records[a][0]==records[b][0] and records[a][2]-records[b][2]>=t
            total=[u+c*v for u,v in zip(total,diff(records,a,b))]
        assert not any(total)
    return True
