"""N1, N2 and A of the reader (whole way through judge, grouping included) against own_left.cpp (plain enumeration of every choice; own branch and bound).  python3 -B cmp_left.py"""
import sys,random,subprocess,itertools as it; sys.dont_write_bytecode=True
import pairs_read_copy as P
R=random.Random(20261225); Q=lambda *a:None; bad=0; rows=0; grouped=0; same=0; tested={}
def own(keep,C,g,sol):
    t='%d %d %s %d\n'%(keep,C,' '.join(map(str,g)),len(sol))+'\n'.join('1 %d %s'%(len(s),' '.join('%d %d'%p for p in s)) for s in sol)
    return tuple(map(int,subprocess.run(['./own_left'],input=t,capture_output=True,text=True).stdout.split()))
def one(tag,keep,C,g,sol):
    global bad,rows,grouped,same
    P.left.__defaults__=(keep,60,1); r=P.judge(tag,C,[2]*len(sol),sol,g,out=Q,limit=60); P.left.__defaults__=(19,600,1); o=own(keep,C,g,sol)
    ok=(o[0]<0 or r['N1'][:2]==(o[0],)*2) and (o[1]<0 or r['N2'][:2]==(o[1],)*2) and r['A']==(o[2],)*2
    rows+=1; bad+=not ok; grouped+=len(set(g))<C; same+=any(g[a]==g[b] for s in sol for a,b in s); tested.setdefault(tag,[]).append((r['N1'][0],r['N2'][0],r['A'][0]))
    if not ok: print('DIFFERENT',tag,keep,r['N1'],r['N2'],r['A'],'own',o)
def groups(C,m):
    g=list(range(C))
    for a in range(1,C):
        if R.random()<m: g[a]=g[R.randrange(a)]
    return g
for t in range(60):                                      # small tables, 2 to 5 kept
    C=R.randint(8,13); g=groups(C,[0,.3,.5][t%3]); one('small',R.randint(2,5),C,g,[{tuple(sorted(R.sample(range(C),2))) for _ in range(R.randint(1,4))} for _ in range(R.randint(15,60))])
for t in range(16):                                      # the real number kept, 19: 21 to 25 groups, up to 26 pairs
    C=34; g=[i if i<23 else R.randrange(23) for i in range(C)] if t%2 else list(range(24))+[R.randrange(24) for _ in range(10)]
    pool=[tuple(sorted(R.sample(range(C),2))) for _ in range(26)]; w=[1/(1+i)**(t%4/2) for i in range(26)]
    one('19 kept',19,C,g,[{x for x in R.choices(pool,w,k=R.randint(1,3))} for _ in range(R.randint(150,400))])
print('tables',rows,'| with near copies',grouped,'| with a valid pair inside one group',same,'| different',bad)
for k,v in tested.items(): print(k,'(N1, N2, A):',v[:20])
