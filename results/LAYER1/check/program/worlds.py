"""made-up worlds. each returns states (n, steps, D). field, author, entry, batch from the real plan"""
import sys,os,json
B='/private/tmp/claude-501/s/723110316957/scratchpad/layer_check_a/'
sys.path.insert(0,B+'w/experiments/layer')
import layer1 as L, numpy as np
X,law,field,C,N=L.frame(); AU=np.load(B+'author.npy'); EN=json.load(open(B+'entries.json')); EN0=np.array([min(map(str,e)) for e in EN]); EN0=np.unique(EN0,return_inverse=True)[1]
PL=json.load(open(L.O+'plan.json')); BA=np.zeros(len(law),int)
for b,x in enumerate(PL['batches']): BA[x]=b
nl=law.max()+1; nf=field.max()+1; n=len(law)
def base(g,D=600,fs=1.5,loudn=2.,eps=.5):
    loud=g.normal(size=(60,D)); quiet=g.normal(size=(24,D))
    return loud,quiet,(g.normal(size=(nf,60))[field]*fs+g.normal(size=(n,60))*loudn)@loud/8+g.normal(size=(n,24))@quiet*.5/8+g.normal(size=(n,D))*eps
def plain0(g): return base(g)[2]                                                  # nothing
def iso(g,s=.30,fs=1.5):                                                          # every law has a place in ALL directions alike: only the field can be learned away
    l,q,A=base(g,fs=fs); return A+s*g.normal(size=(nl,600))[law]
def mark(g,lab,s,k=12): l,q,A=base(g); m=g.normal(size=(k,600)); return A+s*g.normal(size=(lab.max()+1,k))[lab]@m/8
def author(g,s=1.): return mark(g,AU-1,s,2)
def entry(g,s=.5): return mark(g,EN0,s,24)
def batch(g,s=1.): return mark(g,BA,s,24)
def twins(g,s=1.):                                                                # situations of one law in one field are nearly the same text; no law across fields
    l,q,A=base(g); key=law*100+field; u,k=np.unique(key,return_inverse=True); P=base(g)[2]; return .3*A+P[np.array([np.where(k==i)[0][0] for i in k])]
def yes(g,s=.45): l,q,A=base(g); return A+s*g.normal(size=(nl,24))[law]@q/8
W=dict(plain0=plain0,iso=iso,author=author,entry=entry,batch=batch,twins=twins,yes=yes)
def states(name,seed,steps=3,**k):
    out=[]; g=np.random.default_rng([seed,77])
    for s in range(steps): out.append(W[name](g,**k))
    return np.stack(out,1).astype(np.float32)
def G(A): return (A,law,field,C,N,None,None)
def fields(g,fs=3.,loudn=1.): return base(g,fs=fs,loudn=loudn)[2]                 # loud fields, no law at all
def fieldtwins(g,fs=3.,loudn=1.,own=.3):                                          # loud fields, and situations of one law in one field nearly the same text; nothing across fields
    loud=g.normal(size=(60,600)); F=g.normal(size=(nf,60))[field]*fs@loud/8; key=law*100+field; u,k=np.unique(key,return_inverse=True); no=lambda m:g.normal(size=(m,60))*loudn@loud/8+g.normal(size=(m,600))*.5
    return F+no(len(u))[k]+own*no(n)
W.update(fields=fields,fieldtwins=fieldtwins)
