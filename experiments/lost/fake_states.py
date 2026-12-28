"""made-up inner states: last state shows the draft's scores or does not"""
import json,sys,os,numpy as np
src,out,shows=sys.argv[1],sys.argv[2],int(sys.argv[3]); os.makedirs(out,exist_ok=True); r=np.random.default_rng(0); A,B,C=[r.normal(size=(10,300)) for _ in range(3)]; L={}
for l in open(src): d=json.loads(l); L.setdefault(d['kind'],[]).append(d)
for k,D in L.items():
    z1=np.array([d['z1'] for d in D]); z2=np.array([d['z2'] for d in D]); z1=z1-z1.mean(1,keepdims=True); z2=z2-z2.mean(1,keepdims=True); n=len(D)
    X=np.zeros((n,3,300),np.float16); X[:,0]=z1@A+r.normal(size=(n,300)); X[:,2]=z2@B+shows*z1@C+r.normal(size=(n,300)); np.savez(f'{out}/{k}_0.npz',X=X,seed=np.array([d['seed'] for d in D]))
