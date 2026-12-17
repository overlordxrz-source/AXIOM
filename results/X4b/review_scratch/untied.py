from lib import *
P='X4b'; jobs=[]
for j in range(3):
    for i in range(4):
        jobs+=[('sum',5100+i,t,j) for t in ('add','sub','isotope','neg','D24')]
        if i<2: jobs+=[(a,b+i,t,j) for a,b in (('untrained',4600),('mid',4300)) for t in ('add','sub','isotope','neg')]+[(a,b+i,t,j) for a,b in (('neg',5200),('diff',5300)) for t in ('add','sub','isotope')]
out=open(sys.argv[1]+'/untied.jsonl','x'); emb={}; t0=time.time()
for a,b,t,j in jobs:
    m=load(B4a(a,b) if a in('untrained','mid') else B4(a,b)); q,E=fit(m,table(t,5401),5401,j,True); emb[f'{a}_{b}_{t}_{j}']=np.stack(E)
    print(json.dumps(dict(body=a,seed=b,table=t,start=j,**q,t=round(time.time()-t0))),file=out,flush=True)
np.savez_compressed(sys.argv[1]+'/untied_emb.npz',**emb); print('{"end":1}',file=out,flush=True)
