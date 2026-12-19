"""Are the blind rules and formats really unfamiliar? Run before registration; no network involved.
Rules: best agreement with any of the 90,150 grammar forms (either sign), 6,000 pairs. Unfamiliar means < 95%.
Formats: decoders (reading -> x) fitted on 4 instances of each trained kind are applied to a new instance, then refitted by an
affine map using 1,500 TOLD examples (generous). Best mean R2 over stored decoders. 'affine' = affine map on the raw readings."""
import sys, numpy as np, torch
sys.path.insert(0,'experiments/x10'); import x10 as E
b=E.blind(); rng=np.random.default_rng(2026); a,c=E.X(rng,6000),E.X(rng,6000); S=torch.cat([E.A.allsign(torch.tensor(a[i:i+1500],dtype=torch.float32),torch.tensor(c[i:i+1500],dtype=torch.float32)) for i in range(0,6000,1500)],1).float()*2-1
H=dict(b.RULES); H['CONTROL smith u/v (in grammar)']=lambda x:x[:,0]/x[:,1]; H['johnson (reference)']=E.P.HELD['johnson']
for n,k in H.items(): print(f'rule {n:34s} {float((S@(torch.tensor(k(a)<k(c)).float()*2-1)/6000).abs().max()/2+.5):.4f}')
def r2(F,x,G,y): F=np.c_[F,np.ones(len(F))]; G=np.c_[G,np.ones(len(G))]; w=np.linalg.lstsq(F,x,rcond=None)[0]; return float(np.mean(1-((G@w-y)**2).sum(0)/((y-y.mean(0))**2).sum(0)))
st=[]
for k,mk in E.KINDS.items():
    for _ in range(4): I=E.Inst(mk(rng),rng); x=E.X(rng,4000); D=E.rff(I(x),1.); st.append((k,I,np.linalg.solve(D.T@D+1e-2*np.eye(256),D.T@(x-.5))))
def test(I): x,y=E.X(rng,1500),E.X(rng,1500); z,q=I(x),I(y); s=[r2(E.rff(z,1.)@w,x,E.rff(q,1.)@w,y) for _,_,w in st]; i=int(np.argmax(s)); return max(s),st[i][0],r2(z,x,q,y)
print('\nformat, best stored decoder after affine refit (mean of 4 new instances), its kind, affine on raw readings')
print('CONTROL same instance  ',np.mean([test(I)[0] for _,I,_ in st[::4]]).round(3))
for lab,F in (('trained kind, new instance',E.KINDS),('BLIND',b.FORMATS)):
    for n,mk in F.items(): r=[test(E.Inst(mk(rng),rng)) for _ in range(4)]; print(f'{lab:28s}{n:18s}{np.mean([q[0] for q in r]):7.3f}  {[q[1] for q in r]}  affine {np.mean([q[2] for q in r]):.3f}',flush=True)
