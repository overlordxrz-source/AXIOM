"""The open 3B model on this Mac as a SOLVER: several answers to one question at once (one batch, one shared start).  /usr/bin/python3 gen.py speed
Own loop, because the model runs its 22 layers twice: one memory per layer STEP (44), see experiments/inner/nb.py"""
import os,sys,time; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','inner')); import nb, mlx.core as mx, mlx.nn as nn
from mlx_lm.models.cache import KVCache
END='<|im_end|>'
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
        k=mx.argsort(-z,-1)[:,:top_k]; v=mx.take_along_axis(z,k,-1); p=mx.softmax(v,-1); v=mx.where(mx.cumsum(p,-1)-p<top_p,v,-1e9); return mx.take_along_axis(k,mx.random.categorical(v/temp)[:,None],-1)[:,0]      # top_p before the temperature, as printed probabilities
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
if __name__=='__main__':
    m,tok,_=nb.load(); P=lambda q:'<|im_start|>user\n'+q+END+'\n<|im_start|>assistant\n<think>\n'
    # check: with memory and without memory the same likeliest words
    ids=tok.encode(P('Name three rivers in France.'),add_special_tokens=False).ids; x=ids[:]
    for _ in range(12): _,h=nb.states(m,x,2,False); x.append(int(mx.argmax(m.lm_head(h)[0,-1]).item()))
    a=ask(m,tok,P('Name three rivers in France.'),2,12,1,temp=0); print('same with memory:',a[0][0]==tok.decode(x[len(ids):],skip_special_tokens=False),'| both copies equal:',a[0][0]==a[1][0])
    for c in(1,4,8): t=time.time(); r=ask(m,tok,P('A shop sells pens at 3 coins and books at 7 coins. Somebody buys 11 things and pays 49 coins. How many books? Last line: ANSWER: number.'),c,1500,c); s=time.time()-t; print(c,'copies: tokens',[x[1] for x in r],'ended',[x[2] for x in r],'seconds %.0f, tokens a second %.0f'%(s,sum(x[1] for x in r)/s),'| peak GB %.1f'%(mx.get_peak_memory()/1e9),'| ends',[x[0][-22:] for x in r][:4],flush=True)
