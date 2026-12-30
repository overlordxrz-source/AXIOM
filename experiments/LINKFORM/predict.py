"""One observation hidden. Resolve the number of groups on the remaining table."""
from fractions import Fraction as F
from collections import Counter
import json
from orders import Cover
from data import extract

def mean(a):
    return F(sum(a),len(a))

def trial(labels,t):
    n=len(labels)
    c=Cover(n,t)
    # Reuse only masks EXCLUDING i. Their graph and min cover do not depend on row i.
    for i in range(n):
        candidates=[(k,c.companions(i,k)) for k in range(1,n+1)]
        for j in range(n):
            if i==j:
                continue
            for k,sets in candidates:
                try:
                    (l,_),(u,_)=c.envelope(i,j,sets)
                except ValueError as ex:
                    if str(ex)!='min() iterable argument is empty' and str(ex)!='min() arg is an empty sequence':
                        raise
                    continue
                break
            else:
                raise RuntimeError('No feasible cover')
            train={key:y for key,y in t.items() if key!=(i,j)}
            if (i,j) in ((0,1),(4,7),(15,2),(16,0)):
                fresh=Cover(n,train)
                assert fresh.minimum()==k
                (a,_),(b,_)=fresh.envelope(i,j,fresh.companions(i,k))
                assert (a,b)==(l,u)
            row=mean([y for (r,_),y in train.items() if r==i])
            col=mean([y for (_,s),y in train.items() if s==j])
            add=max(0,min(100,row+col-mean(list(train.values()))))
            reverse=100-train[j,i]
            guesses=dict(midpoint=F(l+u,2),flat=50,row=row,column=col,add=add,
                         reverse=reverse,blend=F(add+reverse,2))
            errors={name:abs(guess-t[i,j]) for name,guess in guesses.items()}
            corrected={name:abs(max(l,min(u,guess))-t[i,j]) for name,guess in guesses.items()}
            yield k,errors,corrected,(l,u,i,j)

if __name__=='__main__':
    source,labels,t=next(extract())
    trials=list(trial(labels,t))
    print(source,Counter(r[0] for r in trials))
    for name in trials[0][1]:
        gaps=[r[1][name] for r in trials]
        print(name,'MAE',mean(gaps),round(float(mean(gaps)),4),'max',max(gaps),'within10',sum(x<=10 for x in gaps))

    for name in trials[0][1]:
        gaps=[r[2][name] for r in trials]
        delta=[r[1][name]-r[2][name] for r in trials]
        assert min(delta)>=0
        print(name,'projected MAE',mean(gaps),round(float(mean(gaps)),5),'improved',sum(x>0 for x in delta),'worse',sum(x<0 for x in delta),'max',max(gaps),'within10',sum(x<=10 for x in gaps))
        if max(delta)>0:
            print('largest gain',max(delta),'bounds, row, column',trials[delta.index(max(delta))][3])
