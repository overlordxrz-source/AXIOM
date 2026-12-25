import sys; sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/sample/check')
import words as w, re
from texts import T,SRC
print('control hit:',w.reserved('rotate the triangle at time 3'),' control clean:',w.reserved('seven apples'))
def why(s):
    out=[]
    for k,L in w.R.items():
        for r in L:
            for m in r.finditer(s): out.append((k,m.group(0),s[max(0,m.start()-25):m.end()+25].replace('\n',' ')))
    return out
n=0
for k,s in {**T,**SRC}.items():
    h=w.reserved(s)
    if h: n+=1; print(k,h,why(s))
print('texts',len(T)+len(SRC),'with hits',n)
print('dict as one text',w.reserved(' '.join(v for k,v in T.items() if k.startswith('dict'))))
for k in('problem.q','far.q','near.q','false.q','problem.sol','far.sol','false.sol'): print(k,w.fields(T[k]))
def W(s): return re.findall(r"[a-z]{2,}",re.sub(r'\b\w\d?-\w\d?\b','',s.lower()))
def jac(a,b): a,b=set(W(a)),set(W(b)); return round(len(a&b)/len(a|b),2), round(len(a&b)/len(b),2)
stop=set("the of to in is are if they it all that and each or on be can no not an at any its one two both so as with only other these this which than from but by for has have an when there".split())
def cw(s): return ' '.join(x for x in W(s) if x not in stop)
for k in('far','near','false'):
    print(k,'question vs problem question: jaccard, share of problem words',jac(T[k+'.q'],T['problem.q']),'content words',jac(cw(T[k+'.q']),cw(T['problem.q'])), sorted(set(cw(T[k+'.q']).split())&set(cw(T['problem.q']).split())) if k=='far' else '')
    print('   solution vs problem solution',jac(T[k+'.sol'],T['problem.sol']))
for k in T:
    if not k.startswith('dict'): print(k,'words',len(T[k].split()))
print('dictionary words',sum(len(v.split()) for k,v in T.items() if k.startswith('dict')))
