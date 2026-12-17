import json,numpy as np
R=json.load(open('results/H2_ceiling/run.json'))['laws']; M=[k for k in R if k[:3]!='spa']; S=[k for k in R if k[:3]=='spa']
w=lambda x,t=.01:x['mean']>=t and x['lower']>0
for j in('told','broad0','broad16','scale16','learned','pool','agree','scale0','broad64'):
    print(j,'main',sum(w(R[k]['over_fixed'][j]) for k in M),'sparse',sum(w(R[k]['over_fixed'][j]) for k in S),[round(np.mean([R[k]['over_fixed'][j]['mean'] for k in R if k.startswith(g)]),3) for g in('two','normal','exp','sparse')])
print('told over fixed',{k:round(v['over_fixed']['told']['mean'],3) for k,v in R.items()})
print('told over agree',{k:round(v['over_agree']['told']['mean'],3) for k,v in R.items()})
print('fixed mean',{k:round(v['mean']['fixed']['mean'],3) for k,v in R.items()})
print('learned',{k:round(v['over_fixed']['learned']['mean'],3) for k,v in R.items()})
for m in('0','16','64'): print('b-s',m,{k:(round(v['broad_over_scale'][m]['mean'],3),round(v['broad_over_scale'][m]['lower'],3)) for k,v in R.items()})
for t in(0,.005,.01,.02,.03): print('thr',t,'C7',sum(w(R[k]['broad_over_scale']['16'],t) for k in M),'C9',sum(w(R[k]['broad_over_scale']['16'],t) for k in S),'C4',sum(w(R[k]['over_fixed']['broad16'],t) for k in M),'C6',sum(w(R[k]['over_fixed']['scale16'],t) for k in M),'C1',sum(w(R[k]['over_fixed']['told'],t) for k in M))
print('gap64',{k:round(v['promised_minus_got']['broad64']['mean'],3) for k,v in R.items()}); print('told gap z',{k:round(v['promised_minus_got']['told']['mean']/v['promised_minus_got']['told']['se'],1) for k,v in R.items()})
print('controls min margin',min((v['mean']['told']['mean']-v['mean'][c]['mean'],k,c) for k,v in R.items() for c in('shuffled','wrong')))
p=np.array([.95,.45,.15,.85,.85,.65,.20,.60,.90]); o=np.array([1,1,0,1,0,1,0,0,1]); print('brier',((p-o)**2).mean()); p[5]=.5;p[6]=.3; print('old C6,C7',((p-o)**2).mean())
Q=json.load(open('results/H2_ceiling/pilot3.json'))['laws']; print({k:(v['law'],{m:round(v['broad_over_scale'][m]['mean'],3) for m in('0','16')}) for k,v in Q.items()})
