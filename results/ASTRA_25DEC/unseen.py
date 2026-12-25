"""Point 3: least share right on triples never seen in the new training, per logged run.  Draws replayed with the generator calls of move() (seed 21: 4,000 test rows, then 1,024 rows per update).  No network is run.
Assumed: this torch gives the same random stream as at the time of the runs.   python3 unseen.py"""
import re,math,statistics as S,torch; torch.set_num_threads(1)
print('torch',torch.__version__); g=torch.Generator().manual_seed(21); q=torch.randint(60,(4000,4),generator=g); CAP=3000
tr=torch.cat([torch.randint(60,(1024,4),generator=g) for _ in range(CAP)])          # 3,072,000 rows in order
key=lambda x,c:x[:,c[0]]*3600+x[:,c[1]]*60+x[:,c[2]]
COL={'dab':(0,1,3),'abd':(0,1,3),'dbc':(1,2,3),'bcd':(1,2,3),'dac':(0,2,3)}; FI={}
for c in set(COL.values()):
    k=key(tr,c); f=torch.full((216000,),10**9); up=torch.arange(len(k))//1024+1; f.scatter_reduce_(0,k,up,'amin'); FI[c]=(f,f[key(q,c)])      # update at which each triple is first seen
k4=lambda x:key(x,(0,1,2))*60+x[:,3]
def show(files,tasks,step):
    rows=[]
    for f in files:
        for l in open(f):
            m=re.match(r'(\S+) \| task (\w+) \| step (\S+) \| .95 after (\w+) \| .5 after \w+ \| end ([\d.]+)',l)
            if not m or m[2] not in tasks or m[3]!=step: continue
            t=CAP if m[4]=='None' else int(m[4]); a,b=FI[COL[m[2]]]; seen=(b<=t).float().mean().item(); cov=(a<=t).float().mean().item(); right=float(m[5])-.0005; lo=max(0,(right-seen)/(1-seen)) if seen<1 else 0
            rows.append((m[1],m[2],t,cov,1-(1-1/216000)**(1024*t),seen,right+.0005,lo))
    return rows
R='../DING2/'
for name,fs,ts,st in (('ROUTE1 d in front, step .003',[R+'route1/moves.txt'],('dab','dbc'),'0.003'),('ROUTE1 neutral dac, step .003',[R+'route1/moves.txt'],('dac',),'0.003'),('mirrored, d at the end',[R+'route/mirror_a.txt',R+'route/mirror_b.txt'],('abd','bcd'),'0.003'),('untrained start',[R+'route1/fresh.txt'],('dab','dbc','dac'),'0.003')):
    z=show(fs,ts,st); print('==',name,'runs',len(z))
    if name!='untrained start' and 'neutral' not in name:
        for r in z: print('  %-8s %s stop %4d | all triples seen %.3f (formula %.3f) | test questions seen %.3f | right %.3f | least right on unseen %.3f'%r)
    b=[r[7] for r in z]; print('  bound above .5 in',sum(x>.5 for x in b),'above .8 in',sum(x>.8 for x in b),'above .9 in',sum(x>.9 for x in b),'zero in',sum(x==0 for x in b),'of',len(b),'| median %.3f'%(S.median(b) if b else 0),'| largest gap formula against replay %.4f'%max(abs(r[3]-r[4]) for r in z) if z else '')
    for a in ('ab','bc'):
        for t in ts:
            y=[r for r in z if r[0].startswith('r_'+a) and r[1]==t]
            if y: print('   arm',a,t,'least right on unseen, median %.3f, lowest %.3f, highest %.3f, zero in %d of %d'%(S.median(r[7] for r in y),min(r[7] for r in y),max(r[7] for r in y),sum(r[7]==0 for r in y),len(y)))
# short practice of the two arms, own copy of the drawing rule of train_route (not its random stream): is it one bank in another order?
g=torch.Generator().manual_seed(1); H=512; P=10000; one=torch.randint(60,(P*H,4),generator=g); two=torch.randint(60,(P*H,4),generator=g); pr=lambda x,i:x[:,i]*60+x[:,i+1]
A,B=pr(one,0),pr(two,0); ca,cb=torch.bincount(A,minlength=3600),torch.bincount(B,minlength=3600)   # pairs ab: arm ab practises them in phase 1 (rows one), arm bc in phase 2 (rows two)
print('== short ab practice: rows per phase',P*H,'| same pair at the same place in both arms: %.4f (chance %.4f)'%((A==B).float().mean().item(),1/3600),'| copies of each pair: arm ab %d to %d, arm bc %d to %d'%(ca.min(),ca.max(),cb.min(),cb.max()),'| same multiset:',bool((ca==cb).all()),'| total difference %.3f%% of the rows'%(50*(ca-cb).abs().sum().item()/(P*H)))
