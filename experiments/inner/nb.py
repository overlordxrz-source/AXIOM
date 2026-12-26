"""The open 3B model on this Mac (Nanbeige4.3-3B, 4 bit, a changed 'uncensored' copy), loaded with my own few lines: a Llama of 22 layers run through twice, the final norm after each round.
No code of the model's folder is executed. Start with /usr/bin/python3 (has mlx).   nb.py check"""
import glob,os,sys,json
import mlx.core as mx, mlx.nn as nn
from mlx_lm.models.llama import Model,ModelArgs
D=glob.glob(os.path.expanduser('~/.cache/huggingface/hub/models--master-is-six--Nanbeige4.3-3B-Uncensored-MLX-4bit/snapshots/*/'))[0]
def load():
    from tokenizers import Tokenizer
    c=json.load(open(D+'config.json')); m=Model(ModelArgs(model_type='llama',hidden_size=c['hidden_size'],num_hidden_layers=c['num_hidden_layers'],intermediate_size=c['intermediate_size'],num_attention_heads=c['num_attention_heads'],num_key_value_heads=c['num_key_value_heads'],head_dim=c['head_dim'],rms_norm_eps=c['rms_norm_eps'],vocab_size=c['vocab_size'],rope_theta=c['rope_theta'],tie_word_embeddings=False,attention_bias=False,mlp_bias=False))
    W=mx.load(D+'model.safetensors'); nn.quantize(m,group_size=c['quantization']['group_size'],bits=c['quantization']['bits'],class_predicate=lambda p,x:p+'.scales' in W)
    m.load_weights(list(W.items()),strict=True); m.eval(); return m,Tokenizer.from_file(D+'tokenizer.json'),c
def states(m,ids,loops=2,keep=True):
    """ids: list of token numbers. Returns the inner states after every layer step (44 of them, before the norm that closes a round) and the last normed state"""
    x=mx.array([ids]); h=m.model.embed_tokens(x); mask=nn.MultiHeadAttention.create_additive_causal_mask(len(ids)).astype(h.dtype); S=[h]
    for _ in range(loops):
        for l in m.model.layers:
            h=l(h,mask,None)
            if keep: S.append(h)
        h=m.model.norm(h)
    return S,h
def loss(m,ids,loops=2):
    _,h=states(m,ids,loops,False); return nn.losses.cross_entropy(m.lm_head(h)[0,:-1].astype(mx.float32),mx.array(ids[1:]),reduction='mean').item()
if __name__=='__main__':
    m,t,c=load(); b=[c['bos_token_id']]; s="The capital of France is Paris, and the capital of Italy is Rome. Water boils at one hundred degrees at sea level, and at a lower temperature on a high mountain, because the pressure of the air is lower there."
    e=t.encode(s,add_special_tokens=False).ids; r=e[:]; import random; random.Random(1).shuffle(r)
    print('tokens',len(e),'| loss per token: text',round(loss(m,b+e),2),'| same tokens shuffled',round(loss(m,b+r),2),'| only one round of layers',round(loss(m,b+e,1),2))
    x=b+t.encode("The law that links the voltage across a resistor to the current through it says that",add_special_tokens=False).ids
    for _ in range(24): _,h=states(m,x,2,False); x.append(int(mx.argmax(m.lm_head(h)[0,-1]).item()))
    print(t.decode(x[1:])); print('peak memory GB',round(mx.get_peak_memory()/1e9,2))
