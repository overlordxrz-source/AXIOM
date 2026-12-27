from common import *; import gzip
D=json.load(gzip.open(ROOT+'results/READER1/reader1.json.gz')); print('stories',len(D),'rows',sum(map(len,D.values())),'tokens of notes',sum(o['n'] for q in D.values() for o in q))
kd=np.array([k for k,_ in FK]); P=38; K=list(D); print('story order same as file:',K==KINDS,'| per story',{k:len(v) for k,v in D.items()} if len({len(v) for v in D.values()})>1 else len(D[K[0]]))
fk=json.load(open(R+'far_key.json')); print('far_key order == far.json order:',[key(x) for x in fk]==FK)
ask={k:sorted([o for o in D[k] if o['what']=='ask'],key=lambda o:o['c']) for k in K}
L=np.array([[o['n'] for o in ask[k]] for k in K]); TX=np.array([[o['text'] for o in ask[k]] for k in K])/L; Y=np.array([[o['yes'] for o in ask[k]] for k in K]); print('docs',TX.shape)
auc=lambda m:np.array([before(m[i,:P][kd==k],m[i,:P][kd!=k]) for i,k in enumerate(K)])
norm=lambda m:(lambda y:y/y.std())(dc(m[:,:P])); both=norm(norm(TX)+norm(Y))
O=json.load(open(R+'far_orders.json')); rk=lambda n:np.array([[-O[n][k].index(j) for j in range(P)] for k in K],float)
s29,wd=rk('step 29'),rk('words')
print('step 29 from the kept orders (ranks only)',ci(auc(s29)),'| after dc of ranks',ci(auc(dc(s29))),'\nwords ranks',ci(auc(wd)))
for n,m in (('text',norm(TX)),('yes',norm(Y)),('both',both),('yes raw, no centring',Y),('text raw',TX),('text summed not per token',norm(TX*L))): print(n,ci(auc(m)))
print('raw yes: mean log odds',Y[:,:P].mean().round(2),'spread between notes',Y[:,:P].mean(0).std().round(2),'between stories',Y[:,:P].mean(1).std().round(2),'rest',dc(Y[:,:P]).std().round(2),'share yes>0',(Y[:,:P]>0).mean().round(3),'own kind yes>0',np.mean([Y[i,:P][kd==k]>0 for i,k in enumerate(K) for _ in [0]][0]).round(2))
print('step29(rank) less both',ci(auc(s29)-auc(both)),'| less yes',ci(auc(s29)-auc(norm(Y))),'| less text',ci(auc(s29)-auc(norm(TX))), '| text less yes',ci(auc(norm(TX))-auc(norm(Y))),'| text less words',ci(auc(norm(TX))-auc(wd)),'| both less words',ci(auc(both)-auc(wd)))
print('ranks: step29 + both, gain',ci(auc(norm(dc(s29))+both)-auc(dc(s29))))
# part 2
rules=[(i,v,FK.index((k,v))) for i,k in enumerate(K) for v in S[k]['rules']]; T=[]
for i,v,j in rules: T.append([o['rule'] for o in sorted([o for o in D[K[i]] if o['what']==v],key=lambda o:o['c'])])
T=np.array(T); ri=np.array([r[0] for r in rules]); own=np.array([r[2] for r in rules]); print('rule matrix',T.shape)
off=lambda M:M-np.stack([M[ri==i].mean(0) for i in ri]); c3=lambda M:M-M.mean(1,keepdims=True)
c3b=lambda M:M-M.mean(0)-M.mean(1,keepdims=True)
def g37(M): return np.array([np.mean([before(M[a,own[a]],np.delete(M[a],own[a])) for a in np.where(ri==i)[0]]) for i in range(12)])
def sis(M): return np.array([np.mean([before(M[a,own[a]],M[a,[x for x in range(P) if kd[x]==K[i] and x!=own[a]]]) for a in np.where(ri==i)[0]]) for i in range(12)])
RT=[S[K[i]]['rules'][v] for i,v,_ in rules]; stor=[S[k]['story']+' '+S[k]['unknown']+' '+S[k]['first'] for k in K]
w_r,w_f=tfidf(stor+[f['text'] for f in FAR]+RT,RT,[f['text'] for f in FAR]); W=w_r@w_f.T
for n,M in (('model, sister rules off',off(T)),('model, not off',T),('model per rule token centred by note mean',c3b(T)),('words',W),('words, sister rules off',off(W))): print('2.',n,'| before 37',ci(g37(M)),'| before sisters',ci(sis(M)))
print('  before 37, model(off) less words(off)',ci(g37(off(T))-g37(off(W))),'| model(not) less words',ci(g37(T)-g37(W)))
print('  sisters, model(off) less words(off)',ci(sis(off(T))-sis(off(W))),'| model(not) less words(not)',ci(sis(T)-sis(W)),'\n   kinds model',sis(off(T)).round(2),'words',sis(off(W)).round(2))
fo=np.array([before(off(T)[a,own[a]],off(T)[a,[x for x in range(P) if kd[x]!=K[ri[a]]]]) for a in range(38)]); print('  own before notes of OTHER kinds only (off / not off)',ci([fo[ri==i].mean() for i in range(12)]),ci([np.mean([before(T[a,own[a]],T[a,kd!=K[i]]) for a in np.where(ri==i)[0]]) for i in range(12)]))
# identity: with the hole, true before half is exactly .5
print('hole: true note before its sisters by step 29 order',np.mean([np.mean([before(s29[i,own[a]],s29[i,[x for x in range(P) if kd[x]==K[i] and x!=own[a]]]) for a in np.where(ri==i)[0]]) for i in range(12)]))
print('first text of a story:',S['row']['first'][:300])
# counts
nv=np.array([len(S[k]['rules']) for k in K])
for n in ('step 29','words'):
    c=np.array([sum(kd[j]==k for j in O[n][k][:6]) for k in K]); t=sum(c)/38; h=sum(c*(nv-1))/38; print('counts',n,'own kind in first six by story',dict(zip(K,c)),'true %.3f half %.3f foreign %.3f half share %.3f'%(t,h,6-t-h,h/(t+h)))
