import json,contextlib,io
with contextlib.redirect_stdout(io.StringIO()): exec(open('own_read.py').read())
import json as J
raw=J.load(open('fresh14.json'))
def cut(raw,a,b,small=None):
    out=[]
    for r in raw: out.append(dict(r,big=r['big'][a:b],small=r['small'][a:b]))
    return out
def ld(rows):
    J.dump(rows,open('tmp.json','w')); return load('tmp.json')
old={r['id']:r['w'] for r in load('../natural_cases14.json')}
import math
def lab90(r):   # right in at least 90% of 12 draws, that is 11 or 12
    n=len(r['big']); ok={m:sum(x[m][0] is not None and x[m][0]>1-1e-7 for x in r['big'])/n for m in M}; c={m:math.exp(sum(math.log(x[m][1]) for x in r['big'])/n) for m in M}
    return min([m for m in M if ok[m]>=.9],key=c.get),ok
L={(r['prob'],r['d'],r['worth']):lab90(r) for r in raw}
K=[k for k in old if k in L]; K2=[k for k in K if k[0] not in EX]
for nm,k in(('all',K),('no theorem',K2)):
    print(nm,len(k),'committed 3-draw label = 12-draw label',sum(old[x]==L[x][0] for x in k),'winners 12 draws',Counter(L[x][0] for x in k))
D=load('fresh14.json')
for r in D: r['w']=L[r['id']][0]
for nm,E in(('all',D),('no theorem',[r for r in D if r['p'] not in EX])):
    P=pred(E); mf=[Counter(x['w'] for x in E if x['f']!=r['f']).most_common(1)[0][0] for r in E]
    rng=random.Random(3); ps=sorted({r['p'] for r in E}); by={r['id']:r['x'] for r in E}; sh=[]
    for _ in range(300):
        q=ps[:]; rng.shuffle(q); mp=dict(zip(ps,q)); sh.append(acc(E,pred(E,[by[(mp[r['p']],)+r['id'][1:]] for r in E])))
    sh.sort(); a=acc(E,P); print(nm,len(E),'structure %.2f most frequent %.2f small run %.2f; dealt mean %.2f 95%% below %.2f share>= %.3f'%(a,acc(E,mf),acc(E,[r['w0'] for r in E]),sum(sh)/300,sh[285],sum(x>=a for x in sh)/300))
A={r['id']:r['w'] for r in load('../natural_cases.json')}; k=[x for x in A if x in L]; print('12-draw label at 14 = label at 20:',sum(A[x]==L[x][0] for x in k),len(k),'no theorem',sum(A[x]==L[x][0] for x in k if x[0] not in EX),sum(x[0] not in EX for x in k))
