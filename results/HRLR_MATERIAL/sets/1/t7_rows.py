import json
S={}; [S.update(json.load(open(f'sens_{p}.json'))) for p in(0,1,2)]
M={}; [M.update(json.load(open(f'main_{n}_{m}.json'))) for n in(1,2,4,8) for m in(1,4)]
V=['pass','open','stop','undecided']; W=dict(A=0,B=0,C=0,D=0,E=2,F=2)
F={'D .8->.3':('difficulty strong (D.8)','difficulty weak (D.3)'),'T 0->.3':('text fit none (T0)','text fit strong (T.3)'),'spread 5->20':('spread 5','spread 20'),'together->independent':('leads together (rho.9; text-text SD 4.5)','leads independent (rho0; text-text SD 14)')}
print('largest ratio over the ranges tried, per cell')
for m in(1,4):
    for i,n in enumerate((1,2,4,8)):
        for c in 'ABCDEF':
            r={k:S[f'{b}|{c}|{m}'][i]/S[f'{a}|{c}|{m}'][i] for k,(a,b) in F.items()}
            print(f'{n}/{m} {c}: '+', '.join(f'{k} x{v:.2f}' for k,v in r.items())+' -> '+max(r,key=r.get))
rows=[]
for m in(1,4):
    for n in(1,2,4,8):
        for c in 'ABCDEF':
            x=M[f'{c}{n}{m}']; p=x['P']; t=f"wanted ({V[W[c]]}) {100*p[W[c]]:.1f}%; "+', '.join(f'{v} {100*q:.1f}%' for j,(v,q) in enumerate(zip(V,p)) if j!=W[c])
            if W[c]==0: t+=f"; highest stop chance with fewer kinds {100*x['maxstop']:.1f}% (at {x['maxstopK']})"
            rows.append(dict(case=c,per_kind=n,answers=m,kinds=str(x['K']),other_verdicts=t))
print(json.dumps(rows))
