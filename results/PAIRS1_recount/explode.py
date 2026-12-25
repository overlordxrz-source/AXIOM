# exploding loops, in whole numbers of unlimited size: how many are the same loop as a listed one, how many have exactly the answers of a helper-free loop on all lists of 0 to G items
import sys,itertools
sys.path.insert(0,'/Users/overlord/Projects/AXIOM/results/PAIRS1_check2_prog'); sys.argv=sys.argv
from cmpown2 import P
f,items,G=sys.argv[1],[int(x) for x in sys.argv[2].split(',')],int(sys.argv[3]); M=(1<<64)-1
def fp(r):
    a,b=0x243F6A8885A308D3,0x13198A2E03707344
    for x in r:
        a=((a^(x+1))*0xFF51AFD7ED558CCD)&M; a^=a>>32; b=((b+x+7)*0xC4CEB9FE1A85EC53)&M; b^=b>>29
    return '%016x%016x'%(a,b)
def tab(t):
    p=P(t); lev=[p.start()]; out=[lev[0][0]]
    for _ in range(G): lev=[p.step(s,x) for s in lev for x in items]; out+=[s[0] for s in lev]
    return out
u0=sum(len(items)**k for k in range(3))
def part(o): m={}; return tuple(m.setdefault(z,len(m)) for z in o[u0:])
Q=set(); L=[]; F=[]
for l in open(f):
    k,s=l.rstrip('\n').split('\t'); (Q.add(s) if k=='Q' else (L if k=='LOOP' else F).append(s))
FT=[tab(s) for s in F]; Fv={tuple(o) for o in FT}; Fp={part(o) for o in FT}; cls={}
for s in L:
    o=tab(s); r=part(o); c=cls.setdefault(r,[s,False,0]); c[1]|=tuple(o) in Fv; c[2]+=1
inQ=[r for r in cls if fp(r) in Q]; new=[r for r in cls if fp(r) not in Q]
print('exploding writings',len(L),'different',len(cls),'among the listed loops',len(inQ),'new',len(new),'| of the new ones: a writing with exactly the answers of a helper-free (exploding) loop',sum(cls[r][1] for r in new),', same lists told apart as such a loop',sum(r in Fp for r in new))
for r in new:
    if cls[r][1]: print('   ',cls[r][0])
