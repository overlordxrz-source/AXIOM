"""Post-run sensitivity check: deliberately shifted labels, not evidence of transfer."""
import h2e2_forks as f
import numpy as np

np.seterr(all='raise')
d,_=f.data(99,0)
d[:,6]=d[:,0]+1
w=np.array([[1.,0,0,0,0,1.]])
v=np.zeros_like(w)
rng=np.random.default_rng(3)
f.advance(d[:32],rng.integers(32,size=(f.T,4)),w,v,1.)
state=rng.bit_generator.state
b=f.stream(state,f.H)
cp=dict(w=w[0].tolist(),v=v[0].tolist(),generation=[0]*6,rng=state,
        train=f.digest(d[:32].tobytes()),future=f.digest(b.tobytes()))
wf,_,_=f.forks(cp,f.seal(cp),d[:32],b,[(a,False,()) for a in f.A])
for offset in [0,1]:
    d[44:,6]=d[44:,0]+offset
    c=f.loss(d[44:],wf)
    gain=c[0]-c
    print(offset, f.select(gain), gain.max(),gain[6])
    assert (gain[6]>.005 if not offset else gain[6]<0 and f.select(gain)==0)
