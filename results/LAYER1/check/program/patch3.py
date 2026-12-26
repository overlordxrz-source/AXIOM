s=open('w/experiments/layer/layer1.py').read(); a="for f in np.unique(ft): k=np.where(ft==f)[0]; sh[k]=sh[g.permutation(k)]"; assert a in s
g=s.replace(a,"for f in np.unique(ft): k=np.where(ft==f)[0]; u,b=np.unique(lt[k],return_inverse=True); sh[k]=u[g.permutation(len(u))][b]")
open('layer1_group.py','w').write(g)
t="test=split(range(law.max()+1),FOLDS,r)[fo]"; assert t in s
h=s.replace(t,"AT=split(range(law.max()+1),10,random.Random(4242)); test=set().union(*(AT[z] for z in split(range(10),FOLDS,r)[fo]))")
h=h.replace("g=np.random.default_rng([sp,j,fo]); sh=lt.copy()","g=np.random.default_rng([j,31]); full=law.copy()").replace(a,"""for f in range(field.max()+1):
            for z in AT:
                k=np.array([i for i in range(len(law)) if field[i]==f and law[i] in z],int)
                if len(k): u,b=np.unique(law[k],return_inverse=True); full[k]=u[g.permutation(len(u))][b]
        sh=full[tr]""")
open('layer1_atoms.py','w').write(h)
