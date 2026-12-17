import torch
from experiments import x4_src as S
torch.set_num_threads(1)
for law in (S.ROTOR, S.LINE, S.MID, S.LEVEL):
    for seed in (9001, 9002, 9003, 9004):
        m = S.train(law, seed, 3000); print(law, seed, S.competence(m, seed), flush=True)
