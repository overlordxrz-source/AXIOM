"""Matched validation-only sizing, H3-E2. One process, alternating updates."""
import copy
import hashlib
import json
from time import monotonic

import torch

from axiom.hrlr.scale import Workspace
from experiments import h3e1_hrlr as h


def check(condition, message):
    if not condition:
        raise ValueError(message)


def digest(model):
    sha = hashlib.sha256()
    for p in model.parameters():
        sha.update(p.detach().contiguous().numpy().tobytes())
    return sha.hexdigest()


def unit(x):
    return bool((x.flatten(1).square().mean(1).sqrt()-1).abs().max() < 1e-5)


def emit(**kw):
    print(json.dumps(kw, allow_nan=False), flush=True)


def run():
    start = monotonic()
    cfg = json.loads((h.ROOT/'configs/h3e1b.json').read_text())
    torch.set_num_threads(4)
    torch.manual_seed(212)
    data = h.U.build_splits(dict(cfg['universe'],n_test=0),0)
    check(not any(v for k,v in data.items() if k.startswith('T_')), 'test data')
    train, val = [h.tensorize(data[k]) for k in ('train','val')]
    base = h.M.build('H',len(h.VOCAB),len(h.U.OPS),cfg['size'])
    models = {'free': Workspace(base,False), 'fixed': Workspace(copy.deepcopy(base),True)}
    initial = digest(base)
    check(all(digest(m)==initial for m in models.values()), 'initialization')
    optim = {name:torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=cfg['wd'])
             for name,m in models.items()}
    with torch.no_grad():
        x = train['st'][:128]
        z = models['fixed'].encode(x,x==h.PAD)
        w = models['fixed'].step(z,torch.zeros(len(x),dtype=torch.long))
        check(unit(z) and unit(w) and not unit(z*5),'scale control')
    emit(seed=212, initial=initial, git=h.git_state(), threads=torch.get_num_threads(),
         train=len(train['st']), val=len(val['st']), torch=torch.__version__)
    generator = torch.Generator().manual_seed(212)
    batches = hashlib.sha256()
    now = monotonic()
    for step in range(1,4001):
        idx = torch.randint(0,len(train['st']),(cfg['batch'],),generator=generator)
        batches.update(idx.numpy().tobytes())
        batch = h.take(train,idx)
        for name,m in models.items():
            opt = optim[name]
            opt.param_groups[0]['lr'] = .001*min(1.,step/cfg['warmup'])
            opt.zero_grad(set_to_none=True)
            loss,_,_ = h.loss_of(m,batch,False,0.)
            check(torch.isfinite(loss),'loss')
            loss.backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
            opt.step()
            check(all(torch.isfinite(p).all() for p in m.parameters()),'nonfinite weights')
        if step == 50:
            estimate = (monotonic()-now)*80 + now-start
            emit(timing_steps=step,projected_s=estimate)
            check(estimate<=1500,'timing gate')
        if step in (1000,2000,4000):
            scores = {name:dict(exact=h.exact(m,val)['all'],ce=h.val_ce(m,val))
                      for name,m in models.items()}
            emit(step=step,batches=batches.hexdigest(),scores=scores,wall_s=monotonic()-start)


if __name__ == '__main__':
    run()
