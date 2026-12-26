"""CALC1: ROOM1's problems once more, same small model, now with a calculator in BOTH arms, called in the model's own form.  Rules: research/preregistrations/CALC1.md
/usr/bin/python3 calc.py pilot OUT | run OUT | read OUT | test"""
import sys,os,re,json,time,random; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import room as R, why as W
LIMIT=3000; CALLS=20; MOVE=70      # written words per try, calls per try, shift of the seeds (ROOM1 used 0 to 57)
TOOL={"type":"function","function":{"name":"calculator","description":"Computes one arithmetic expression exactly and returns the number. Allowed: numbers, + - * / **, parentheses, sqrt, exp, log (natural), log2, log10, sin, cos, tan, asin, acos, atan, sinh, cosh, tanh, atanh (angles in radians), radians(x), degrees(x), factorial, comb, floor, ceil, abs, min, max, sum([..]), pi, e.","parameters":{"type":"object","properties":{"expression":{"type":"string","description":"the expression, for example 3*sin(radians(16))/2"}},"required":["expression"]}}}
SYSTEM="You solve problems step by step. Do every calculation with the calculator tool instead of in your head. You can call it as often as you need. When you have the result, answer in words.\n\n# Tools\n\nYou may call one or more functions to assist with the user query.\n\nYou are provided with function signatures within <tools></tools> XML tags:\n<tools>\n"+json.dumps(TOOL)+"\n</tools>\n\nFor each function call, output the function name and arguments within the following XML format:\n<tool_call>\n<function=example_function_name>\n<parameter=example_parameter_1>\nvalue_1\n</parameter>\n</function>\n</tool_call>"
OPEN='<|im_start|>assistant\n<think>\n\n</think>\n\n'
def first(q): return '<|im_start|>system\n'+SYSTEM+'<|im_end|>\n<|im_start|>user\n'+q+'<|im_end|>\n'+OPEN
def calls(t):
    """expressions of all calls in one turn"""
    o=[]
    for c in re.findall(r'<tool_call>(.*?)(?:</tool_call>|$)',t,re.S):
        m=re.search(r'<parameter=\w+>\s*(.*?)\s*(?:</parameter>|</function>|$)',c,re.S) or re.search(r'"expression"\s*:\s*"(.*?)"\s*[,}]',c,re.S); o.append(m[1].strip() if m else c.strip())
    return o
def compute(e):
    e=re.sub(r'(?<=\d),(?=\d{3}(?!\d))','',e.replace('^','**').replace('×','*').replace('·','*').replace('÷','/').replace('−','-').replace('√','sqrt').replace('π','pi').replace('math.','').replace('ln(','log(')); v=W.value(e)
    return 'error: not an arithmetic expression that can be computed' if v is None else '%.10g'%v
def attempt(m,tok,q,seed):
    """one try -> text with all calls and answers, words written, ended by itself, list of (expression, answer)"""
    import gen,mlx.core as mx,mlx.nn as nn; from mlx_lm.models.cache import KVCache
    mx.random.seed(seed); mem=[KVCache() for _ in range(2*len(m.model.layers))]; stop=tok.token_to_id(gen.END); n=0; log=[]; whole=''
    def step(x):
        h=m.model.embed_tokens(x); L=x.shape[1]; past=mem[0].offset; mask=nn.MultiHeadAttention.create_additive_causal_mask(L,past).astype(h.dtype) if L>1 else None; i=0
        for _ in range(2):
            for l in m.model.layers: h=l(h,mask,mem[i]); i+=1
            h=m.model.norm(h)
        return m.lm_head(h[:,-1]).astype(mx.float32)
    def draw(z,temp=.6,top_k=20,top_p=.95):
        k=mx.argpartition(-z,top_k,-1)[:,:top_k]; v=mx.take_along_axis(z,k,-1); o=mx.argsort(-v,-1); k=mx.take_along_axis(k,o,-1); v=mx.take_along_axis(v,o,-1); p=mx.softmax(v,-1); v=mx.where(mx.cumsum(p,-1)-p<top_p,v,-1e9); return mx.take_along_axis(k,mx.random.categorical(v/temp)[:,None],-1)[:,0]
    feed=first(q)
    while True:
        y=draw(step(mx.array([tok.encode(feed,add_special_tokens=False).ids]))); out=[]; ended=False
        while n<LIMIT:
            t=int(y.item())
            if t==stop: ended=True; break
            out.append(t); n+=1; y=draw(step(y[:,None]))
        s=tok.decode(out,skip_special_tokens=False); whole+=s; c=calls(s)
        if not ended or not c: return whole,n,ended,log
        a=[(e,compute(e)) for e in c]; log+=a; r=''.join('\n<tool_response>\n'+v+'\n</tool_response>' for _,v in a); whole+='\n[calculator: '+' ; '.join(v for _,v in a)+']\n'
        if len(log)>=CALLS: return whole,n,False,log
        step(y[:,None]); feed='\n<|im_start|>user'+r+'<|im_end|>\n'+OPEN      # the stop word itself is put into the memory first
