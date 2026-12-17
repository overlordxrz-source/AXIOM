import sys; sys.path.insert(0,sys.argv[1]); from lib import *
from collections import Counter
U0=torch.tensor(I/N,dtype=torch.float32)
with torch.no_grad():
  for b in list(range(5500,5508))+[5520,5521,5530,5531]:
    q,R=body(b,'mid' if b>=5530 else 'rotor'); E=q.table(U0); print(b,'built symbols, no target training:',{t:round(float((answers(q,R['back'][0],PLACE[t],E)==LAW[t](I[:,None],I)).mean()),3) for t in LAW},'half as x+y+24:',round(float((answers(q,R['half'][0],'y',E)==(I[:,None]+I+24)%N).mean()),3))
rt=[r for r in fits if r['rel']=='back' and PLACE.get(r['table'])==r['comp'] and r['polished']['val']<.95]
c=Counter()
for r in rt:
    p=perm(r['table'],r['target']); f=np.rint(SYM[key(r)+'_U'].astype(float)[p]*N).astype(int)%N; raw=LAW[r['table']](I[:,None],I); h=(f[raw]==LAW[r['table']](f[:,None],f[None])).mean(); n=len(set(f))
    c[(round(r['polished']['val']*10)/10,'positions<=24' if n<=24 else 'more','hom>=.95' if h>=.95 else 'hom<.95')]+=1
print('rejected right-place tries: (val, distinct positions, fraction of table preserved by rounded positions)',sorted(c.items()))
