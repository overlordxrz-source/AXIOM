import glob,sys,numpy as np
rng=np.random.default_rng(5); W=None
def ci(a,b,n=10000):
    w=rng.multinomial(len(a),[1/len(a)]*len(a),n); q=(w@a)/(w@b); return f'{a.mean()/b.mean():.3f} [{np.percentile(q,2.5):.3f}, {np.percentile(q,97.5):.3f}]'
for how in ('random','exits','goal'):
  for c in ('equal_words','full_words','full_pair','wide_words','wide_pair'):
    D={}
    for l in open(f'out/{c}_{how}.txt'): x=l.split(); D.setdefault(x[4],[]).append([float(z) for z in x[6:]])
    D={a:np.array(v) for a,v in D.items()}; T={a:v.sum(1) for a,v in D.items()}
    print('==',how,c,len(T['fresh']),' '.join(f'{a} {v.mean():.0f}' for a,v in T.items()))
    for lab,prs in (('replicate',[('parts','fresh'),('parts','whole'),('parts','edit'),('everything','fresh'),('hedge','fresh'),('hedge','parts')]),('word-level edit',[('parts','editw'),('whole','editw'),('editw','edit')]),('use of single find + mix',[('parts','editwmix'),('partsmix','editwmix'),('wholemix','editwmix'),('everything','editwmix'),('parts','editmix'),('wholemix','editmix')]),('replay',[('R+parts','parts'),('parts','R+edit'),('parts','R+editw'),('R+parts','R+editw'),('R+whole','R+editw'),('R+parts','R+edit')]),('floor',[('editwfloor','editw'),('hedgewhole','whole'),('hedgewhole','fresh')])):
        print('  ',lab+':',' | '.join(f'{a}/{b} {ci(T[a],T[b])}' for a,b in prs))
    for a in ('whole','parts','edit','editw','wholemix','editwmix'): print('     ',a,'by position',' '.join(f'{z:.0f}' for z in D[a].mean(0)))
