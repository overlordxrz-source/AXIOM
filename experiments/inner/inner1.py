"""INNER1: do linked situations already lie close together inside an ordinary trained model?   research/preregistrations/INNER1.md
/usr/bin/python3 inner1.py states OUTDIR   (mlx) | python3 inner1.py apple OUTDIR | python3 inner1.py score OUTDIR"""
import json,os,sys,random,math,collections,subprocess
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'..','..','results',''); sys.path.insert(0,os.path.join(H,'..','known'))
def texts():
    Q=json.load(open(R+'STRIP1/questions2.json'))['Q']; T=json.load(open(R+'MATCH1/texts.json')); D={'bare':T['bare'],'plain':T['plain'],'name':[q['shown'] for q in Q]}; r=random.Random(20270110)
    def mix(t): w=t.split(); r.shuffle(w); return ' '.join(w)
    D['bare mixed']=[mix(t) for t in D['bare']]; D['plain mixed']=[mix(t) for t in D['plain']]; return Q,D
def states(out):
    import mlx.core as mx, numpy as np; from nb import load,states as S,loss
    m,t,c=load(); b=[c['bos_token_id']]; Q,D=texts(); print('first token',repr(t.id_to_token(b[0])))
    e=lambda s:t.encode(s,add_special_tokens=False).ids
    r=random.Random(3); L=[]
    for s in D['plain'][:60]: x=e(s); y=x[:]; r.shuffle(y); L.append((loss(m,b+x),loss(m,b+y),loss(m,x)))
    print('loss per token, 60 plain texts: as written %.2f, same tokens shuffled %.2f, without the first token %.2f'%tuple(sum(z)/60 for z in zip(*L)))
    for k,v in D.items():
        if os.path.exists(os.path.join(out,k.replace(' ','_')+'.npy')): print(k,'kept from the run that was stopped'); continue
        A=np.zeros((206,45,c['hidden_size']),np.float32)
        for i,s in enumerate(v): h,_=S(m,b+e(s)); A[i]=np.array(mx.stack([x[0,1:].astype(mx.float32).mean(0) for x in h]))
        assert np.isfinite(A).all(); np.save(os.path.join(out,k.replace(' ','_')+'.npy'),A); print(k,A.shape,'largest value %.1f'%abs(A).max(),flush=True)