h=6*sum(nv*(nv-1))/38/38; print('lot true %.3f half %.3f half share %.3f'%(6/38,h,h/(h+6/38)))
C=json.load(open(R+'cases.json')); out=json.load(open(R+'outcomes.json')); s={(x['case'],x['arm']):x['out'] for x in out}; g=collections.defaultdict(list)
for c,x in enumerate(C):
    six=O['step 29'][x['kind']][:6]; tr=any(FK[j]==(x['kind'],x['version']) for j in six); ha=sum(FK[j][0]==x['kind'] and FK[j][1]!=x['version'] for j in six)
    g['true' if tr else 'half' if ha else 'foreign'].append((x['kind'],s[c,'inner'],s[c,'again'],s[c,'lot'],ha))
rng=np.random.default_rng(0)
for n,q in g.items():
    a=np.array([(x[1]=='solved') for x in q]);b=np.array([(x[2]=='solved') for x in q]);l=np.array([(x[3]=='solved') for x in q]); kk=np.array([x[0] for x in q]); u=list(dict.fromkeys(kk)); m=len(u)
    d=a.astype(float)-b; res=(np.array([d[kk==k].sum() for k in u])-d.mean()*np.array([(kk==k).sum() for k in u])); se=(res@res*m/(m-1))**.5/len(d); from_t={5:2.776,10:2.262}.get(m,2.2)
    print(n,len(q),'cases',m,'kinds',dict(collections.Counter(kk)),'inner %.2f again %.2f lot %.2f'%(a.mean(),b.mean(),l.mean()),'diff %.2f +- %.2f (cluster t)'%(d.mean(),from_t*se),'| wrong inner',sum(x[1]=='wrong' for x in q),'again',sum(x[2]=='wrong' for x in q),'lot',sum(x[3]=='wrong' for x in q),'| solved only with/only without',int((d>0).sum()),int((d<0).sum()),'| half notes also in view',np.mean([x[4] for x in q]).round(2),'cases with a half one',sum(x[4]>0 for x in q))
    print('    by kind',{k:(int((kk==k).sum()),round(float(a[kk==k].mean()),2),round(float(b[kk==k].mean()),2)) for k in u})
