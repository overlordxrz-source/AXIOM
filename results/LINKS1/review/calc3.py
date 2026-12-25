import json,re,numpy as np
from scipy.stats import chi2,beta
exec(open('calc1.py').read().split("A=[c for c in dr")[0].split('\n',0)[0]) if False else None
D='/Users/overlord/Projects/AXIOM/results/LINKS1/'; S='/private/tmp/claude-501/s/723110316957/scratchpad/links/'
K={x['card']:x for x in json.load(open(S+'key.json'))}; J={n:{r['card']:r for r in json.load(open(D+f'judge_{n}.json'))} for n in 'ab'}; M=json.load(open(S+'review/mine.json'))
N=np.array([1866,296,486,909,567,1117,2448,291]); ex=np.array([55,63,54,53,48,38,49,48]); left=np.array([13,13,11,9,17,7,14,14]); dr=[c for c in K if K[c]['kind']=='drawn']
yes=lambda r:r['fields']==2 and r['own']==1 and r['claim']=='same'; wide=lambda r:r['fields']>=1 and r['own']==1 and r['claim']=='same'
A=[c for c in dr if yes(J['a'][c]) and yes(J['b'][c])]; B=sorted(set(A)|set(M['borderline_two_fields'])); W=[c for c in dr if wide(J['a'][c]) and wide(J['b'][c])]
def ff(cards,g):
    w=np.array([g[K[c]['phrase']]/K[c]['times'] for c in cards]); y=w.sum(); v=(w**2).sum(); m=g.max(); return f'{y:.0f} ({v/(2*y)*chi2.ppf(.025,2*y*y/v):.0f} to {(v+m*m)/(2*(y+m))*chi2.ppf(.975,2*(y+m)**2/(v+m*m)):.0f})'
G={'as reported N/70':N/70,'lost papers alike: N/exact':N/ex,'removed passages alike, per phrase: N/70*exact/left':N/70*ex/left,'removed alike, one common factor 408/98':N/70*408/98,'both alike, per phrase: N/left':N/left,'both alike, common factor 560/98':N/70*560/98}
for g,v in G.items(): print(g,'| both judges',ff(A,v),'| +borderline',ff(B,v),'| wide',ff(W,v))
print('sensitivity 5/6, 95%:',beta.ppf(.025,5,2).round(2),beta.ppf(.975,6,1).round(3),' false 0/8 upper',beta.ppf(.975,1,8).round(2))
# is the overshoot of 450 only an effect of the cautious interval? inversion with Poisson counts, shape as seen
rng=np.random.default_rng(3); R=200000
def inv(cards,g,grid):
    x=np.bincount([K[c]['phrase'] for c in cards],minlength=8); s=x*g/(x*g).sum(); t0=(x*g).sum(); ok=[]
    for tot in grid:
        T=(rng.poisson(tot*s/g,(R,8))*g).sum(1)
        if (T<=t0+1e-6).mean()>=.025: ok.append(tot)
    return round(t0),max(ok)
print('inversion upper ends: reported',inv(A,N/70,range(70,400,5)),' removed alike per phrase',inv(A,N/70*ex/left,range(280,1200,20)),' common factor',inv(A,N/70*408/98,range(280,1200,20)),' wide',inv(W,N/70,range(340,800,10)))
# worst shape for the reported result
best=0
for s in rng.dirichlet(np.full(8,.4),400):
    for tot in range(160,300,5):
        T=(rng.poisson(tot*s/(N/70),(20000,8))*(N/70)).sum(1)
        if (T<=67.38).mean()>=.025: best=max(best,tot)
print('largest true number still allowed over 400 random shapes:',best)
# coverage of Fay-Feuer in this design at a few truths
def cover(tot,s,R=20000):
    g=N/70; X=rng.poisson(tot*s/g,(R,8)); y=X@g; v=X@(g*g); m=g.max(); a=y+m; b=v+m*m; return (b/(2*a)*chi2.ppf(.975,2*a*a/b)>=tot).mean()
print('share of draws where the upper end is above the truth:',{t:cover(t,N/N.sum()).round(3) for t in(67,227,450)})
ST=[r'mathematic\w*\W+equivalen\w*',r'mathematic\w*\W+identi\w*',r'formal\w*\W+identi\w*',r'formal\w*\W+equivalen\w*',r'mathematic\w*\W+analog\w*',r'formal\w*\W+analog\w*',r'\bmapp?\w*\W+onto\b',r'same\W+mathematic\w*\W+structur\w*']
def text(w):
    d=w.get('abstract_inverted_index') or {}; return ' '.join(t for _,t in sorted((i,t) for t,I in d.items() for i in I))
raw={w['id']:w for k in range(8) for w in json.load(open(S+f'draw{k}.json'))['results']}
print('phrases (loose form) in the six accepted papers:',{c:sum(bool(re.search(x,(raw[K[c]['id']].get('title') or '')+' '+text(raw[K[c]['id']]),re.I)) for x in ST) for c in A})
print('identical free text in both judges (a,b fields):',sum(J['a'][c]['a']==J['b'][c]['a'] and J['a'][c]['b']==J['b'][c]['b'] and J['a'][c]['a']!='' for c in dr),'; shared identical and not empty',sum(J['a'][c]['shared']==J['b'][c]['shared']!='' for c in dr))
for c in A+['159']: print(c,[ (J[j][c]['a'],J[j][c]['b'],J[j][c]['shared']) for j in 'ab'])
