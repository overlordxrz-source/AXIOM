"""Saved predictions. Real labels are loaded only after both planted modes and null."""
from pathlib import Path
import numpy as np
root=Path('scratch/lost2/read')
def score(mode,threshold):
    print(mode, 'agreement', threshold,'| n fire changed gains losses net-last net-A last-accuracy A-accuracy')
    stats=[]
    for k in ('ratio','rest','digit','count'):
        with np.load(root/f'{mode}_{k}.npz') as raw:
            y,P,A,W=[raw[k+'/'+name] for name in ('y','P','A','W')]
        assert P.shape==(9,len(y),10) and A.shape==P[0].shape
        assert np.isfinite(P).all() and np.allclose(P.sum(2),1,atol=1e-5)
        votes=np.eye(10)[P[1:6].argmax(2)].sum(0)
        fire=votes.max(1)>=threshold
        last=P[-1].argmax(1); base=A.argmax(1)
        guess=np.where(fire,votes.argmax(1),last)
        gains=(guess==y)&(last!=y); losses=(last==y)&(guess!=y)
        row=np.array([(gains.sum()-losses.sum())/len(y),np.mean(guess==y)-np.mean(base==y),np.mean(last==y),np.mean(base==y)])
        stats.append(row)
        print(k,len(y),sum(fire),sum(guess!=last),sum(gains),sum(losses),*row.round(5))
    mean=np.mean(stats,0)
    print('macro',*mean.round(6))
    return mean[0]
if __name__=='__main__':
    for threshold in (5,3):
        null,lost,said=[score(mode,threshold) for mode in ('null','lost','said')]
        print('controls',bool(lost>.01 and null<.01 and said<.01))
        score('real',threshold)