def apple(out):
    _,D=texts(); json.dump(D,open(os.path.join(out,'texts.json'),'w')); sw=os.path.join(out,'a.swift'); open(sw,'w').write('''import NaturalLanguage
import Foundation
let d = CommandLine.arguments[1]; let T = try! JSONDecoder().decode([String:[String]].self, from: Data(contentsOf: URL(fileURLWithPath: d + "/texts.json")))
let e = NLEmbedding.sentenceEmbedding(for: .english)!; let c = NLContextualEmbedding(language: .english)!; try! c.load()
var S: [String:[[Double]]] = [:], C: [String:[[Double]]] = [:]
for (k, v) in T { S[k] = v.map { e.vector(for: $0) ?? [] }; C[k] = v.map { s in let r = try! c.embeddingResult(for: s, language: .english); var a = [Double](repeating: 0, count: c.dimension); var n = 0.0
  r.enumerateTokenVectors(in: s.startIndex..<s.endIndex) { (x, _) in for i in 0..<x.count { a[i] += x[i] }; n += 1; return true }; return a.map { $0 / n } } }
try! JSONEncoder().encode(["sentence": S, "context": C]).write(to: URL(fileURLWithPath: d + "/apple.json")); print("done", e.dimension, c.dimension)
'''); subprocess.run(['swift',sw,out],check=True)
def score(out):
    import numpy as np; from match1 import Q,clean,near,test,TOP
    _,D=texts(); f=np.array([q['field'] for q in Q]); other=f[:,None]!=f[None,:]; card=[q['card'] for q in Q]; law=lambda c:'181' if c=='007' else c; same=np.array([[law(a)==law(b) and i!=j for j,b in enumerate(card)] for i,a in enumerate(card)])&other
    C=clean(); K={q for q in range(206) if card[q] in C}; dev=sorted(set(range(206))-K)
    def sim(X,Y=None):
        Y=X if Y is None else Y; X=X-X.mean(0); Y=Y-Y.mean(0); X=X/np.linalg.norm(X,axis=1,keepdims=True); Y=Y/np.linalg.norm(Y,axis=1,keepdims=True); return X@Y.T
    def rank(M,right=same,pool=other):
        Z=np.where(pool,M,-9.); best=np.where(right,Z,-9.).max(1); return (Z>best[:,None]).sum(1)+1
    A={k:np.load(os.path.join(out,k.replace(' ','_')+'.npy')) for k in D}; J=json.load(open(os.path.join(out,'apple.json')))
    rk={(k,l):rank(sim(A[k][:,l])) for k in D for l in range(45)}; mrr=[float(np.mean(1/rk['bare',l][dev])) for l in range(45)]; l0=int(np.argmax(mrr)); print('step chosen on the bare texts of the 24 links that do not decide:',l0,'of 0..44 | mean 1/rank there %.3f'%mrr[l0])
    way={}
    for k in('bare','plain','name','bare mixed','plain mixed'): way['inside '+k]={q for q in range(206) if rk[k,l0][q]<=TOP}
    for k in('bare','plain','name'): way['step 0 '+k]={q for q in range(206) if rk[k,0][q]<=TOP}; way['words '+k]={q for q,p in near(D[k],D[k])[1].items() if same[q][p].any()}
    for v in('sentence','context'):
        for k in('bare','plain','name'): way[f'apple {v} {k}']={q for q in range(206) if rank(sim(np.array(J[v][k])))[q]<=TOP}
    own=np.eye(206,dtype=bool); allp=np.ones((206,206),bool); r=random.Random(9); sh=[]
    print('control: bare text finds its own plain text',int((rank(sim(A['bare'][:,l0],A['plain'][:,l0]),own,allp)<=TOP).sum()),'of 206')
    M=sim(A['bare'][:,l0])
    for _ in range(200):
        w=np.zeros((206,206),bool)
        for q in range(206): z=[x for x in range(206) if other[q,x] and not same[q,x]]; w[q,r.choice(z)]=1
        sh.append(int((rank(M,w)<=TOP).sum()))
    print('control: a wrong partner drawn by lot, found on average %.1f of 206, at most %d'%(sum(sh)/200,max(sh)))
    print('sides found, of 158 | all of 206'); [print(f'  {w:24s}{len(v&K):4d} | {len(v):4d}') for w,v in way.items()]
    def two(n,a,b): u,w=test(way[a]&K,way[b]&K),test(way[b]&K,way[a]&K); print(f'{n:58s} links {u[0]} to {u[1]}, p {u[2]:.4f}, other way {w[2]:.4f}')
    two('DECIDES (1) inside against words, bare','inside bare','words bare'); two('DECIDES (2) inside as written against words mixed, bare','inside bare','inside bare mixed')
    print('beside'); two('  inside against words, plain','inside plain','words plain'); two('  inside against words, name','inside name','words name'); two('  inside against step 0, bare','inside bare','step 0 bare'); two('  inside against apple sentence, bare','inside bare','apple sentence bare'); two('  inside against apple context, bare','inside bare','apple context bare'); two('  plain as written against mixed','inside plain','inside plain mixed')
    s=sorted(K); print('all steps, sides found of 158, exploratory'); [print('  ',k,[int((rk[k,l][s]<=TOP).sum()) for l in range(45)]) for k in('bare','plain','name','bare mixed')]
    json.dump({w:sorted(v) for w,v in way.items()},open(R+'INNER1/found.json','w'))
if __name__=='__main__': {'states':states,'apple':apple,'score':score}[sys.argv[1]](sys.argv[2])
