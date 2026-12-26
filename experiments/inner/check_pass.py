import sys; sys.path.insert(0,'/Users/overlord/Projects/AXIOM/experiments/inner')
import mlx.core as mx, mlx.nn as nn, json
from nb import load,states,D
from inner1 import texts
m,t,c=load(); b=[c['bos_token_id']]; e=lambda s:t.encode(s,add_special_tokens=False).ids; _,T=texts()
def per(ids,loops=2,norm=True,cont=0):
    x=mx.array([ids]); h=m.model.embed_tokens(x); mask=nn.MultiHeadAttention.create_additive_causal_mask(len(ids)).astype(h.dtype)
    for r in range(loops):
        for l in m.model.layers: h=l(h,mask,None)
        if norm or r==loops-1: h=m.model.norm(h)
    return nn.losses.cross_entropy(m.lm_head(h)[0,:-1].astype(mx.float32),mx.array(ids[1:])).tolist()
s="The capital of France is Paris, and the capital of Italy is Rome."; x=e(s); print([(t.decode([i]),round(l,1)) for i,l in zip(x[1:],per(x))])
P=[e(s) for s in T['plain'][:25]]; mean=lambda f:round(sum(sum(f(p))/(len(p)-1) for p in P)/len(P),2)
print('as registered',mean(per),'| no norm between rounds',mean(lambda p:per(p,2,False)),'| one round',mean(lambda p:per(p,1)),'| three rounds',mean(lambda p:per(p,3)))
for l in m.model.layers: l.self_attn.rope.traditional=True if hasattr(l.self_attn.rope,'traditional') else None
print('other turning order',mean(per))
for l in m.model.layers: l.self_attn.rope.traditional=False
print('rope',m.model.layers[0].self_attn.rope, 'dtype',m.model.layers[0].self_attn.q_proj.scales.dtype, m.model.embed_tokens.scales.dtype)
chat=e("<|im_start|>user\nDescribe: "); 
u=t.encode("<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n<|im_start|>user\nDescribe a situation from engineering in one sentence.<|im_end|>\n<|im_start|>assistant\n",add_special_tokens=False).ids
print('inside a chat',mean(lambda p:per(u+p)[len(u)-1:]), 'first ids',u[:3])
x=P[3]; print([(t.decode([i]),round(l,1)) for i,l in zip(x[1:],per(x))])
