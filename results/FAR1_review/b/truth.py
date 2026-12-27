"""What of the notes is true in the puzzle? Read from the puzzle texts (not from the key's permutations). Key only for k, m, arm, world.
For every world and button, n = 1..18 (mixture a + n b mod 19), and n = 'b' (b alone), n = 0 (a alone):
 kept:   next mixture = present mixture on all 361 entries
 own:    next mixture is a function of the present mixture alone ("neither affecting the other", "evolves by itself")
 line:   lab test over all 361 starts, one button pressed again and again: (previous + next) = c * present for one c (mod 19), a line through zero
 run:    the same test on ONE run: the start of the puzzle, the same button pressed 24 times (one table of measurements)
 mixed:  the same test on one run of 60 random presses of all four buttons"""
import json,re,random
p=19
K=[x for x in json.load(open('results/FAR1/key.json')) if x['arm']=='own']
def read(i):
    t=open(f'results/FAR1/texts/{i}.txt').read(); G={}
    for c in 'ABCD':
        blk=t.split(f'Button {c}\n')[1].split('\n\n')[0]; g={}
        for l in blk.splitlines():
            a=int(re.match(r'a=(\d+):',l)[1])
            for b,e in enumerate(l.split(': ')[1].split(' | ')): g[a,b]=tuple(map(int,e.split(',')))
        assert len(g)==361; G[c]=g
    s=re.search(r'now shows a=(\d+), b=(\d+)',t); return G,(int(s[1]),int(s[2]))
N=[0]+list(range(1,19))+['b']
mix=lambda s,n: s[1] if n=='b' else (s[0]+n*s[1])%p
def line(tr):   # tr: list of (prev+next, present)
    return [c for c in range(p) if all((y-c*x)%p==0 for y,x in tr)]
tot={}
def add(k,ok): u=tot.setdefault(k,[0,0]); u[0]+=ok; u[1]+=1
r=random.Random(1); prop=[0,0]; detail=[]
for x in sorted(K,key=lambda x:x['world']):
    G,st=read(x['id']); k,m=x['k'],x['m']
    for c in 'ABCD':
        g=G[c]; keptn=m if x['part'][c]=='x' else k; moved=k+m-keptn
        kept=[n for n in N if all(mix(g[s],n)==mix(s,n) for s in g)]
        own=[]
        for n in N:
            f={}; own+= [n] if all(f.setdefault(mix(s,n),mix(g[s],n))==mix(g[s],n) for s in g) else []
        ln=[n for n in N if line([((mix(s,n)+mix(g[g[s]],n))%p,mix(g[s],n)) for s in g])]
        lc=[line([((mix(s,n)+mix(g[g[s]],n))%p,mix(g[s],n)) for s in g]) for n in ln]
        s=st; run=[s]
        for _ in range(24): s=g[s]; run.append(s)
        rn=[n for n in N if line([((mix(run[i-1],n)+mix(run[i+1],n))%p,mix(run[i],n)) for i in range(1,24)])]
        add('kept exactly the true one',kept==[keptn]); add('goes by itself: exactly k and m',sorted(map(str,own))==sorted(map(str,[k,m])))
        add('lab line, all starts, one button: exactly the kept one',ln==[keptn]); add('  slope 2 (constant)',lc==[[2]])
        add('lab line on one run of one button: exactly the kept one',rn==[keptn]); add('  one run: kept one among those that pass',keptn in rn); add('  one run: all pass (fixed point, "no test")',len(rn)==len(N))
        add('  one run: moved mixture passes',moved in rn)
        detail.append((x['world'],c,keptn,rn if len(rn)<20 else 'all'))
        d={((g[s][0]-s[0])%p,(g[s][1]-s[1])%p) for s in g}-{(0,0)}
        dirs={(v*pow(u,-1,p))%p if u else 'inf' for u,v in d}; prop[0]+=len(dirs)==1; prop[1]+=1
    s=st; run=[s]
    for _ in range(60): s=G[r.choice('ABCD')][s]; run.append(s)
    for n in (k,m): add('mixed run: a true mixture passes the line test',bool(line([((mix(run[i-1],n)+mix(run[i+1],n))%p,mix(run[i],n)) for i in range(1,60)])))
for k,v in tot.items(): print(f'{v[0]:3} of {v[1]:3}  {k}')
print(f'{prop[0]} of {prop[1]}  each button changes a and b in one fixed proportion (all entries that change)')
print('one run, world, button, kept, n that pass:'); print(detail)
s=lambda n:n if n<=9 else n-19
print('signs of k and m written -9..9:',[(s(x['k']),s(x['m'])) for x in sorted(K,key=lambda x:x['world'])],'opposite in',sum(s(x['k'])*s(x['m'])<0 for x in K),'of 12')
