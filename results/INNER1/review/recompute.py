"""five texts again through nb.py, compared with the stored states; size per token; new shuffles of the bare texts"""
import sys,json,random,os; sys.dont_write_bytecode=True
sys.path.insert(0,'/private/tmp/claude-501/s/723110316957/scratchpad/review_inner1/copy/experiments/inner')
import numpy as np, mlx.core as mx
from nb import load,states,loss
from inner1 import texts
I='/private/tmp/claude-501/s/723110316957/scratchpad/inner/'; O='/private/tmp/claude-501/s/723110316957/scratchpad/review_inner1/'
m,t,c=load(); b=[c['bos_token_id']]; _,D=texts(); e=lambda s:t.encode(s,add_special_tokens=False).ids
np.save(O+'normw.npy',np.array(m.model.norm.weight.astype(mx.float32)))
av=lambda s:np.array(mx.stack([x[0,1:].astype(mx.float32).mean(0) for x in states(m,b+e(s))[0]]))
for k,i in(('bare',0),('bare',101),('plain',57),('name',200),('bare_mixed',33)):
    A=np.load(I+k+'.npy',mmap_mode='r')[i]; B=av(D[k.replace('_',' ')][i]); print(k,i,'largest difference %.4g, largest value %.1f, relative %.2g'%(abs(A-B).max(),abs(A).max(),np.linalg.norm(A-B)/np.linalg.norm(A)),flush=True)
for i in(0,57,101):
    s=D['bare'][i]; ids=b+e(s); H,_=states(m,ids)
    for l in(1,2,22,23,42):
        z=np.array(mx.linalg.norm(H[l][0].astype(mx.float32),axis=-1)); print('text',i,'step',l,'token sizes: first %.0f | rest median %.0f max %.0f at %d of %d'%(z[0],np.median(z[1:]),z[1:].max(),z[1:].argmax(),len(z)-1),flush=True)
import time
for seed in(1,2):
    r=random.Random(seed); A=np.zeros((206,45,c['hidden_size']),np.float32); t0=time.time()
    for i,s in enumerate(D['bare']): w=s.split(); r.shuffle(w); A[i]=av(' '.join(w))
    np.save(O+f'bare_mixed_s{seed}.npy',A); print('seed',seed,'done',round(time.time()-t0),flush=True)