def write(m,tok,x,arm,k,f,move=MOVE):
    seed=1000*x['n']+100*(arm=='told')+k+move; t=time.time(); s,n,d,log=attempt(m,tok,R.text(x,arm),seed); v=R.number(s.split(']\n')[-1],x['unit']) if d else None
    f.write(json.dumps(dict(n=x['n'],arm=arm,k=k,seed=seed,limit=LIMIT,think=False,words=n,ended=d,value=v,right=R.right(x,v),sec=round(time.time()-t),calls=log,text=s),ensure_ascii=False)+'\n'); f.flush()
def need_told(T,n):      # told first: a problem is given up as soon as 5 of 8 right cannot be reached any more, counting tries without an answer apart
    t,mt,nt=R.tally(T,n,'told'); return nt<R.TRIES and t+(R.TRIES-nt)+mt>=R.SOLVES
def need_alone(T,n):
    t,mt,nt=R.tally(T,n,'told'); a,ma,na=R.tally(T,n,'alone')
    if need_told(T,n) or t+mt<R.SOLVES or na>=R.TRIES: return False
    r=R.TRIES-na; return len({mark(a+i,ma+j,t,mt) for i in range(r+1) for j in range(r+1-i)})>1
def mark(a,ma,t,mt): return 'USABLE' if t>=max(a+ma+R.LEAD,R.SOLVES) else 'OPEN' if t+mt>=max(a+R.LEAD,R.SOLVES) else '-'
def alive(T,xs):
    """problems that can still end as usable or open"""
    k=0
    for x in xs:
        t,mt,nt=R.tally(T,x['n'],'told'); a,ma,na=R.tally(T,x['n'],'alone'); k+=t+mt+R.TRIES-nt>=max(a+R.LEAD,R.SOLVES)
    return k
def verdict(u,o): return 'ROOM' if u>=R.ROOM else 'ROOM, BUT COSTLY' if u>=R.COSTLY else 'NO VERDICT (dropped)' if u+o>=R.COSTLY else 'NO ROOM: also with a calculator this model is no solver for these problems'
def play(xs,out,make):
    """told for all problems, then alone where told can still count; ends early when fewer than 6 problems are left"""
    for arm,need in(('told',need_told),('alone',need_alone)):
        for x in xs:
            while need(R.load(out),x['n']):
                if alive(R.load(out),xs)<R.COSTLY: return
                make(x,arm,len([1 for t in R.load(out) if t['n']==x['n'] and t['arm']==arm]))
