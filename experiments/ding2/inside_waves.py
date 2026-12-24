import numpy as np,glob,re
def waves(m): return np.fft.rfft(m,axis=-1).real[...,1:]*2/59
R={}
for f in sorted(glob.glob('scratch/ding2/follow/s*_q11_l0_p*.npz')):
    s,p=map(int,re.match(r'.*/s(\d+)_q11_l0_p(\d)',f).groups()); d=np.load(f); R[s,p]=d
for p in (1,0):
    print('PRACTICE' if p else 'NO PRACTICE','| network, jump, first update with acc>=.10/.50/.80 | waves of the unseen profile at the end (share)')
    for (s,q),d in sorted(R.items()):
        if q!=p: continue
        t=d['t']; acc=d['v'][:,0]; F=waves(d['mun'])[-1]; F=np.clip(F,0,None); sh=F/F.sum(); o=np.argsort(-sh)[:6]
        w=[t[np.argmax(acc>=a)] if (acc>=a).any() else -1 for a in (.1,.5,.8)]
        print(s,'%5d'%d['jump'],'| %5d %5d %5d |'%tuple(w),'  '.join('%d:%.2f'%(k+1,sh[k]) for k in o if sh[k]>.03))
