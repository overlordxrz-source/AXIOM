import numpy as np; rng=np.random.default_rng(6)
def ci(a,b): w=rng.multinomial(len(a),[1/len(a)]*len(a),10000); q=(w@a)/(w@b); return f'{a.mean()/b.mean():.3f} [{np.percentile(q,2.5):.3f}, {np.percentile(q,97.5):.3f}]'
for c in ('equal_words','full_words','full_pair','wide_words','wide_pair'):
    D={}
    for l in open(f'out2/{c}.txt'): x=l.split(); D.setdefault(x[4],[]).append(sum(map(float,x[6:])))
    T={a:np.array(v) for a,v in D.items()}; print(c,' '.join(f'{a} {v.mean():.0f}' for a,v in T.items()),'\n  ',' | '.join(f'{a}/{b} {ci(T[a],T[b])}' for a,b in (('parts','editw'),('R+parts','parts'),('R+edit','edit'),('R+editw','editw'),('parts','R+edit'),('R+parts','R+edit'),('parts','R+editw'),('R+parts','R+editw'),('R+whole','R+editw'),('R+wholemix','R+editwmix'))))
