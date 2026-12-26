import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'copy/experiments/inner')
from nb import load,loss,states
import mlx.core as mx
m,t,c=load(); e=lambda s:t.encode(s,add_special_tokens=False).ids; b=[c['bos_token_id']]
S="When she got home, she put the kettle on and sat down at the kitchen table. It had been a long day at work, and all she wanted was a cup of tea and some quiet. The phone rang, but she did not get up to answer it. After a few minutes it stopped, and the only sound in the room was the rain on the window."
x=e(S); print('ordinary prose: loss with first token %.2f, without %.2f, tokens %d'%(loss(m,b+x),loss(m,x),len(x)))
y=t.encode("<|im_start|>user\nWhat is Ohm's law? Answer in one sentence.<|im_end|>\n<|im_start|>assistant\n",add_special_tokens=False).ids; n=len(y)
for _ in range(50): _,h=states(m,y,2,False); y.append(int(mx.argmax(m.lm_head(h)[0,-1]).item()))
print(repr(t.decode(y[n:])))
