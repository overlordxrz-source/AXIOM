"""Two fixed opinions. Generate equilibria by solving the interior block only."""
import sympy as sp
from itertools import combinations
from recover import recover

def experiment(p,a,b):
    js=[j for j in range(p.rows) if j not in (a,b)]
    interior=(sp.eye(len(js))-p.extract(js,js)).inv()*p.extract(js,[a])
    h=[0]*p.rows
    h[a]=1
    for i,x in zip(js,interior):
        h[i]=x
    return tuple(h)

def reject(n,rows,expected,t=0):
    try:
        recover(n,rows,t)
    except ValueError as ex:
        assert str(ex)==expected
        print('rejected',expected)
    else:
        raise AssertionError('false acceptance')

def run():
    n=6
    edges=list(combinations(range(n),2))
    ring=[(i,j) for i,j in edges if j-i in (1,n-1)]
    wide=[(i,j) for i,j in edges if j-i!=3]
    c=sp.Matrix(n,n,lambda i,j:0 if i==j else 1+(i*j+i+j)%5)
    weights={'reciprocal':c,'unequal':c.copy(),'directed ring':sp.eye(n)[:,[-1,0,1,2,3,4]]}
    weights['unequal'][0,1]+=3
    for name,w in weights.items():
        p=sp.diag(*(1/sum(w.row(i)) for i in range(n)))*w
        rows={e:experiment(p,*e) for e in edges}
        read=recover(n,{e:rows[e] for e in ring})
        assert read['jump']==p and not read['wrong_pairs']
        assert ('conductances' in read)==(name=='reciprocal')
        if 'conductances' in read:
            assert read['conductances']==c/sum(c)
        else:
            assert read['mismatch'][2]!=read['mismatch'][3]
        held=[e for e in edges if e not in ring]
        assert all(experiment(read['jump'],*e)==rows[e] for e in held)
        print(name,'pairs',len(ring),'held out',len(held),'reproduced','flux conflict',read.get('mismatch'))
        for e in wide:
            noisy={k:rows[k] for k in wide}
            a,b=e
            noisy[e]=tuple(x if i in e else (1 if x==0 else 0) for i,x in enumerate(rows[e]))
            corrected=recover(n,noisy,1)
            assert corrected['jump']==p and corrected['wrong_pairs']==[e]
        print('single-vector corruptions located and repaired',len(wide))
        reject(n,{e:rows[e] for e in edges if 0 in e},'insufficient independent equations')
        reject(n,{**rows,e:noisy[e]},'inconsistent answers')
        reject(n,{e:rows[e] for e in ring},'panel lacks the required error distance',1)

if __name__=='__main__':
    run()
