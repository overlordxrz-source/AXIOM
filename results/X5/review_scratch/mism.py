"""Are the 59 recount differences float ties? Compare my forward with torch's and look at the top-two margin at the cells that differ."""
import sys; sys.path.insert(0,sys.argv[1]); from lib import *
from collections import Counter
X_=torch.arange(N).repeat_interleave(N); Y_=torch.arange(N).repeat(N)
def ref(q,R,c,E):
    n=q.net; RE=R(E) if c!='none' else E; h=torch.stack([E[X_],(RE if c=='y' else E)[Y_],n.eq.expand(N*N,-1)],1)+n.pos; h=h+n.attn(h,h,h,need_weights=False)[0]; h=h+n.mlp(h); return h[:,2]@(RE if c=='z' else E).T
cells=0; bad=0; marg=[]; mis=Counter(); dist=[]
with torch.no_grad():
  for r in fits+ctl:
    q,Rs=body(r['body'],r['source']); R=Rs[r['rel']][0]; U=torch.tensor(SYM[key(r)+'_U']); T=table(r['table'],r['target']); g,v,u=split(r['target'])
    for nm,E,lv,lu in (('E',torch.tensor(SYM[key(r)+'_E']),r['val'],r['unmirrored']),('U',q.table(U),r['polished']['val'],r['polished']['unmirrored'])):
        L=ref(q,R,r['comp'],E); a=L.argmax(1).numpy().reshape(N,N); bad+=abs((a==T)[v].mean()-lv)>1e-6 or abs((a==T)[u].mean()-lu)>1e-6
        b=answers(q,R,r['comp'],E); d=(a!=b).ravel()
        if d.any(): t=L[torch.tensor(d)].topk(2).values; marg+=list((t[:,0]-t[:,1]).numpy()); mis[nm]+=int(d.sum())
print('torch attention path: fits off log',bad,'| cells where the two paths differ',mis,'| largest top-two margin there',max(marg),'typical logit scale',float(L.abs().max()))
