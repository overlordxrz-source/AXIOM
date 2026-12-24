"""python3 inside_near.py FOLDER : of the wrong answers on unseen questions, how many are the right answer's next neighbour on the circle (one step off)? and when does "within one step" come, against "right"? Replays written by follow.py."""
import numpy as np,glob,re,sys
P=59
for p in (1,0):
    rows=[]
    for f in sorted(glob.glob(sys.argv[1]+'/s*_q11_l0_p%d.npz'%p)):
        d=np.load(f)
        if 'miss' not in d: continue
        s=int(re.search(r's(\d+)_',f)[1]); t=d['t']; m=d['miss'].astype(int)[:,d['unseen']]%P; acc=(m==0).mean(1); nb=((m==1)|(m==P-1)).mean(1); g=lambda v,z:int(t[np.argmax(v>=z)]) if (v>=z).any() else -1
        F=np.clip(np.fft.rfft(d['mun'][-1]).real[1:],0,None); w=int(F.argmax())+1; dw=(m*w)%P; wv=((m!=0)&(np.minimum(dw,P-dw)<=2)&(m!=1)&(m!=P-1)).mean(1); two=[wv[np.argmax(acc>=z)]/max(1e-9,1-acc[np.argmax(acc>=z)]) if (acc>=z).any() else np.nan for z in (.1,.5,.8)]
        one=[nb[np.argmax(acc>=z)]/max(1e-9,1-acc[np.argmax(acc>=z)]) if (acc>=z).any() else np.nan for z in (.1,.5,.8)]
        rows.append((s,int(d['jump']),g(acc,.1),g(acc,.5),g(acc,.95),g(acc+nb,.1),g(acc+nb,.5),g(acc+nb,.95),*one,*two))
        if p: print(s,'95%% right at %5d | half right at %5d, half within one step at %5d | one step off, of the wrong answers, when 10/50/80%% are right: %.2f %.2f %.2f | elsewhere, but at most two steps off on the winning wave: %.2f %.2f %.2f'%(rows[-1][1],rows[-1][3],rows[-1][6],*one,*two))
    r=np.array(rows,float); print('PRACTICE' if p else 'NO PRACTICE','networks',len(r),'| median update for 10/50/95%% right: %.0f %.0f %.0f | within one step: %.0f %.0f %.0f | one step off, of the wrong answers, at 10/50/80%% right: %.2f %.2f %.2f (blind guessing: %.3f) | elsewhere, within two steps on the winning wave: %.2f %.2f %.2f (blind: %.3f)'%(*np.median(r[:,2:8],0),*np.nanmean(r[:,8:11],0),2/58,*np.nanmean(r[:,11:],0),4/58))