def read(out,xs):
    T=R.load(out); u=o=0
    if alive(T,xs)>=R.COSTLY and any(need_told(T,x['n']) or need_alone(T,x['n']) for x in xs): print('UNFINISHED, no reading'); return 'UNFINISHED'
    for x in xs:
        t,mt,nt=R.tally(T,x['n'],'told'); a,ma,na=R.tally(T,x['n'],'alone'); done=not need_told(T,x['n']) and not need_alone(T,x['n']); l=mark(a,ma,t,mt) if done else 'left out'; u+=l=='USABLE'; o+=l=='OPEN'; print(f"{x['n']:3d} {l:8s} told {t} of {nt} ({mt} without answer), alone {a} of {na} ({ma})")
    for arm in('told','alone'):
        q=[t for t in T if t['arm']==arm]; c=[e for t in q for e in t['calls']]; used=[v.lstrip('-')[:4] in t['text'].split('[calculator: ',1)[1].split(']\n',1)[1] for t in q for _,v in t['calls'][:1] if 'error' not in v and t['ended']]
        print(arm,'tries',len(q),'right',sum(t['right'] for t in q),'| without an answer',sum(t['value'] is None for t in q),'| calls a try %.1f'%(len(c)/max(1,len(q))),'| tries without a call',sum(not t['calls'] for t in q),'| calls answered by an error',sum('error' in v for _,v in c),'| first result taken up afterwards %d of %d'%(sum(used),len(used)),'| mean words',round(sum(t['words'] for t in q)/max(1,len(q))),'| minutes',round(sum(t['sec'] for t in q)/60))
    v=verdict(u,o); print('usable',u,'open',o,'of',len(xs)); print('READING:',v); return v
def test():
    import tempfile
    for e,v in(('3*sin(radians(16))/2','0.4134560338'),('1,000 + 2^3','1008'),('ln(2)','0.6931471806'),('import os','error'),('a+1','error'),('318+96+90+78+18','600'),('math.sqrt(16)','4'),('min(3,4)','3')): assert compute(e).startswith(v[:9]),(e,compute(e))
    assert calls('so\n<tool_call>\n<function=calculator>\n<parameter=expression>\n2*3\n</parameter>\n</function>\n</tool_call>')==['2*3']; assert calls('<tool_call>\n{"name": "calculator", "arguments": {"expression": "2/7"}}\n</tool_call>')==['2/7']; assert calls('no')==[]
    g=random.Random(3); xs=R.items()[:R.USED]
    def world(pa,pt,pm=0):
        f=tempfile.mktemp()
        def make(x,arm,k):
            z=g.random(); p=pt[x['n']] if arm=='told' else pa[x['n']]; r=z<p; m=not r and g.random()<pm; open(f,'a').write(json.dumps(dict(n=x['n'],arm=arm,right=r,value=None if m else 1,ended=True,calls=[],text='',words=1,sec=0))+'\n')
        play(xs,f,make); T=R.load(f) if os.path.exists(f) else []
        import io,contextlib
        with contextlib.redirect_stdout(io.StringIO()): v=read(f,xs)
        os.path.exists(f) and os.remove(f); return v.split(':')[0],len(T)
    N=[x['n'] for x in xs]
    for name,a,t,pm in(('rule useless, .5 both',.5,.5,0),('all .1 / .2',.1,.2,0),('all .2 / .8',.2,.8,0),('all 0 / 1',0,1,0),('all .9 / .9',.9,.9,0),('.2 / .8, a third unanswered',.2,.8,.33)):
        r=[world(dict.fromkeys(N,a),dict.fromkeys(N,t),pm) for _ in range(60)]; print(f'{name:32s}',{v:sum(q[0]==v for q in r) for v in sorted({q[0] for q in r})},'tries, mean',round(sum(q[1] for q in r)/len(r)))
    for k in(5,8,12): r=[world({n:.1 for n in N},{n:.9 if i<k else .1 for i,n in enumerate(N)}) for _ in range(60)]; print(k,'good problems, the rest .1 / .1',{v:sum(q[0]==v for q in r) for v in sorted({q[0] for q in r})},'tries, mean',round(sum(q[1] for q in r)/len(r)))
if __name__=='__main__':
    c=sys.argv[1]
    if c=='test': test()
    elif c=='read': read(sys.argv[2],R.items()[:R.USED])
    else:
        R.rest(start=True); import gen; m,tok=gen.load(); X=R.items(); f=open(sys.argv[2],'a')
        if c=='pilot':
            for x in X:
                if x['n'] in range(25,31):
                    for arm in('told','alone'):
                        for k in(0,1): write(m,tok,x,arm,k,f)
        else: play(X[:R.USED],sys.argv[2],lambda x,arm,k:(R.rest(),write(m,tok,x,arm,k,f)))
