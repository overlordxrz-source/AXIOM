"""Word overlap, shared by code_pairs.py and named.py."""
import re,math,collections,bisect
W=re.compile(r'[A-Za-z][a-z]+|[A-Z]{2,}')
STOP=set('the a an of to in and or is are be for with by on as from this that it at if not none default parameters parameter returns return array array_like ndarray float int bool optional str shape true false see also notes examples references number value values function used use using given which when each into will can may should must has have method class object self args kwargs type input output data'.split())
def words(r,drop=()):
    t=r['name'].split('.')[-1]+' '+r['doc'].split('>>>')[0]
    w=[x.lower() for x in W.findall(re.sub(r'_',' ',t))]
    w=[re.sub(r'(ing|ed|es|s|ion|al)$','',x) for x in w if x not in STOP and len(x)>2]
    return [x for x in w if x not in drop]
df=None;N=0
def prepare(rows):
    global df,N
    for r in rows: r['w']=words(r)
    df=collections.Counter(x for r in rows for x in set(r['w'])); N=len(rows)
    for r in rows: r['v']=vec(r['w'])
def vec(w):
    c=collections.Counter(w); v={x:(1+math.log(n))*math.log(N/df[x]) for x,n in c.items() if x in df}; s=math.sqrt(sum(a*a for a in v.values())) or 1
    return {x:a/s for x,a in v.items()}
def cos(a,b):
    if len(a)>len(b): a,b=b,a
    return sum(x*b[k] for k,x in a.items() if k in b)
def auc(t,r):
    s=sorted(r); return sum((bisect.bisect_left(s,x)+bisect.bisect_right(s,x))/2 for x in t)/len(t)/len(s)
