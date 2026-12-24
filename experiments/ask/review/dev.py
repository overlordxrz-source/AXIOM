# ONLY the three development files. Bits per pattern under the design's models, leave one file out.
import re,math,statistics as st,random
from collections import Counter,defaultdict
D='/usr/share/vim/vim91/syntax/'
F=[D+'c.vim',D+'python.vim',D+'fortran.vim']
def pats(fn):
    out=[]
    for l in open(fn,encoding='latin1'):
        l=l.strip()
        if not re.match(r'syn\w*\s+(match|region)\b',l): continue
        if re.match(r'syn\w*\s+match',l):
            m=re.match(r'syn\w*\s+match\s+\w+\s+(.*)$',l)
            if not m: continue
            r=m.group(1)
            while True:
                k=re.match(r'(display|contained|transparent|excludenl|extend|keepend|fold|conceal|skipwhite|skipnl|skipempty|(?:contains|containedin|nextgroup)=\S+)\s+',r)
                if not k: break
                r=r[k.end():]
            if r and not r[0].isalnum():
                e=r.find(r[0],1)
                if e>0: out.append(r[1:e])
        else:
            for m in re.finditer(r'(?:start|skip|end)=(\S)',l):
                e=l.find(m.group(1),m.end())
                if e>0: out.append(l[m.end():e])
    return out
TOK=re.compile(r'\\%[(\[^$V#]|\\@(?:<=|<!|>|=|!)|\\_[\[^$.a-z]|\\z[se1-9(]|\\\{[-0-9,]*\\?\}|\\.|\[\^?\]?(?:\\.|[^\]\\])*\]|.')
def fine(p): return TOK.findall(p)
def coarse(p):
    out=[];run=''
    for t in fine(p):
        if len(t)==1 and (t.isalnum() or t=='_'): run+=t
        else:
            if run: out.append(run);run=''
            out.append(t)
    if run: out.append(run)
    return out
data={f:list(dict.fromkeys(pats(f))) for f in F}
for f in F: print(f.split('/')[-1],len(data[f]),'different pattern texts')
odd=re.compile(r'\\z[se]|\\@|\\%[\^$V#]|\\[1-9]|\\n|\\_|\^|\$|\\[<>]')
bad=re.compile(r'\\z[se(1-9]|\\@|\\n|\\_|\\[1-9]')
for f in F: print(f.split('/')[-1],'share whose match is more than "a set of whole strings" (cut points, look-around, line breaks, back-references): %.2f; with word/line edges too: %.2f'%(sum(bool(bad.search(p)) for p in data[f])/len(data[f]),sum(bool(odd.search(p)) for p in data[f])/len(data[f])))
END='<end>'
def bits(train,test,V,tok,smooth):
    uni=Counter();bi=defaultdict(Counter);store=[tok(p) for p in train]
    for t in store:
        prev='<s>'
        for w in t+[END]: uni[w]+=1;bi[prev][w]+=1;prev=w
    N=sum(uni.values());T=len(uni)
    base=lambda w: 2.0**(-7*(len(w)+1)) if w not in uni else 0
    def pu(w):  # Witten-Bell onto a spelled-out fallback, or a fixed share
        lam=N/(N+T) if smooth=='wb' else .95
        return lam*uni[w]/N+(1-lam)*(1/V if len(w)<=1 or w in uni or w.startswith('\\') else 2.0**(-6*(len(w)+1)))
    def pb(w,prev):
        c=bi.get(prev);
        if not c: return pu(w)
        n=sum(c.values());t=len(c);lam=n/(n+t) if smooth=='wb' else .7
        return lam*c[w]/n+(1-lam)*pu(w)
    res=[]
    for p in test:
        t=tok(p)
        lu=sum(math.log2(pu(w)) for w in t+[END]); lb=0;prev='<s>'
        for w in t+[END]: lb+=math.log2(pb(w,prev));prev=w
        pe=0
        for s in store:
            if s==t: pe+=.5/len(store)
            elif len(s)==len(t):
                d=[i for i in range(len(s)) if s[i]!=t[i]]
                if len(d)==1: pe+=.5/len(store)/len(s)/3*pu(t[d[0]])
            elif abs(len(s)-len(t))==1:
                a,b=(s,t) if len(s)<len(t) else (t,s)
                for i in range(len(b)):
                    if b[:i]+b[i+1:]==a:
                        pe+=.5/len(store)/(len(s)+1)/3*(pu(b[i]) if b is t else 1);break
        res.append(((len(t)+1)*math.log2(V),-lu,-math.log2(.5*2**lu+.5*pe) if .5*2**lu+.5*pe>0 else -lu+1,
                    -math.log2(2**lu/3+pe/3+2**lb/3) if 2**lu/3+pe/3+2**lb/3>0 else -max(lu,lb)+1.6,pe>0))
    return res
def summary(name,groups,tok,smooth):
    allr=[]
    V=len({w for g in groups for p in g for w in tok(p)}|set(map(chr,range(32,127))))+1
    for i,g in enumerate(groups):
        allr+=bits([p for j,h in enumerate(groups) if j!=i for p in h],g,V,tok,smooth)
    rest=[r for r in allr if not r[4]]
    m=lambda k:sum(r[k] for r in rest)
    print(f"{name:34s} {smooth} (A) stored/one edit {sum(r[4] for r in allr)/len(allr):.2f} | rest median bits: uniform {st.median(r[0] for r in rest):.0f} counts {st.median(r[1] for r in rest):.0f} mix {st.median(r[2] for r in rest):.0f} +follows {st.median(r[3] for r in rest):.0f} | (C) saving in total {1-m(3)/m(2):.2f}, median of patterns {st.median(1-r[3]/r[2] for r in rest):.2f}")
G=[data[f] for f in F]
for tn,tok in (('fine words',fine),('names as one word',coarse)):
    for s in ('wb','fixed'): summary('dev files, '+tn,G,tok,s)
# negative control: unrelated "languages": one supplied grammar, nothing shared but the syntax; literals dealt per domain
rng=random.Random(1)
def gen(al,d=0):
    n=rng.choice([1,2,2,3]);o=''
    for _ in range(n):
        r=rng.random()
        if d<2 and r<.3: o+=r'\%('+gen(al,d+1)+(r'\|'+gen(al,d+1) if rng.random()<.5 else '')+r'\)'+rng.choice(['','*',r'\=',r'\+'])
        else: o+=rng.choice(al+[r'\d',r'\x'])+rng.choice(['','','*',r'\+',r'\='])
    return o
for K in (3,40):
    C=[]
    for _ in range(K):
        al=rng.sample('abcdefghijklmnopqrstuvwxyz0123456789_.+-\'"#@',6)
        C.append(list(dict.fromkeys(gen(al) for _ in range(80))))
    for s in ('wb','fixed'): summary(f'CONTROL syntax only, {K} domains',C,fine,s)
