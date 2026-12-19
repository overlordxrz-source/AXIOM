"""Count before build: per format kind, the fixed learner told x, on raw readings, on kernels, on PCA+expert. 16 and 64 answers,
new grammar rules. If raw ~ told x everywhere there is nothing for a learned representation to gain. No network involved."""
import sys, numpy as np; sys.path.insert(0,'experiments/x10'); import x10 as E
def table(F, keys, rng, reps=3):
    print(f"{'kind':12s}"+''.join(f'{k+"@"+str(c):>16s}' for c in (16,64) for k in ('raw','kernel','kernel_wide','pca_expert','told_x')))
    for n,mk in F.items():
        D={}
        for _ in range(reps):
            I=E.Inst(mk(rng),rng)
            for k in keys:
                a,b=E.X(rng,264),E.X(rng,264); y=(k(a)<k(b)).astype(float); f=E.arms(I,{},None,np.concatenate([a,b]))
                for c in (16,64):
                    for m,v in f.items(): D.setdefault((m,c),[]).append(np.mean((E.fixed(v[:c]-v[264:264+c],v[64:264]-v[328:],y[:c])>0)==(y[64:]>.5)))
        print(f'{n:12s}'+''.join(f'{100*np.mean(D[m,c]):16.1f}' for c in (16,64) for m in ('raw','kernel','kernel_wide','pca_expert','told_x')),flush=True)
if __name__=='__main__':
    rng=np.random.default_rng(99); held={'j':lambda x: E.P.HELD['johnson'](x)}; _,_,mid,_=E.rules(99,held); table(E.KINDS,mid,rng)
