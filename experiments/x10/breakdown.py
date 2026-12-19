"""POST HOC: 16 answers. Gain of many4+raw over the cell's best conventional arm, by blind format and by unfamiliar rule; headroom = told_x - that arm."""
import sys, numpy as np; sys.path.insert(0,'experiments/x10'); import score_x10 as S
R=S.load(sys.argv[1:]); n=R[0]['names']; ix=n.index; m=R[0]['meta']
def a(d,q,k): return 100*d['ok'][q][:,ix(k)].mean()
print('by blind format (familiar and unfamiliar structure together; control: best single conventional arm for that format)')
for j,f in enumerate(m['formats']):
    q=[(np.isin(d['S'],['familiar','unfamiliar']))&(d['F']=='unfamiliar')&(d['j']==j)&(d['c']==16) for d in R]; b=max(S.CONV,key=lambda k:np.mean([a(d,x,k) for d,x in zip(R,q)])); g=[a(d,x,'many4+raw')-a(d,x,b) for d,x in zip(R,q)]; print(f'  {f:20s} best {b:12s}{np.mean([a(d,x,b) for d,x in zip(R,q)]):6.1f}  gain {np.mean(g):+5.2f} +- {S.hw(g):.2f} ({np.sum(np.array(g)>0)}/{len(g)})  headroom {np.mean([a(d,x,"told_x")-a(d,x,b) for d,x in zip(R,q)]):+5.1f}')
print('by unfamiliar rule, familiar formats (control: kernel_wide)')
for i,r in enumerate(m['rules']):
    if r in S.NEAR: continue
    q=[(d['S']=='unfamiliar')&(d['F']=='familiar')&(d['i']==i)&(d['c']==16) for d in R]; g=[a(d,x,'many4+raw')-a(d,x,'kernel_wide') for d,x in zip(R,q)]; print(f'  {r:20s} gain {np.mean(g):+5.2f} +- {S.hw(g):.2f} ({np.sum(np.array(g)>0)}/{len(g)})')
print('by familiar format kind (familiar structure; control: raw)'); D={}
for d in R:
    for h,k in enumerate(d['meta']['few']): q=(d['S']=='familiar')&(d['F']=='familiar')&(d['j']//4==h)&(d['c']==16); D.setdefault(k,[]).append((a(d,q,'many4+raw')-a(d,q,'raw'),a(d,q,'told_x')-a(d,q,'raw')))
for k,v in D.items(): print(f'  {k:10s} gain {[round(x,1) for x,_ in v]}  headroom {[round(y,1) for _,y in v]}')
