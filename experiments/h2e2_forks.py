"""H2E2 development only. All forks are rows; never reduce across forks."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key] = '1'
import hashlib, itertools, json, sys, time, resource
from pathlib import Path
import numpy as np

T, H = 11250, 3750
A = [()] + [(i,) for i in range(6)] + list(itertools.combinations(range(6), 2))
LAWS = ['sum','product','difference','max','signed_l1']
REG = Path(__file__).resolve().parents[1]/'research/preregistrations/H2E2_forks.md'


def digest(x):
    return hashlib.sha256(x).hexdigest()


def select(values):
    return int(np.argmax(values))


def data(seed, law):
    rng = np.random.default_rng(seed)
    keys = rng.permutation(list(itertools.combinations(range(1,13),2)))
    xy = np.array([rng.permutation(k) for k in keys])*rng.choice([-1,1], keys.shape)
    canonical = np.sort(abs(xy), axis=1)
    assert np.array_equal(keys, canonical) and len(set(map(tuple,canonical))) == 66
    x,y = xy.T/12
    z = [x+y, x*y, x*x-y*y, np.maximum(x,y), np.sign(x*y)*(abs(x)+abs(y))][law]
    return np.column_stack((x,y,x*y,x*x,y*y,np.ones_like(x),z)), xy.tolist()


def advance(train, batches, w, v, scale):
    for b in train[batches]:
        x = b[:,:6]
        v *= .8
        v += np.einsum("ij,jk->ik", np.einsum("ik,jk->ij",w,x)-b[:,6], x)*.25
        w -= .01*v*scale
    assert np.isfinite(w).all() and np.isfinite(v).all()


def seal(cp):
    return digest(json.dumps(cp,sort_keys=True,allow_nan=False).encode())


def validate(cp, expected, batches):
    if seal(cp) != expected or digest(batches.tobytes()) != cp['future']:
        raise ValueError('checkpoint or stream mismatch')


def stream(state, n):
    rng = np.random.default_rng(0)
    rng.bit_generator.state = state
    return rng.integers(32,size=(n,4))


def forks(cp, expected, train, batches, actions):
    validate(cp,expected,batches)
    assert digest(train.tobytes()) == cp['train']
    w,v,ids = [np.tile(cp[k],(len(actions),1)) for k in ['w','v','generation']]
    scale = np.ones_like(w)
    for j,(drop,grow,slow) in enumerate(actions):
        w[j,list(drop)] = v[j,list(drop)] = 0
        if grow:
            ids[j,list(drop)] += 1
        else:
            scale[j,list(drop)] = 0
            ids[j,list(drop)] = -1
        scale[j,list(slow)] = .1
    advance(train,batches,w,v,scale)
    return w,v,ids


def loss(d,w):
    return np.mean((np.einsum("...k,jk->...j",w,d[:,:6])-d[:,6])**2, axis=-1)


def deleted(w):
    a = np.tile(w,(len(A),1))
    for j,ix in enumerate(A):
        a[j,list(ix)] = 0
    return a


def rank(d,w):
    costs = loss(d,deleted(w))
    rank_order = np.argsort(-(costs[1:7]-costs[0]),kind='stable').tolist()
    return tuple(sorted(rank_order[:2])), costs-costs[0]


def controls():
    # Full-size plant: constant module adds spurious bias to a true x law.
    d,_ = data(99,0)
    d[:,6] = d[:,0]
    w = np.array([1.,0,0,0,0,1])
    costs = loss(d[44:],deleted(w))
    state = np.random.default_rng(33).bit_generator.state
    b = stream(state,H)
    cp = dict(w=w.tolist(),v=[.01]*6,generation=[0]*6,rng=state,
              train=digest(d[:32].tobytes()),future=digest(b.tobytes()))
    expected = seal(cp)
    wrong = b.copy()
    wrong[0,0] ^= 1
    checks = dict(benefit=bool(costs[6]==0 and costs[0]>.9),
                  damage=bool(loss(d[44:],np.zeros(6))>costs[6]))
    for name,c,s in [('swapped',dict(cp,v=[.02]*6),b),('stream',cp,wrong)]:
        try:
            validate(c,expected,s)
        except ValueError:
            checks[name] = True
        else:
            raise AssertionError(name)
    def repeat():
        return forks(cp,expected,d[:32],stream(state,H),[((),False,()),((5,),False,()),((5,),True,())])
    one,two = repeat(),repeat()
    checks['duplicate'] = all(np.array_equal(i,j) for i,j in zip(one,two))
    checks['lineage'] = one[2][:,5].tolist()==[0,-1,1]
    checks['mask'] = bool(one[0][1,5]==0 and one[0][2,5]!=0)
    assert all(checks.values())
    return checks


def episode(seed,law,beta=None):
    d,xy = data(seed,law)
    train,probe,score = d[:32],d[32:44],d[44:]
    rng = np.random.default_rng(seed+1000)
    base = np.zeros((1,6))
    velocity = base.copy()
    advance(train,rng.integers(32,size=(T,4)),base,velocity,1.)
    w = base[0]
    state = rng.bit_generator.state
    batches = rng.integers(32,size=(H,4))
    cp = dict(seed=seed,law=law,step=T,w=w.tolist(),v=velocity[0].tolist(),
              generation=[0]*6,rng=state,train=digest(train.tobytes()),future=digest(batches.tobytes()))
    key = seal(cp)
    early,damage = rank(probe,w)
    fixed = tuple(np.argsort(damage[1:7],kind='stable')[:2].tolist())
    fixed = tuple(sorted(fixed))
    slow = tuple(sorted(sorted(set(range(6))-set(fixed),key=lambda i:(-damage[i+1],i))[:2]))
    features = []
    for j,a in enumerate(A):
        total = sum(damage[i+1] for i in a)
        features.append([len(a),sum(w[i]**2 for i in a),total,sum(abs(w[i]) for i in a),damage[j]-total])
    X = np.array(features)
    views = [X[:,:4],X[:,[0,1,2,4]]]
    choices = dict(none=0,random=int(np.random.default_rng(seed+2000).integers(7,22)),fixed=A.index(fixed))
    if beta is not None:
        for name,x,b in zip(['local','pair'],views,beta):
            choices[name] = select(np.einsum("ij,j->i",x,b))
    actions = [(a,False,()) for a in A] + [((),False,()),(fixed,True,()),
               (fixed,False,slow),(fixed,True,slow),((),False,slow)]
    choices.update(regrow=23,prune_slow=24,regrow_slow=25,slow=26)
    wf,vf,ids = forks(cp,key,train,stream(state,H),actions)
    assert all(np.array_equal(m[0],m[22]) for m in (wf,vf,ids))
    assert seal(cp)==key
    late,_ = rank(probe,wf[0])
    costs = loss(score,wf)
    g = costs[0]-costs[:len(A)]
    interaction = [g[j]-sum(g[i+1] for i in a) for j,a in enumerate(A) if len(a)==2]
    timing = []
    for weights in [w,wf[0]]:
        c = loss(score,deleted(weights))
        timing.append([c[A.index(a)]-c[0] for a in [early,late,fixed]])
    row = dict(law=LAWS[law],seed=seed,xy=xy,checkpoint=cp,seal=key,features=X.tolist(),
               costs=costs.tolist(),choices=choices,early=early,late=late,slow=slow,
               timing=timing,interactions=interaction,ids=ids.tolist(),final_w=wf.tolist(),final_v=vf.tolist())
    return row,views,g


def summary(rows):
    def column(k):
        return np.array([r['costs'][r['choices'][k]] for r in rows])
    def gate(ref,arm):
        delta = column(ref)-column(arm)
        mean = delta.mean()
        radius = 2.571*delta.std(ddof=1)/np.sqrt(6)
        return [mean,mean-radius,mean+radius,'pass' if mean>.005 and mean>radius else
                'contradicted' if mean<=0 else 'inconclusive']
    return dict(mse={k:column(k).mean() for k in rows[0]['choices']},
                gates=[gate('none','pair'),gate('fixed','pair'),gate('none','fixed')],
                nulls=sum(r['choices']['pair']==0 for r in rows),
                changed=sum(r['early']!=r['late'] for r in rows),
                timing=np.mean([r['timing'] for r in rows],axis=0).tolist(),
                abs_interaction=np.abs([r['interactions'] for r in rows]).mean(),
                oracle_gain=np.mean([r['costs'][0]-min(r['costs'][:22]) for r in rows]))


def main():
    assert __debug__
    np.seterr(all='raise')
    start = time.process_time()
    checks = controls()
    start_fit = time.process_time()
    fit = [episode(s,l) for l in range(2) for s in range(201,207)]
    y = np.concatenate([g for _,_,g in fit])
    beta = []
    for i in range(2):
        x = np.vstack([views[i] for _,views,_ in fit])
        beta.append(np.linalg.solve(np.einsum("ij,ik->jk",x,x)+.01*np.eye(4), np.einsum("ij,i->j",x,y)))
    fit_s = time.process_time()-start_fit
    rows = [row for row,_,_ in fit]
    summaries = {}
    for l in range(2,5):
        block = [episode(s,l,beta)[0] for s in range(201,207)]
        summaries[LAWS[l]] = summary(block)
        rows.extend(block)
    record = dict(checks=checks,actions=A,rows=rows,beta=np.array(beta).tolist(),summary=summaries,
                  reg=digest(REG.read_bytes()),source=digest(Path(__file__).read_bytes()),
                  cpu_s=time.process_time()-start,fit_s=fit_s,rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  python=sys.version,numpy=np.__version__)
    print(json.dumps(record,allow_nan=False))

if __name__=='__main__':
    main()
