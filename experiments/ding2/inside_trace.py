# is the later winner already visible in the tables before the first direct question? exploratory, ceiling measures
import numpy as np,glob,re
def waves(m): return np.fft.rfft(m,axis=-1).real[...,1:]*2/59
R={}
for f in sorted(glob.glob('scratch/ding2/follow/s*_q11_l0_p*.npz')):
    s,p=map(int,re.match(r'.*/s(\d+)_q11_l0_p(\d)',f).groups()); R[s,p]=np.load(f)
rank=lambda v,w:int((v>v[w]).sum())+1
for p in (1,0):
    rows=[]
    for (s,q),d in sorted(R.items()):
        if q!=p: continue
        F=np.clip(waves(d['mun'])[-1],0,None); w=int(F.argmax()); W=[i for i in np.argsort(-F) if F[i]>.1*F.sum()]
        x,k,o=d['ex'][0],d['ek'][0],d['eo'][0]; pr=x*o*k if p==0 else x*o
        rows.append((s,w+1,rank(x,w),rank(o,w),rank(k,w),rank(pr,w),np.mean([rank(pr,i) for i in W]),len(W)))
        if p==1: print(s,'winner',w+1,'| rank of the winner in x %d, out %d, k %d, x*out %d'%rows[-1][2:6],'| strongest in x*out:',[int(i)+1 for i in np.argsort(-(x*o))[:5]],'| x power of waves 1-7 over the average:',' '.join('%.1f'%z for z in x[:7]/x.mean()),'| out:',' '.join('%.1f'%z for z in o[:7]/o.mean()))
    r=np.array(rows,float); print('practice' if p else 'no practice','| mean rank of the winner among 29 (chance 15): x %.1f out %.1f k %.1f product %.1f | winner is the strongest in the product: %d of %d | all winners above 10%%: mean rank %.1f, mean number %.1f'%(*r[:,2:6].mean(0),(r[:,5]==1).sum(),len(r),r[:,6].mean(),r[:,7].mean()))
