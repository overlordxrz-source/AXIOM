"""Two more controls. (1) fixed proportion of change and the lab line over ALL starts, on 48 random permutations (should never pass). (2) words in the notes."""
import json,random,sys,io,contextlib
sys.path.insert(0,'results/FAR1_review/b')
with contextlib.redirect_stdout(io.StringIO()): import truth as T
r=random.Random(11); p=19; S=[(a,b) for a in range(p) for b in range(p)]; prop=ln=0
for _ in range(48):
    P=S[:]; r.shuffle(P); h=dict(zip(S,P))
    d={((h[s][0]-s[0])%p,(h[s][1]-s[1])%p) for s in S}-{(0,0)}; prop+=len({v*pow(u,-1,p)%p if u else 'inf' for u,v in d})==1
    ln+=sum(bool(T.line([((T.mix(s,n)+T.mix(h[h[s]],n))%p,T.mix(h[s],n)) for s in S])) for n in range(1,19))
print('random permutations: one fixed proportion',prop,'of 48; lab line over all starts',ln,'of',48*18)
N=json.load(open('results/FAR1/notes.json'))
for w in ('normal mode','eigen','linear','modul','remainder','whole number','add','push','force','ratio','proportion','shape'):
    print(w,{s:[f'{k}{i+1}' for i,q in enumerate(N[s]) for k in q if w in q[k].lower()] for s in ('unlike','identical')})
