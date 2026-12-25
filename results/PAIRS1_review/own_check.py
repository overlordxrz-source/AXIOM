# Step 5: own evaluator (compiled Python, unlimited whole numbers), own test lists. Written from the text only.
# Enough: pieces with the same values of (answer, companions) must still agree in all of them after the same further piece, behind and in front. Pieces have 3 to 60 items.
import random,sys,re
def comp(s):                      # expression -> Python text
    s=s.strip(); m=re.match(r'(add|max|min|els|mul|eq)\((.*)\)$',s)
    if not m: return {'0':'0','1':'1','none':'None'}.get(s,s)
    d=0; b=m[2]
    for k,c in enumerate(b):
        d+=(c=='(')-(c==')')
        if c==',' and d==0: return '%s_(%s,%s)'%(m[1],comp(b[:k]),comp(b[k+1:]))
add_=lambda a,b:None if a is None or b is None else a+b
mul_=lambda a,b:None if a is None or b is None else a*b
max_=lambda a,b:b if a is None else a if b is None else max(a,b)
min_=lambda a,b:b if a is None else a if b is None else min(a,b)
els_=lambda a,b:b if a is None else a
eq_=lambda a,b:1 if a==b else 0
def prog(t):                      # returns f(list) -> last value of v
    p=t.split(' | '); st=lambda s:{'0':0,'1':1,'none':None}[s]
    v0,ve=p[-1].split('; v<-'); v0=st(v0[2:])
    if len(p)==2: h0,he=p[0].split('; h<-'); h0=st(h0[2:]); f=eval('lambda v,h,x:(%s,%s)'%(comp(ve),comp(he)))
    else: h0=None; f=eval('lambda v,h,x:(%s,None)'%comp(ve))
    def run(w,big=None):
        v,h=v0,h0
        for x in w:
            v,h=f(v,h,x)
        return v
    run.f=f; run.s=(v0,h0); return run
def lists(R,n,top=60,own=()):         # many shapes, so that equal value sets turn up often
    out=[]
    while len(out)<n:
        k=R.randint(3,top); t=R.random(); any_=lambda:R.choice((-1,0,1,2))
        if t<.3: w=[any_() for _ in range(k)]
        elif t<.5: a,b=any_(),any_(); q=R.random(); w=[a if R.random()<q else b for _ in range(k)]
        elif t<.65: a,b=any_(),any_(); c=R.randint(0,k); w=[a]*c+[b]*(k-c)
        elif t<.8: p=[any_() for _ in range(R.randint(1,6))]; w=(p*(k//len(p)+1))[:k]
        elif t<.9: w=sorted(any_() for _ in range(k))
        else: a=any_(); w=[a if R.random()<.9 else any_() for _ in range(k)]
        out.append(w)
        q=w[:]; i=R.randrange(len(q)-1); q[i],q[i+1]=q[i+1],q[i]; out.append(q); q=w[:]; R.shuffle(q); out.append(q); q=w[:]; q[R.randrange(1,len(q))]=any_(); out.append(q)
    return out[:n]
def test(P,U,E):
    """P: programs, first the answer. Returns (pieces that met an earlier one with equal values and were compared, witness or None)"""
    seen={}; met=0
    val=lambda w:tuple(p(w) for p in P)
    row={}
    for k,u in enumerate(U):
        q=val(u)
        if q not in seen: seen[q]=k; continue
        j=seen[q]
        if U[j]==u: continue
        met+=1
        if j not in row: row[j]=[(val(U[j]+e),val(e+U[j])) for e in E]
        for e,(b,f) in zip(E,row[j]):
            if val(u+e)!=b: return met,(U[j],u,'behind',e)
            if val(e+u)!=f: return met,(U[j],u,'front',e)
    return met,None
def table(files):
    L={}
    for f in files:
        for l in open(f):
            if l[:2]=='L ': h,t=l.rstrip('\n').rsplit('|',1); w=h.split(' '); L[int(w[1])]=(int(w[2]),t.split(),' '.join(w[8:]).strip())
    return L
root='/Users/overlord/Projects/AXIOM/results/PAIRS1/'
pooled=lambda:table([root+'recount_0.pooled.txt',root+'recount_1.pooled.txt'])
companions=lambda:{int(l.split(' ')[1]):l.rstrip('\n').split(' ',5)[5] for l in open(root+'wide_gen.txt') if l[:2]=='G '}
