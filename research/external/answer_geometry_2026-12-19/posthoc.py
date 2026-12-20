"""Post hoc checks prompted by the large untrained center correlation.
Run after experiment.py. Reruns the same training, verifies the CSV and adds
unlabelled single-state PCA diagnostics to the viewer. No X11 or X12 data.
"""
from experiment import *
import inspect
from scipy.stats import rankdata
import experiment as ex
result = json.loads((OUT/'run.json').read_text())
ref = iter(result['rows'])
diagnostics, display = [], {}
original=ex.measure

def analyze(P,T,episodes,step,seed,world):
    item=original(P,T,episodes,step,seed,world)
    expected=next(ref)
    assert all(v==expected[k] if isinstance(v,str) else abs(v-expected[k])<1e-6 for k,v in item[0].items())
    E,U,W,V=P
    a,m=np.where(T>=0)
    ans=T[a,m]
    states=np.tanh(E[a]@W+U[m])
    mean=states.mean(0)
    centered=states-mean
    # Direction estimated without answer labels. Label orientation for display only.
    _,sing,vt=np.linalg.svd(centered,full_matrices=False)
    axis=vt[0]
    if np.corrcoef(centered@axis,ans)[0,1]<0:axis=-axis
    pc=centered@axis
    r=np.random.default_rng([seed,2027])
    R=r.normal(size=(100,H))
    R/=np.linalg.norm(R,axis=1,keepdims=True)
    def erase(q):
        return np.mean(((states-np.outer(centered@q,q))@V).argmax(1)==ans)
    i,j=np.triu_indices(len(states),1)
    take=(a[i]!=a[j])&(m[i]!=m[j])
    d=np.linalg.norm(states[i]-states[j],axis=1)
    gaps=np.abs(ans[i]-ans[j])
    st,mo=episodes[6]
    h=E[st[:,0]]
    for op in mo.T:h=np.tanh(h@W+U[op])
    diagnostics.append(dict(world=world,seed=seed,step=step,
        individual_rho=spearmanr(gaps[take],d[take]).statistic,
        PC1_fraction=sing[0]**2/(sing@sing),
        absolute_PC1_rho=abs(spearmanr(pc,ans).statistic),
        long_PC1_rho=spearmanr((h-mean)@axis,st[:,-1]).statistic,
        erase_PC1=erase(axis),erase_random=np.mean([erase(q) for q in R])))
    if seed==0:
        display[world+str(step)]=dict(project=pc.tolist(),answer=ans.tolist(),start=a.tolist(),move=m.tolist())
    return item

ex.measure=analyze
for world in ('arithmetic','scrambled'):
    for s in SEEDS:
        list(ex.train(s,world,{},{}))
    for n in SAVES:
        rows=[r for r in diagnostics if r['step']==n and r['world']==world]
        print(world,n,{k:round(float(np.mean([r[k] for r in rows])),4) for k in list(rows[0])[3:]},flush=True)
with (OUT/'posthoc.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(diagnostics[0]))
    w.writeheader()
    w.writerows(diagnostics)
result.update(diag=diagnostics,display=display)
(OUT/'viewer.json').write_text(json.dumps(result,separators=(',',':')))
if (OUT/'viewer.template').exists():
    (OUT/'Answer_geometry.html').write_text((OUT/'viewer.template').read_text().replace('DATA_GOES_HERE',(OUT/'viewer.json').read_text()))
