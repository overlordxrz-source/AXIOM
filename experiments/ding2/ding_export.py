"""python3 ding_export.py FIRST LAST [SETS]  writes the starting weights and circles of cross.py's seeds and the question sets as plain files for ding.cpp (scratch/ding2/starts)"""
import sys,os,numpy as np,torch; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from many import fresh,KEYS,LO
O='scratch/ding2/starts'; os.makedirs(O,exist_ok=True)
for s in range(int(sys.argv[1]),int(sys.argv[2])+1):
    w,cyc=fresh(s)
    with open(f'{O}/start{s}.bin','wb') as f: f.write(np.concatenate([w[n].numpy().astype(np.float32).ravel() for n in ('x','k','a','ab','b','bb','out')]).tobytes()); f.write(cyc.numpy().astype(np.int32).tobytes())
for sp in map(int,(sys.argv[3] if len(sys.argv)>3 else '').split()):
    hi=torch.where(~LO)[0]; hi=hi[torch.randperm(len(hi),generator=torch.Generator().manual_seed(77000+sp))]; hi.numpy().astype(np.int32).tofile(f'{O}/set{sp}.bin')
print('written',O)
