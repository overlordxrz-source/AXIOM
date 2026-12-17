import sys, time, torch
from experiments import x4_src as S
torch.set_num_threads(1)
for wd in (1., .1):
    for law in (S.ROTOR, S.LEVEL):
        t=time.time(); print('wd', wd); S.train(law, 9001, 4000, wd=wd, log=1000); print('sec', round(time.time()-t), flush=True)
