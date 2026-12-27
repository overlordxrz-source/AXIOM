import json,glob,re,pickle,collections,os
from math import comb
D='/Users/overlord/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/'
info,seen=pickle.load(open('texts.pkl','rb')); N=json.load(open('../../FAR1/notes.json')); P=19
# 1. was any of the 60 ids tried in another run
hits=collections.Counter()
for f in glob.glob(D+'*/agent-*.jsonl'):
    try: d=json.loads(open(f).readline())
    except Exception: continue
    c=(d.get('message') or {}).get('content')
    m=re.search(r'/([A-Z]{6})\.txt',c) if isinstance(c,str) else None
    if m and m[1] in info: hits[f.split('/')[-2]]+=1
print('runs that touched any of the 60 ids',dict(hits))
# 2. words in the notes
for a in ('general','student','laboratory'): print(a,'writers whose note has linear/affine',[v+1 for v in range(4) if re.search('linear|affine',N['unlike'][v][a].lower())],'has add/added/sum/combination',[v+1 for v in range(4) if re.search(r'\badd|\bsum\b|combin',N['unlike'][v][a].lower())])
print('control, writers with linear/affine',[v+1 for v in range(4) if re.search('linear|affine',N['identical'][v]['other'].lower())])
# 3. Fisher exact, short tries
R=json.load(open('rows.json'))
far=[r for r in R if r['arm'] in('general','student','laboratory')]; rest=[r for r in R if r['arm'] in('other','own')]; ctl=[r for r in R if r['arm']=='other']
def fisher(a,n,b,m):
    k=a+b; T=comb(n+m,k); Q=lambda x: comb(n,x)*comb(m,k-x)/T; return sum(Q(x) for x in range(max(0,k-m),min(n,k)+1) if Q(x)<=Q(a)*1.0000001)
for lim in (5000,11000,16000):
    a=sum(r['tok']<lim for r in far); b=sum(r['tok']<lim for r in rest); c=sum(r['tok']<lim for r in ctl); print('under',lim,'far',a,'of 36, own+control',b,'of 24, p',round(fisher(a,36,b,24),4),'; control alone',c,'of 12, p',round(fisher(a,36,c,12),4))
# 4. the laboratory notes' test on the tables, one button pressed again and again: previous + next = s*present + c for all states?
res=collections.Counter(); done=set()
for i,x in info.items():
    if x['base'] in done: continue
    done.add(x['base'])
    for c,T in x['tabs'].items():
        inv={v:k for k,v in T.items()}; kept=x['kept'][c][1][0]; other=[q for p,k in x['kept'].values() for q in k if q!=kept][0]
        for q in [(1,n) for n in range(P)]+[(0,1)]:
            f=lambda z:(q[0]*z[0]+q[1]*z[1])%P; line=False
            for s in range(P):
                o={(f(inv[z])+f(T[z])-s*f(z))%P for z in T}
                if len(o)==1: line=(s,o.pop()); break
            kind='kept by this button' if q==kept else 'other true mixture (moved by this button)' if q==other else 'a false mixture'
            res[kind,bool(line),line if line else None]+=1
print('laboratory test under repeated presses of one button (48 buttons in 12 worlds):')
for k,v in sorted(res.items(),key=str): print('  ',k,v)
