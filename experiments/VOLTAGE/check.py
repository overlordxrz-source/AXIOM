"""Small exact checks for VOLTAGE. Run with python3 -B, SymPy 1.14."""
from itertools import combinations
from functools import lru_cache
import sympy as sp

def parts(vertices, edges):
    groups = [{i} for i in vertices]
    for a,b in edges:
        if a not in vertices or b not in vertices:
            continue
        x,y = [next(g for g in groups if i in g) for i in (a,b)]
        if x != y:
            x.update(y)
            groups.remove(y)
    return groups

def law(n, weight):
    p = sp.Matrix(n,n,lambda i,j: weight(int(i),int(j)) if i!=j else 0)
    return sp.diag(*(1/sum(p.row(i)) for i in range(n))) * p

def hit(p,a,b):
    m = sp.eye(p.rows)-p
    for i in (a,b):
        m[i,:] = sp.eye(p.rows)[i,:]
    return m.inv()[:,a]

def panels(n):
    v=set(range(n))
    pairs=list(combinations(range(n),2))
    uniform=law(n,lambda i,j:1)
    laws=[uniform,law(n,lambda i,j:1+(2*i+j*j)%7),law(n,lambda i,j:int(j==(i+1)%n))]
    answers=[{e:hit(p,*e) for e in pairs} for p in laws]
    @lru_cache(None)
    def rank(i,selected,k):
        cols=sorted(v-{i})
        rows=[[1]*(n-1)]+[[answers[k][e][j] for j in cols] for e in selected]
        return sp.Matrix(rows).rank()
    good=bad=0
    histogram=[0]*(len(pairs)+1)
    for mask in range(1<<len(pairs)):
        edges=[e for j,e in enumerate(pairs) if mask>>j&1]
        failed=None
        for i in range(n):
            groups=parts(v-{i},edges)
            sel=tuple(e for e in edges if i not in e)
            for k in range(len(laws)):
                assert n-1-rank(i,sel,k)==len(groups)-1
            if len(groups)>1:
                failed=(i,groups)
        if failed is None:
            good+=1
            histogram[len(edges)]+=1
            continue
        bad+=1
        i,groups=failed
        a=groups[0]
        b=v-{i}-a
        q=uniform.copy()
        for j in v-{i}:
            q[i,j]+=sp.Rational(1,2*(n-1))*(sp.Rational(1,len(a)) if j in a else -sp.Rational(1,len(b)))
        assert min(q[i,j] for j in v-{i})>0 and sum(q.row(i))==1
        x,y=min(a),min(b)
        assert q[i,x]*q[x,y]*q[y,i]!=q[i,y]*q[y,x]*q[x,i]
        for e in edges:
            h=answers[0][e]
            assert i in e or (q.row(i)*h)[0]==h[i]
        assert hit(q,x,y)!=hit(uniform,x,y)
    assert next(j for j,x in enumerate(histogram) if x)==n
    print('n',n,'panels',good+bad,'identify',good,'witnesses',bad,'minimum-size panels',histogram[n])

def cut_distance(n,edges):
    best=len(edges)
    for i in range(n):
        v=sorted(set(range(n))-{i})
        for mask in range(1,1<<(n-2)):
            s={j for k,j in enumerate(v) if mask>>k&1}
            best=min(best,sum((a in s)!=(b in s) for a,b in edges if i not in (a,b)))
    return best

def robust(n,t):
    pairs=list(combinations(range(n),2))
    edges=[(a,b) for a,b in pairs if min(b-a,n-b+a)<=t+1]
    d=cut_distance(n,edges)
    assert len(edges)==n*(t+1) and d==2*t+1
    assert cut_distance(n,edges[1:])<2*t+1
    return d

if __name__=='__main__':
    for n in range(3,6):
        panels(n)
    for n in range(3,11):
        print('n',n,'distances by t',[robust(n,t) for t in range((n-3)//2+1)])
    p=law(5,lambda i,j:1)
    q=p.copy()
    q[0,1]+=sp.Rational(1,8)
    q[0,2]-=sp.Rational(1,8)
    cycle=[(0,1),(1,2),(2,3),(3,4),(0,4)]
    signatures=[[hit(m,*e) for e in cycle] for m in (p,q)]
    assert sum(a!=b for a,b in zip(*signatures))>=1
    # Deliberately replace one vector. A single wrong reply can erase a cycle's distinction.
    q=p.copy()
    q[0,1]=sp.Rational(1,2)
    for j in (2,3,4):
        q[0,j]=sp.Rational(1,6)
    diffs=[e for e in cycle if hit(p,*e)!=hit(q,*e)]
    assert diffs==[(1,2)]
    print('cycle corruption collapses the two transcripts by replacing',diffs)
    print('PASS')
