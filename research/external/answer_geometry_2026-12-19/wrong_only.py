"""After seeing the PC1 results, check how much survives on incorrect trials,
including a stricter comparison within each identical wrong guess. Fit the axis
using one-step states. Estimate no parameters on six-step expressions.
Run after posthoc.py. Ten runs use at most two processes.
"""
from experiment import *
from multiprocessing import Pool
def check(pair):
    w,s=pair
    T=table(w=='scrambled')
    weights={}
    # Capture weights for this initialization by reusing the training loop.
    # The snapshot helper normally saves only seed zero.
    import experiment
    orig=experiment.measure
    def record(P,T,episodes,step,seed,world):
        if step==STEPS: weights['p']=[p.copy() for p in P]
        return orig(P,T,episodes,step,seed,world)
    experiment.measure=record
    try: final=list(train(s,w,{},{}))[-1]
    finally: experiment.measure=orig
    E,U,W,V=weights['p']
    a,m=np.where(T>=0)
    x=np.tanh(E[a]@W+U[m])
    axis=np.linalg.svd(x-x.mean(0),full_matrices=False)[2][0]
    if np.corrcoef(x@axis,T[a,m])[0,1]<0: axis=-axis
    states,moves=paths(T,6)
    h=E[states[:,0]]
    for op in moves.T:h=np.tanh(h@W+U[op])
    logits=h@V
    out=logits.argmax(1)
    y=states[:,-1]
    wrong=out!=y
    assert wrong.sum()==final['wrong6']
    # All distinct-truth unordered pairs of wrong trials sharing a top output.
    # "Predicted value" baseline knows numeric order and uses all class probabilities.
    p=np.exp(logits-logits.max(1,keepdims=True))
    weighted=p@np.arange(N)/p.sum(1)
    score=np.zeros(2)
    count=0
    for answer in range(N):
        ids=np.flatnonzero(wrong & (out==answer))
        i,j=np.triu_indices(len(ids),1)
        i,j=ids[i],ids[j]
        sign=np.sign(y[i]-y[j])
        for a,z in enumerate([h@axis,weighted]):
            score[a]+=(np.sign(z[i]-z[j])*sign).sum()
        count+=int(np.count_nonzero(sign))
    score=.5+.5*score/count
    return dict(world=w,seed=s,wrong=int(wrong.sum()),rho_wrong=spearmanr(h[wrong]@axis,y[wrong]).statistic,
                rho_guess_wrong=spearmanr(out[wrong],y[wrong]).statistic,usable_pairs=count,
                PC1_order=score[0],output_mean_order=score[1])
if __name__=='__main__':
    with Pool(2) as pool:rows=pool.map(check,[(w,s) for w in ('arithmetic','scrambled') for s in SEEDS])
    with (OUT/'wrong_only.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for k in (0,5):print(rows[k]['world'],{key:np.mean([r[key] for r in rows[k:k+5]]) for key in list(rows[0])[2:]})
