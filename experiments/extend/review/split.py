import re,glob,numpy as np
A='/Users/overlord/Projects/AXIOM/results/EXTEND/run1/'
for W in (0,5,7,9,11,13):
    D={}
    for f in glob.glob(A+f'2_{W}_*.txt'):
        for l in open(f):
            t=l.split(); D[int(t[2]),t[3]]=(int(t[5]),int(t[7]),int(t[9]),l,int(re.search(r'used (\d+)',l)[1]))
    fs=sorted({k[0] for k in D}); d=np.array([D[f,'effect'][0]-D[f,'plain'][0] for f in fs]); p=np.array([D[f,'effect'][0]-D[f,'effect_part'][0] for f in fs])
    s=lambda m,x: f'{m.sum()}: {x[m].mean():+.2f} ±{1.96*x[m].std(ddof=1)/max(1,m.sum())**.5:.2f}' if m.sum()>1 else str(m.sum())
    n=[D[f,'effect'][3] for f in fs]; g=lambda k:np.array([float(re.search(k+r' (-?[\d.]+)',x)[1]) if re.search(k+r' (-?[\d.]+)',x) else -1 for x in n])
    ar=g('arity');w=g('words');ex=g('explained');wh=g('with_h');b=g('bits');c=g('cands')
    print('W',W,'fields',len(fs),'nh',np.mean([D[f,'plain'][2] for f in fs]).round(2),'explained',ex.mean().round(2),'with_h explained',wh.mean().round(2),'cands',c.mean().round(0),'over53 cands',(c>53).sum())
    print('  e-plain with h part',np.mean([D[f,'effect'][1]-D[f,'plain'][1] for f in fs]).round(2),'without h',np.mean([D[f,'effect'][0]-D[f,'effect'][1]-D[f,'plain'][0]+D[f,'plain'][1] for f in fs]).round(2))
    print('  arity1',s(ar==1,d),'| arity2',s(ar==2,d),'| effect-part arity1',s(ar==1,p),' arity2',s(ar==2,p))
    if (fs[0],'hindsight') in D:
        h=np.array([D[f,'hindsight'][3].strip().endswith('h_among_candidates 1') if (f,'hindsight') in D else False for f in fs]); print('  h among',s(h,d),'| not',s(~h,d),'chosen words==W among h',(w[h]==W).sum())
    print('  used values',{a:sorted({D[f,a][4] for f in fs if (f,a) in D})[:1]+sorted({D[f,a][4] for f in fs if (f,a) in D})[-1:] for a in sorted({k[1] for k in D})})
    if (fs[0],'told') in D: print('  told-plain',np.mean([D[f,'told'][0]-D[f,'plain'][0] for f in fs]).round(2))
    print('  sd/sem',d.std(ddof=1).round(2),'share of fields effect<plain, =, >',(d<0).mean().round(2),(d==0).mean().round(2),(d>0).mean().round(2))
