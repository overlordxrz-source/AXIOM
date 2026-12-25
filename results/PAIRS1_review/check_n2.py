# The number that decides, checked with ten lines and no search: keep these 19 groups, count rescued loops without a listed pair inside them.  Same for N1 with 19 pairs.
import own_check as o
g={int(l.split(' ')[1]):int(l.split(' ')[2]) for l in open(o.root+'wide_gen.txt') if l[:2]=='G '}; T=o.pooled(); C=o.companions()
sol={i:[tuple(sorted(g[int(a)] for a in p.split(','))) for p in t[1]] for i,t in T.items() if t[0]==2}
keep=[0,1,2,3,8,13,15,21,22,23,25,26,27,40,42,43,66,72,121]; left=[i for i,s in sol.items() if not any(a in keep and b in keep for a,b in s)]
print('kept groups',len(set(keep)),'which hold',sum(v in keep for v in g.values()),'companions | rescued',len(sol),'| left without a pair',len(left))
for k in keep: print('  group',k,'members',sum(v==k for v in g.values()),'|',C[k])
kp=[(0,13),(0,1),(0,3),(0,8),(0,2),(0,27),(0,22),(0,40),(0,25),(2,13),(15,15),(1,13),(0,21),(1,2),(38,39),(2,8),(3,8),(6,42),(0,43)]
print('N1: kept pairs',len(set(kp)),'| left',sum(not set(s)&set(kp) for s in sol.values()))
