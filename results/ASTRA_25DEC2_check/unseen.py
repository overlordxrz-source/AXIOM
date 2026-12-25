"""Astra's corrected statement on unseen triples: least share right on questions not seen in training, 32 registered runs.  Stream rebuilt with numpy, not with torch.  python3 unseen.py"""
import re,math,numpy as np
q=(np.random.RandomState(21).randint(0,2**32,(4000+1024*1200,4),dtype=np.uint32)%60).astype(np.int64); low=[]; off=0; ref={}
for l in open('results/ASTRA_25DEC/unseen.txt'):
    c=l.split()
    if c and c[0].startswith('r_') and 'seen' in l: ref.setdefault((c[0],c[1]),float(re.search(r'test questions seen ([\d.]+)',l)[1]))
for l in open('results/DING2/route1/moves.txt'):
    m=re.match(r'(r_\w+_\d+) \| task (dab|dbc) \| step 0.003 \| .95 after (\d+) .*end ([\d.]+)',l)
    if not m: continue
    col=(0,1,3) if m[2]=='dab' else (1,2,3); y=q[:,col[0]]*3600+q[:,col[1]]*60+q[:,col[2]]; n=4000+1024*int(m[3]); seen=int(np.isin(y[:4000],y[4000:n]).sum()); right=math.ceil(4000*(float(m[4])-.0005)); right=max(right,3800); low.append((max(0,right-seen)/(4000-seen),m[1],m[2],int(m[3]))); off=max(off,abs(seen/4000-ref.get((m[1],m[2]),9)))
low.sort(); print('runs',len(low),'| no positive bound',sum(v[0]==0 for v in low),'updates',[v[3] for v in low if v[0]==0],'| above .62:',sum(v[0]>.62 for v in low),'smallest',['%.4f'%v[0] for v in low if v[0]>0][:2],'| largest gap to the replay with torch %.4f'%off)
