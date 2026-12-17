import lib
from lib import *
FR=.7
def parts70(s):
    o=np.random.default_rng(s+1).permutation(N*N); k=int(FR*N*N); g=np.zeros(N*N,bool); g[o[:k]]=True; te=o[k:]
    return o[k//3:k],o[:k//3],te,te[~g[(te%N)*N+te//N]],g.reshape(N,N)
lib.parts=parts70; out=open(sys.argv[1]+'/more.jsonl','x')
for j in range(3):
    for a,b,ts in (('sum',5100,('sub','isotope','D24')),('untrained',4600,('sub','isotope')),('mid',4300,('sub','isotope')),('sum',5101,('sub','isotope','D24'))):
        for t in ts:
            q,_=lib.fit(load(B4a(a,b) if a!='sum' else B4(a,b)),table(t,5401),5401,j,True); print(json.dumps(dict(body=a,seed=b,table=t,start=j,known=FR,**q)),file=out,flush=True)
print('{"end":1}',file=out,flush=True)
