import json,re,sys,collections,numpy as np
from scipy.stats import chi2
sys.dont_write_bytecode=True; sys.path.insert(0,'/Users/overlord/Projects/AXIOM/experiments/oeis')
from words import reserved
S='/private/tmp/claude-501/s/723110316957/scratchpad/links/'; D='/Users/overlord/Projects/AXIOM/results/LINKS1/'
P=['mathematically equivalent to','mathematically identical to','formally identical to','formally equivalent to','mathematical analogy','formal analogy','can be mapped onto','same mathematical structure']
def text(w):
    d=w.get('abstract_inverted_index') or {}; return re.sub(r'\s+',' ',' '.join(t for _,t in sorted((i,t) for t,I in d.items() for i in I)))
def passage(w,ph):
    r=re.compile(r'\b'+re.escape(ph).replace(r'\ ',r'[\s-]+')+r'\b',re.I); t=re.sub(r'<[^>]+>','',w.get('title') or ''); a=re.sub(r'<[^>]+>','',text(w)); Z=re.split(r'(?<=[.!?])\s+(?=[A-Z(])',a)
    for i,z in enumerate(Z):
        if r.search(z): return t,' '.join(Z[max(0,i-1):i+2])
    return (t,a[:300]) if r.search(t) else None
K={x['card']:x for x in json.load(open(S+'key.json'))}; card={x['id']:c for c,x in K.items() if x['kind']=='drawn'}
occ=collections.defaultdict(list)
for k,ph in enumerate(P):
    for w in json.load(open(S+f'draw{k}.json'))['results']:
        p=passage(w,ph)
        if p: occ[w['id']].append((k,bool(reserved(p[0]+' . '+p[1]))))
print('papers with an exact passage under two phrases (phrase, removed?), card:',[(v,card.get(i)) for i,v in occ.items() if len(v)>1])
N=np.array([1866,296,486,909,567,1117,2448,291]); ex=np.array([55,63,54,53,48,38,49,48]); left=np.array([13,13,11,9,17,7,14,14])
J={n:{r['card']:r for r in json.load(open(D+f'judge_{n}.json'))} for n in 'ab'}; M=json.load(open(S+'review/mine.json'))
ma={'mathematics','statistics'}
def ff(C,g):
    w=np.array([g[K[c]['phrase']]/K[c]['times'] for c in C]); y=w.sum(); v=(w**2).sum(); m=g.max(); return f'{len(C)} cards {y:.0f} ({v/(2*y)*chi2.ppf(.025,2*y*y/v):.0f} to {(v+m*m)/(2*(y+m))*chi2.ppf(.975,2*(y+m)**2/(v+m*m)):.0f})'
wide=lambda r:r['fields']>=1 and r['own']==1 and r['claim']=='same'
W=[c for c in card.values() if wide(J['a'][c]) and wide(J['b'][c])]
pure=[c for c in W if K[c] and any(({J[j][c]['field_a'],J[j][c]['field_b']}&ma) for j in 'ab')]
W2=[c for c in W if c not in pure]; print('left out because a side is mathematics or statistics:',sorted(pure))
mw=sorted(set(M['strict'])|{'179'}|set(M['wide_one_field_two_areas_same_own'])); mw2=[c for c in mw if c not in pure]
rng=np.random.default_rng(3)
def inv(C,g):
    x=np.bincount([K[c]['phrase'] for c in C],minlength=8).astype(float); s=x*g/(x*g).sum(); t0=(x*g).sum(); ok=[t for t in range(int(t0)//10*10,900,10) if ((rng.poisson(t*s/g,(100000,8))*g).sum(1)<=t0+1e-6).mean()>=.025]; return max(ok)
for nm,C in(('wide, all of fields=1',W),('wide, two areas of one field only',W2),('  the same without 159',[c for c in W2 if c!='159']),('my wide list without mathematics/statistics',mw2)):
    print(nm,'|',ff(C,N/70),'| less cautious upper',inv(C,N/70),'| lost papers alike',ff(C,N/ex),'| removed alike',ff(C,N/70*ex/left))
print('159: ',[(J[j]['159']['fields'],J[j]['159']['field_a'],J[j]['159']['field_b']) for j in 'ab'])
