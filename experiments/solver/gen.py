"""The open 3B model on this Mac as a SOLVER: several answers to one question at once (one batch, one shared start).  /usr/bin/python3 gen.py speed
Own loop, because the model runs its 22 layers twice: one memory per layer STEP (44), see experiments/inner/nb.py"""
import os,sys,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','inner')); import nb, mlx.core as mx, mlx.nn as nn
from mlx_lm.models.cache import KVCache
END='<|im_end|>'
class Turn(nn.Module):
    """mlx 0.29.3 turns the words of every copy but the first wrongly when one word per copy is fed (found 26 December: gap 0 for copy 1, about 3 for the others). Copies are therefore passed as extra heads of one copy; all copies stand at the same place"""
    def __init__(self,r): super().__init__(); self.r=r
    def __call__(self,x,offset=0): b,h,n,d=x.shape; return self.r(x.reshape(1,b*h,n,d),offset=offset).reshape(b,h,n,d)
_plain=nn.QuantizedLinear.__call__
def _together(self,x):
    """one word for each of several copies: as several rows of ONE copy. Same numbers, but the machine then reads the weights once and not once per copy"""
    if x.ndim==3 and x.shape[1]==1 and x.shape[0]>1: return _plain(self,x.reshape(1,x.shape[0],-1)).reshape(x.shape[0],1,-1)
    return _plain(self,x)
nn.QuantizedLinear.__call__=_together
def load():
    m,tok,c=nb.load()
    for l in m.model.layers: l.self_attn.rope=Turn(l.self_attn.rope)
    return m,tok
def ask(m,tok,prompt,copies,limit,seed,temp=.6,top_k=20,top_p=.95):
    """-> list of (text, tokens written, ended by itself). Settings of the model's own generation_config; temp=0: always the likeliest word"""
    ids=tok.encode(prompt,add_special_tokens=False).ids; stop=tok.token_to_id(END); mx.random.seed(seed); mem=[KVCache() for _ in range(2*len(m.model.layers))]
    def step(x):
        h=m.model.embed_tokens(x); mask=nn.MultiHeadAttention.create_additive_causal_mask(x.shape[1]).astype(h.dtype) if x.shape[1]>1 else None; i=0
        for _ in range(2):
            for l in m.model.layers: h=l(h,mask,mem[i]); i+=1
            h=m.model.norm(h)
        return m.lm_head(h[:,-1]).astype(mx.float32)
    def draw(z):
        if temp==0: return mx.argmax(z,-1)
        k=mx.argpartition(-z,top_k,-1)[:,:top_k]; v=mx.take_along_axis(z,k,-1); o=mx.argsort(-v,-1); k=mx.take_along_axis(k,o,-1); v=mx.take_along_axis(v,o,-1); p=mx.softmax(v,-1); v=mx.where(mx.cumsum(p,-1)-p<top_p,v,-1e9); return mx.take_along_axis(k,mx.random.categorical(v/temp)[:,None],-1)[:,0]      # top_p before the temperature, as printed probabilities
    y=draw(step(mx.array([ids]*copies))); mx.eval(y); out=[[] for _ in range(copies)]; done=[False]*copies
    for n in range(limit):
        nxt=draw(step(y[:,None])) if n+1<limit else y; mx.async_eval(nxt)
        for i,t in enumerate(y.tolist()):
            if not done[i]:
                if t==stop: done[i]=True
                else: out[i].append(t)
        if all(done): break
        y=nxt
    return [(tok.decode(o,skip_special_tokens=False),len(o),d) for o,d in zip(out,done)]
def likely(m,tok,prompt,text):
    """mean log chance of each word of an answer, computed in one go without memory: a wrong memory or a wrong turn shows as a low figure"""
    p=tok.encode(prompt,add_special_tokens=False).ids; a=tok.encode(text,add_special_tokens=False).ids; _,h=nb.states(m,p+a,2,False); z=m.lm_head(h)[0,len(p)-1:-1].astype(mx.float32); z=z-mx.logsumexp(z,-1,keepdims=True); return float(mx.take_along_axis(z,mx.array(a)[:,None],-1).mean())
def chat(q,think=True): return '<|im_start|>user\n'+q+END+'\n<|im_start|>assistant\n<think>\n'+('' if think else '\n</think>\n\n')      # both forms are the model's own
if __name__=='__main__':
    m,tok=load(); q=chat('A shop sells pens at 3 coins and books at 7 coins. Somebody buys 11 things and pays 49 coins. How many books? Last line: ANSWER: number.')
    for c in(1,4,8):
        t=time.time(); r=ask(m,tok,q,c,1200,c); s=time.time()-t
        print(c,'copies: tokens',[x[1] for x in r],'ended',[x[2] for x in r],'| %.0f tokens a second'%(sum(x[1] for x in r)/s),'| peak GB %.1f'%(mx.get_peak_memory()/1e9),'| log chance per word, each copy',[round(likely(m,tok,q,x[0]),2) for x in r],'| ends',[x[0][-10:] for x in r],flush=True)
    x=ask(m,tok,q,1,60,3)[0][0].split(' '); import random; random.Random(1).shuffle(x); print('to compare: the words of an answer in mixed order',round(likely(m,tok,q,' '.join(x)),2))
